#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Github-Gemini Subscription Builder
Cross-platform (Linux/GitHub Actions + Windows local) proxy tester:
download subs -> dedup -> parallel xray test (latency + country + deep Gemini check)
-> rename with flags -> write base64 subscription.

Stdlib only. Works with any Xray-core binary passed via --xray (or found in
standard locations on Windows).
"""

import argparse
import base64
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

# ---------------------------------------------------------------- constants

XRAY_SCHEMES = ("vless://", "vmess://", "trojan://")
SINGBOX_SCHEMES = (
    "hysteria2://", "hy2://", "tuic://", "anytls://",
    "naive+https://", "naive+quic://", "naive://", "ss://",
    "ssh://", "wireguard://",
)
SCHEMES = XRAY_SCHEMES + SINGBOX_SCHEMES
SS2022_METHODS = frozenset({
    "2022-blake3-aes-128-gcm",
    "2022-blake3-aes-256-gcm",
    "2022-blake3-chacha20-poly1305",
})
CURL = "curl.exe" if os.name == "nt" else "curl"
FLAG_GEMINI = "\u264a"                      # ♊
FLAG_BELIZE = "\U0001f1e7\U0001f1ff"        # 🇧🇿 — makes US sort to top in clients
FLAG_WORLD = "\U0001f310"                   # 🌐
BLOCKED_PATTERNS = (
    "not supported in your country",
    "isn't supported in your country",
    "not currently available in your country",
    "isn't currently available in your country",
    "not available in your country",
    "isn't available in your country",
    "can't be reached from your location",
    "location is not supported",
    "unsupported country",
    "unsupported location",
    "unsupported region",
    "service not available in your country",
    "not available in your region",
    "isn't available in your region",
)
UNSUPPORTED_GEMINI_COUNTRIES = frozenset({
    "RU", "IR", "CN", "KP", "CU", "SY", "BY",
})
MIN_GEMINI_HTML_LEN = 2500
XRAY_CANDIDATES_WIN = [
    r"C:\Program Files\FlyFrogLLC\Happ\core\xray.exe",
    r"C:\v2rayN\bin\Xray\xray.exe",
    r"C:\v2rayN\xray\xray.exe",
]
SINGBOX_CANDIDATES_WIN = [
    r"C:\Program Files\FlyFrogLLC\Happ\core\sing-box.exe",
    r"C:\v2rayN\bin\sing_box\sing-box.exe",
    r"C:\v2rayN\sing-box\sing-box.exe",
]

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

_print_lock = threading.Lock()


def tprint(msg):
    with _print_lock:
        print(msg, flush=True)


# ---------------------------------------------------------------- helpers

def b64_decode(s):
    s = s.strip().rstrip("=")
    s += "=" * ((4 - len(s) % 4) % 4)
    return base64.b64decode(s).decode("utf-8", "ignore")


def flag_of(loc):
    u = (loc or "").upper()
    if len(u) == 2 and u.isalpha() and u.isascii():
        return chr(0x1F1E6 + ord(u[0]) - 65) + chr(0x1F1E6 + ord(u[1]) - 65)
    return FLAG_WORLD


def split_host_port(s):
    """host:port with IPv6 ([::1]:443) support."""
    s = s.strip()
    if s.startswith("["):
        host, _, rest = s[1:].partition("]")
        return host, int(rest.lstrip(":"))
    host, _, port = s.rpartition(":")
    return host, int(port)


def parse_params(query):
    return {k.lower(): urllib.parse.unquote(v) for k, _, v in
            (kv.partition("=") for kv in query.split("&")) if k}


def _find_binary(explicit, win_candidates, bin_name):
    if explicit:
        return explicit if os.path.isfile(explicit) else None
    for p in win_candidates:
        if os.path.isfile(p):
            return p
    for p in (f"./bin/{bin_name}", f"./bin/{bin_name}.exe", f"./{bin_name}", f"./{bin_name}.exe"):
        if os.path.isfile(p):
            return os.path.abspath(p)
    exe = f"{bin_name}.exe" if os.name == "nt" else bin_name
    for d in os.environ.get("PATH", "").split(os.pathsep):
        c = os.path.join(d, exe)
        if os.path.isfile(c):
            return c
    return None


def find_xray(explicit):
    return _find_binary(explicit, XRAY_CANDIDATES_WIN, "xray")


def find_singbox(explicit):
    return _find_binary(explicit, SINGBOX_CANDIDATES_WIN, "sing-box")


# ---------------------------------------------------------------- link -> xray outbound

def parse_vless(link):
    raw = link[8:]
    if "#" in raw:
        raw = raw.split("#", 1)[0]
    if "@" not in raw:
        return None
    uuid_part, rest = raw.rsplit("@", 1)
    hp, _, query = rest.partition("?")
    addr, port = split_host_port(hp)
    p = parse_params(query)
    net = p.get("type", "tcp")
    if net in ("h2", "http"):
        net = "http"
    sec = p.get("security", "none")
    sni = p.get("sni") or addr
    fp = p.get("fp", "")
    path = p.get("path", "/")
    pbk, sid = p.get("pbk", ""), p.get("sid", "")

    user = {"id": uuid_part, "encryption": "none"}
    if p.get("flow"):
        user["flow"] = p["flow"]

    outbound = {
        "tag": "proxy",
        "protocol": "vless",
        "settings": {"vnext": [{"address": addr, "port": port, "users": [user]}]},
        "streamSettings": {"network": net, "security": sec},
    }
    ss = outbound["streamSettings"]
    if sec == "reality":
        ss["realitySettings"] = {"show": False, "fingerprint": fp or "chrome",
                                 "serverName": sni, "publicKey": pbk,
                                 "shortId": sid or ""}
    elif sec == "tls":
        tls = {"serverName": sni, "allowInsecure": True}
        if fp:  # faithful to the link: no fp -> raw TLS, as a client would do
            tls["fingerprint"] = fp
        ss["tlsSettings"] = tls
    if net == "ws":
        ws = {"path": path, "headers": {}}
        if p.get("host"):
            ws["headers"]["Host"] = p["host"]
        ss["wsSettings"] = ws
    elif net == "grpc":
        ss["grpcSettings"] = {"serviceName": p.get("servicename", path).lstrip("/"),
                              "multiMode": False}
    elif net == "httpupgrade":
        hu = {"path": path}
        if p.get("host"):
            hu["host"] = p["host"]
        ss["httpupgradeSettings"] = hu
    elif net == "http":
        hs = {"path": path}
        if p.get("host"):
            hs["host"] = [p["host"]]
        ss["httpSettings"] = hs
    return outbound


def parse_vmess(link):
    try:
        obj = json.loads(b64_decode(link[8:]))
    except Exception:
        return None
    addr = obj.get("add", "")
    if not addr:
        return None
    port = int(obj.get("port", 443))
    net = obj.get("net") or "tcp"
    if net in ("h2", "http"):
        net = "http"
    sec = obj.get("tls") or "none"

    outbound = {
        "tag": "proxy",
        "protocol": "vmess",
        "settings": {"vnext": [{"address": addr, "port": port, "users": [{
            "id": obj.get("id", ""), "alterId": int(obj.get("aid") or 0),
            "security": "auto"}]}]},
        "streamSettings": {"network": net, "security": sec},
    }
    ss = outbound["streamSettings"]
    if sec == "tls":
        tls_set = {"serverName": obj.get("sni") or obj.get("host") or addr,
                   "allowInsecure": True}
        if obj.get("fp"):
            tls_set["fingerprint"] = obj["fp"]
        ss["tlsSettings"] = tls_set
    if net == "ws":
        ws = {"path": obj.get("path") or "/", "headers": {}}
        if obj.get("host"):
            ws["headers"]["Host"] = obj["host"]
        ss["wsSettings"] = ws
    elif net == "grpc":
        ss["grpcSettings"] = {"serviceName": (obj.get("path") or "").lstrip("/"),
                              "multiMode": False}
    elif net == "http":
        hs = {"path": obj.get("path") or "/"}
        if obj.get("host"):
            hs["host"] = [obj["host"]]
        ss["httpSettings"] = hs
    return outbound


def parse_trojan(link):
    raw = link[9:]
    if "#" in raw:
        raw = raw.split("#", 1)[0]
    password, rest = raw.rsplit("@", 1)
    hp, _, query = rest.partition("?")
    addr, port = split_host_port(hp)
    p = parse_params(query)
    sni = p.get("sni") or addr
    net = p.get("type", "tcp")
    if net in ("h2", "http"):
        net = "http"

    outbound = {
        "tag": "proxy",
        "protocol": "trojan",
        "settings": {"servers": [{"address": addr, "port": port,
                                  "password": urllib.parse.unquote(password)}]},
        "streamSettings": {"network": net, "security": "tls",
                           "tlsSettings": {"serverName": sni,
                                           "allowInsecure": True}},
    }
    if p.get("fp"):
        outbound["streamSettings"]["tlsSettings"]["fingerprint"] = p["fp"]
    if net == "ws":
        ws = {"path": p.get("path", "/"), "headers": {}}
        if p.get("host"):
            ws["headers"]["Host"] = p["host"]
        outbound["streamSettings"]["wsSettings"] = ws
    elif net == "http":
        hs = {"path": p.get("path", "/")}
        if p.get("host"):
            hs["host"] = [p["host"]]
        outbound["streamSettings"]["httpSettings"] = hs
    return outbound


PARSERS = {"vless://": parse_vless, "vmess://": parse_vmess,
           "trojan://": parse_trojan}


def link_outbound(link):
    for scheme, fn in PARSERS.items():
        if link.startswith(scheme):
            try:
                return fn(link)
            except Exception:
                return None
    return None


# ---------------------------------------------------------------- link -> sing-box outbound

def _split_uri_auth_host_query(link, scheme_len):
    raw = link[scheme_len:].split("#", 1)[0].strip()
    if "@" not in raw:
        return None
    userinfo, rest = raw.rsplit("@", 1)
    hp, _, query = rest.partition("?")
    addr, port = split_host_port(hp)
    if not addr or port <= 0:
        return None
    return userinfo, addr, port, parse_params(query)


def _is_insecure(p):
    return (p.get("insecure", "").lower() in ("1", "true", "yes") or
            p.get("allowinsecure", "").lower() in ("1", "true", "yes") or
            p.get("allow_insecure", "").lower() in ("1", "true", "yes"))


def _decode_ss2022_parts(link):
    raw = link[5:].split("#", 1)[0].strip()
    if not raw:
        return None
    query = ""
    if "?" in raw:
        raw, _, query = raw.partition("?")
    if "@" in raw:
        userinfo, _, hp = raw.rpartition("@")
        if ":" not in userinfo:
            userinfo = b64_decode(userinfo)
    else:
        decoded = b64_decode(raw)
        if "@" not in decoded:
            return None
        userinfo, _, hp = decoded.rpartition("@")
    if ":" not in userinfo:
        return None
    method, _, password = userinfo.partition(":")
    method = urllib.parse.unquote(method).strip().lower()
    password = urllib.parse.unquote(password).strip()
    if method not in SS2022_METHODS or not password:
        return None
    p = parse_params(query)
    if p.get("plugin"):
        return None
    addr, port = split_host_port(hp)
    if not addr or port <= 0:
        return None
    return method, password, addr, port


def is_ss2022(link):
    if not link.startswith("ss://"):
        return False
    try:
        return _decode_ss2022_parts(link) is not None
    except Exception:
        return False


def parse_hysteria2_sb(link):
    slen = 12 if link.startswith("hysteria2://") else 6  # hy2://
    parsed = _split_uri_auth_host_query(link, slen)
    if not parsed:
        return None
    userinfo, addr, port, p = parsed
    sni = p.get("sni") or p.get("peer") or addr
    tls = {"enabled": True, "server_name": sni, "insecure": _is_insecure(p)}
    if p.get("alpn"):
        alpn = [x.strip() for x in p["alpn"].split(",") if x.strip()]
        if alpn:
            tls["alpn"] = alpn
    out = {
        "type": "hysteria2",
        "tag": "proxy",
        "server": addr,
        "password": urllib.parse.unquote(userinfo),
        "tls": tls,
    }
    mport = p.get("mport", "").strip()
    port_ranges = []
    if mport:
        for seg in mport.split(","):
            seg = seg.strip()
            if "-" in seg:
                a, _, b = seg.partition("-")
                if a.isdigit() and b.isdigit():
                    port_ranges.append(f"{int(a)}:{int(b)}")
            elif seg.isdigit():
                port_ranges.append(f"{int(seg)}:{int(seg)}")
    if port_ranges:
        out["server_ports"] = port_ranges
        out["hop_interval"] = "30s"
    else:
        out["server_port"] = port

    if p.get("obfs", "").lower() == "salamander" and p.get("obfs-password"):
        out["obfs"] = {"type": "salamander", "password": p["obfs-password"]}
    for key, dst in (("upmbps", "up_mbps"), ("up", "up_mbps"),
                     ("downmbps", "down_mbps"), ("down", "down_mbps")):
        m = re.match(r"(\d+)", p.get(key, ""))
        if m and int(m.group(1)) > 0 and dst not in out:
            out[dst] = int(m.group(1))
    return out


def parse_tuic_sb(link):
    parsed = _split_uri_auth_host_query(link, 7)  # tuic://
    if not parsed:
        return None
    userinfo, addr, port, p = parsed
    if ":" not in userinfo:
        return None
    uuid_part, _, password = userinfo.partition(":")
    uuid_part = urllib.parse.unquote(uuid_part).strip()
    password = urllib.parse.unquote(password)
    if not uuid_part:
        return None
    cc = p.get("congestion_control", "bbr").lower()
    if cc not in ("cubic", "new_reno", "bbr"):
        cc = "bbr"
    udp_mode = p.get("udp_relay_mode", "native").lower()
    if udp_mode not in ("native", "quic"):
        udp_mode = "native"
    alpn = [x.strip() for x in p.get("alpn", "h3").split(",") if x.strip()] or ["h3"]
    zero_rtt = (p.get("reduce_rtt", "").lower() in ("1", "true", "yes") or
                p.get("zero_rtt_handshake", "").lower() in ("1", "true", "yes"))
    return {
        "type": "tuic",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "uuid": uuid_part,
        "password": password,
        "congestion_control": cc,
        "udp_relay_mode": udp_mode,
        "zero_rtt_handshake": zero_rtt,
        "tls": {
            "enabled": True,
            "server_name": p.get("sni") or addr,
            "insecure": _is_insecure(p),
            "alpn": alpn,
        },
    }


def parse_anytls_sb(link):
    parsed = _split_uri_auth_host_query(link, 9)  # anytls://
    if not parsed:
        return None
    userinfo, addr, port, p = parsed
    tls = {
        "enabled": True,
        "server_name": p.get("sni") or addr,
        "insecure": _is_insecure(p),
    }
    if p.get("fp"):
        tls["utls"] = {"enabled": True, "fingerprint": p["fp"]}
    return {
        "type": "anytls",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "password": urllib.parse.unquote(userinfo),
        "tls": tls,
    }


def parse_naive_sb(link):
    if link.startswith("naive+https://"):
        slen, default_quic = 14, False
    elif link.startswith("naive+quic://"):
        slen, default_quic = 13, True
    else:
        slen, default_quic = 8, False  # naive://
    parsed = _split_uri_auth_host_query(link, slen)
    if not parsed:
        return None
    userinfo, addr, port, p = parsed
    if ":" in userinfo:
        user, _, pw = userinfo.partition(":")
    else:
        user, pw = userinfo, ""
    quic = default_quic or p.get("quic", "").lower() in ("1", "true", "yes")
    return {
        "type": "naive",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "username": urllib.parse.unquote(user),
        "password": urllib.parse.unquote(pw),
        "quic": quic,
        "tls": {
            "enabled": True,
            "server_name": p.get("sni") or addr,
            "insecure": _is_insecure(p),
        },
    }


def parse_ss2022_sb(link):
    parts = _decode_ss2022_parts(link)
    if not parts:
        return None
    method, password, addr, port = parts
    return {
        "type": "shadowsocks",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "method": method,
        "password": password,
    }


def parse_ssh_sb(link):
    parsed = _split_uri_auth_host_query(link, 6)  # ssh://
    if not parsed:
        return None
    userinfo, addr, port, p = parsed
    if ":" in userinfo:
        user, _, pw = userinfo.partition(":")
    else:
        user, pw = userinfo, ""
    user = urllib.parse.unquote(user).strip()
    pw = urllib.parse.unquote(pw)
    if not user or not pw:
        return None
    return {
        "type": "ssh",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "user": user,
        "password": pw,
    }


def parse_wireguard_sb(link):
    """Parse a complete wireguard:// URI into a sing-box 1.14 WireGuard endpoint.
    Incomplete stubs (missing publickey or address) return None cleanly."""
    parsed = _split_uri_auth_host_query(link, 12)  # wireguard://
    if not parsed:
        return None
    priv_key, addr, port, p = parsed
    priv_key = urllib.parse.unquote(priv_key).strip()
    pub_key = urllib.parse.unquote(p.get("publickey", "") or p.get("peer_public_key", "")).strip()
    local_addr_raw = urllib.parse.unquote(p.get("address", "")).strip()
    if not priv_key or not pub_key or not local_addr_raw:
        return None
    addresses = [x.strip() for x in local_addr_raw.split(",") if x.strip()]
    if not addresses:
        return None
    peer = {
        "address": addr,
        "port": port,
        "public_key": pub_key,
        "allowed_ips": ["0.0.0.0/0", "::/0"],
    }
    res_raw = p.get("reserved", "").strip()
    if res_raw:
        try:
            reserved = [int(x.strip()) for x in res_raw.split(",") if x.strip()]
            if len(reserved) == 3:
                peer["reserved"] = reserved
        except ValueError:
            pass
    ep = {
        "type": "wireguard",
        "tag": "proxy",
        "system": False,
        "address": addresses,
        "private_key": priv_key,
        "peers": [peer],
    }
    mtu_raw = p.get("mtu", "").strip()
    if mtu_raw.isdigit():
        ep["mtu"] = int(mtu_raw)
    return ep


SINGBOX_PARSERS = {
    "hysteria2://": parse_hysteria2_sb,
    "hy2://": parse_hysteria2_sb,
    "tuic://": parse_tuic_sb,
    "anytls://": parse_anytls_sb,
    "naive+https://": parse_naive_sb,
    "naive+quic://": parse_naive_sb,
    "naive://": parse_naive_sb,
    "ss://": parse_ss2022_sb,
    "ssh://": parse_ssh_sb,
    "wireguard://": parse_wireguard_sb,
}


def singbox_outbound(link):
    for scheme, fn in SINGBOX_PARSERS.items():
        if link.startswith(scheme):
            try:
                return fn(link)
            except Exception:
                return None
    return None


def core_for_link(link):
    if link.startswith(XRAY_SCHEMES):
        return "xray"
    if link.startswith(SINGBOX_SCHEMES):
        return "singbox"
    return None


def proto_label(link):
    if link.startswith(("hysteria2://", "hy2://")):
        return "hysteria2"
    if link.startswith("tuic://"):
        return "tuic"
    if link.startswith("anytls://"):
        return "anytls"
    if link.startswith(("naive+https://", "naive+quic://", "naive://")):
        return "naive"
    if link.startswith("ss://"):
        return "ss-2022"
    if link.startswith("ssh://"):
        return "ssh"
    if link.startswith("wireguard://"):
        return "wireguard"
    out = link_outbound(link)
    if out:
        p = out.get("protocol", "unknown")
        st = out.get("streamSettings", {})
        return f"{p} ({st.get('network', 'tcp')}/{st.get('security', 'none')})"
    return link.split("://", 1)[0].lower()


# ---------------------------------------------------------------- remark / renaming

def link_remark(link, fallback):
    if "#" in link:
        frag = link.split("#", 1)[1]
        if frag.strip():
            return urllib.parse.unquote(frag).strip()
    if link.startswith("vmess://"):
        try:
            return (json.loads(b64_decode(link[8:])).get("ps") or "").strip()
        except Exception:
            pass
    return fallback


def strip_old_prefix(name):
    # remove previously-added "XX flag ♊Gemini-" style prefixes
    return re.sub(r"^[A-Z]{2}\S{0,6}-\s*", "", name).strip() or "node"


def build_prefix(loc, gemini_ok):
    f = flag_of(loc)
    if gemini_ok:
        if loc.upper() == "US":
            return f"{FLAG_BELIZE}US{f}{FLAG_GEMINI}Gemini-"
        return f"{loc.upper()}{f}{FLAG_GEMINI}Gemini-"
    return f"{loc.upper()}{f}-"


def rename_link(raw, new_name):
    if raw.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(raw[8:]))
            obj["ps"] = new_name
            payload = json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
            return "vmess://" + base64.b64encode(payload.encode("utf-8")).decode()
        except Exception:
            return raw
    clean = raw.split("#", 1)[0]
    return f"{clean}#{urllib.parse.quote(new_name, safe='')}"


def dedup_signature(link):
    """Same node seen in different subs -> same signature (fragment stripped).

    For vmess and reality we include the fp field so that configs with different
    fingerprints pass through pass-1 as distinct items and reach the fp-priority
    dedup (pass-2) where chrome > firefox > safari is enforced.
    Pass-2 uses base_signature (which omits fp) to pick the winner.
    """
    body = link.split("#", 1)[0].strip()
    if link.startswith("vmess://"):
        try:
            o = json.loads(b64_decode(body[8:]))
            if o.get("add") and o.get("port") and o.get("id"):
                fp_val = (o.get("fp") or "").lower()
                return f"vmess://{o['add']}:{o['port']}:{o['id']}:fp={fp_val}"
        except Exception:
            pass
        return body

    if link.startswith("ss://"):
        try:
            parts = _decode_ss2022_parts(link)
            if parts:
                method, password, addr, port = parts
                return f"ss2022://{method}:{password}@{addr}:{port}"
        except Exception:
            pass
        return body

    if body.startswith("hysteria2://"):
        body = "hy2://" + body[12:]

    if "?" in body:
        path, _, qs = body.partition("?")
        p = parse_params(qs)
        if p.get("security") == "reality" and p.get("pbk"):
            scheme, _, host_port = path.partition("://")
            uuid_part = ""
            hp = host_port
            if "@" in host_port:
                uuid_part, _, hp = host_port.rpartition("@")
            try:
                _, port = split_host_port(hp)
            except Exception:
                port = 0
            pbk = p.get("pbk", "")
            sid = p.get("sid", "")
            sni = p.get("sni", "")
            flow = p.get("flow", "")
            net = p.get("type", "tcp")
            fp = (p.get("fp") or "chrome").lower()
            return f"reality://{uuid_part}@{port}?pbk={pbk}&sid={sid}&sni={sni}&flow={flow}&net={net}&fp={fp}"

        clean_qs = "&".join(f"{k}={v}" for k, v in sorted(p.items()))
        return f"{path}?{clean_qs}" if clean_qs else path

    return body


def link_has_fp(link):
    """True if the link simulates a browser TLS fingerprint (uTLS) or uses a
    modern QUIC/Stealth/2022 transport handled by sing-box (Hy2/TUIC/AnyTLS/Naive/SS-2022)."""
    if link.startswith(("hysteria2://", "hy2://", "tuic://", "anytls://",
                        "naive+https://", "naive+quic://", "naive://",
                        "ssh://", "wireguard://")):
        return True
    if link.startswith("ss://"):
        return is_ss2022(link)
    if link.startswith("vmess://"):
        try:
            o = json.loads(b64_decode(link[8:].split("#", 1)[0]))
        except Exception:
            return False
        return o.get("tls") == "reality" or bool(o.get("fp"))
    q = link.split("?", 1)[1] if "?" in link else ""
    q = q.split("#", 1)[0]
    p = parse_params(q)
    if p.get("security") == "reality":
        return True
    return bool(p.get("fp"))


# Fingerprint priority: lower number = higher priority (chrome wins)
_FP_PRIORITY = {
    "chrome": 0, "firefox": 1, "safari": 2, "ios": 3,
    "android": 4, "edge": 5, "360": 6, "qq": 7,
    "random": 8, "randomized": 9
}
_FP_PRIORITY_DEFAULT = 10
_FP_NO_FP_PRIORITY = 100


def fp_priority(link):
    """Lower tuple value = higher priority in fingerprint dedup.
    Tuple structure: (fp_rank, reality_flag)
    - fp_rank: chrome (0) > firefox (1) > safari (2) > ... > unknown (10) > no_fp (100)
    - reality_flag: 0 for Reality, 1 for non-Reality (Reality wins if fp_rank is equal).
    This guarantees:
      1. chrome always beats firefox and safari (across reality and TLS alike).
      2. If both have the same fp, Reality beats TLS.
      3. If neither has chrome, firefox beats safari.
    """
    if link.startswith("vmess://"):
        try:
            o = json.loads(b64_decode(link[8:].split("#", 1)[0]))
        except Exception:
            return (_FP_NO_FP_PRIORITY, 1)
        is_real = 0 if o.get("tls") == "reality" else 1
        fp_val = (o.get("fp") or ("chrome" if is_real == 0 else "")).lower()
        if not fp_val:
            return (_FP_NO_FP_PRIORITY, is_real)
        return (_FP_PRIORITY.get(fp_val, _FP_PRIORITY_DEFAULT), is_real)

    if link.startswith(("hysteria2://", "hy2://")):
        q = link.split("?", 1)[1].split("#", 1)[0] if "?" in link else ""
        p = parse_params(q)
        sni = p.get("sni", "").strip()
        bad_sni = (not sni or sni.lower() == "off" or "\u2026" in sni)
        insec = 0 if _is_insecure(p) else 1
        return (1 if bad_sni else 0, insec)

    q = link.split("?", 1)[1] if "?" in link else ""
    q = q.split("#", 1)[0]
    p = parse_params(q)
    is_real = 0 if p.get("security") == "reality" else 1
    raw_fp = p.get("fp")
    if not raw_fp:
        if is_real == 0:
            return (_FP_PRIORITY["chrome"], 0)
        return (_FP_NO_FP_PRIORITY, 1)
    return (_FP_PRIORITY.get(raw_fp.lower(), _FP_PRIORITY_DEFAULT), is_real)


def base_signature(link):
    """Signature that identifies the underlying server node, ignoring:
    - the fingerprint parameter (fp=)
    - remark/fragment (#...)
    - query parameter ordering differences
    - IP vs domain differences for Reality servers (same uuid + port + pbk = same server).
    """
    if link.startswith("vmess://"):
        body = link.split("#", 1)[0]
        try:
            o = json.loads(b64_decode(body[8:]))
            if o.get("add") and o.get("port") and o.get("id"):
                return f"vmess://{o['add']}:{o['port']}:{o['id']}"
        except Exception:
            pass
        return body

    body = link.split("#", 1)[0].strip()
    if link.startswith("ss://"):
        try:
            parts = _decode_ss2022_parts(link)
            if parts:
                method, password, addr, port = parts
                return f"ss2022://{method}:{password}@{addr}:{port}"
        except Exception:
            pass
        return body
    if body.startswith(("hysteria2://", "hy2://")):
        slen = 12 if body.startswith("hysteria2://") else 6
        try:
            parsed = _split_uri_auth_host_query(body, slen)
            if parsed:
                userinfo, addr, port, _ = parsed
                return f"hy2://{urllib.parse.unquote(userinfo)}@{addr.lower()}:{port}"
        except Exception:
            pass
        if body.startswith("hysteria2://"):
            body = "hy2://" + body[12:]
    if "?" in body:
        path, _, qs = body.partition("?")
        p = parse_params(qs)

        # Reality server equivalence:
        # If security is reality and pbk is present, uuid + port + pbk uniquely identifies the server
        # (regardless of whether host is an IP or a domain).
        if p.get("security") == "reality" and p.get("pbk"):
            scheme, _, host_port = path.partition("://")
            uuid_part = ""
            hp = host_port
            if "@" in host_port:
                uuid_part, _, hp = host_port.rpartition("@")
            try:
                _, port = split_host_port(hp)
            except Exception:
                port = 0
            pbk = p.get("pbk", "")
            net = p.get("type", "tcp").lower()
            if net in ("raw", ""):
                net = "tcp"
            return f"reality://{uuid_part}@{port}?pbk={pbk}&net={net}"

        # Standard VLESS / Trojan: normalize query parameters (sorted, fp stripped)
        clean_qs = "&".join(f"{k}={v}" for k, v in sorted(p.items()) if k != "fp")
        return f"{path}?{clean_qs}" if clean_qs else path

    return body


def dedup_priority(link):
    """Full priority tuple for deduplicate_by_fp_priority:
    extends fp_priority with transport preference (tcp > raw > others),
    explicit fp > omitted fp, and non-empty sni."""
    base = fp_priority(link)
    if link.startswith(("vmess://", "hysteria2://", "hy2://")):
        return base
    q = link.split("?", 1)[1].split("#", 1)[0] if "?" in link else ""
    p = parse_params(q)
    net = p.get("type", "tcp").lower()
    net_rank = 0 if net in ("tcp", "") else (1 if net == "raw" else 2)
    missing_fp = 0 if p.get("fp") else 1
    missing_sni = 0 if p.get("sni") else 1
    return (*base, net_rank, missing_fp, missing_sni)


def deduplicate_by_fp_priority(items):
    """Given a list of item dicts (each with a 'raw' link), keep only one
    per base_signature, preferring chrome > firefox > safari > others,
    and tcp > raw among equal fingerprints.
    Items that are NOT fingerprint-bearing (no fp, not reality) are treated
    as lowest priority within their group.
    Insertion order of the *winning* item is preserved."""
    best = {}          # base_sig -> item with lowest dedup_priority value
    order = []         # preserve first-seen order of base_sigs
    for item in items:
        sig = base_signature(item["raw"])
        pri = dedup_priority(item["raw"])
        if sig not in best:
            best[sig] = (pri, item)
            order.append(sig)
        else:
            cur_pri, cur_item = best[sig]
            merged_subs = set(cur_item.get("subs") or ()) | set(item.get("subs") or ())
            if pri < cur_pri:
                if merged_subs:
                    item["subs"] = merged_subs
                best[sig] = (pri, item)
            elif merged_subs:
                cur_item["subs"] = merged_subs
    return [best[sig][1] for sig in order]


# ---------------------------------------------------------------- subscription download

def fetch_url(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "v2rayN/6.23"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "ignore")


_SCHEME_PAT = re.compile(
    r"(vless|vmess|trojan|hysteria2|hy2|tuic|anytls|naive\+https|naive\+quic|naive|ss|ssh|wireguard)://"
)


def content_to_links(content, allow_ss2022=True, allow_vmess=True, allow_wireguard=True):
    if not _SCHEME_PAT.search(content):
        try:
            dec = b64_decode("".join(content.split()))
            if _SCHEME_PAT.search(dec):
                content = dec
        except Exception:
            pass
    out = []
    for l in re.split(r"\r?\n", content):
        l = l.strip()
        if not l.startswith(SCHEMES):
            continue
        if l.startswith("ss://") and (not allow_ss2022 or not is_ss2022(l)):
            continue
        if l.startswith("vmess://") and not allow_vmess:
            continue
        if l.startswith("wireguard://") and not allow_wireguard:
            continue
        out.append(l)
    return out


def download_subs(urls, require_fp=False, allow_ss2022=True, allow_vmess=True, allow_wireguard=True):
    """Returns (items[{raw, sub}], stats[{url, fetched, unique, ping, gemini}])."""
    from concurrent.futures import ThreadPoolExecutor

    def grab(url):
        last_err = None
        for attempt in (1, 2):
            try:
                return url, fetch_url(url), None
            except Exception as e:
                last_err = e
                time.sleep(1)
        return url, None, last_err

    contents = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        futs = [pool.submit(grab, u) for u in urls]
        for fut in as_completed(futs):
            url, text, err = fut.result()
            if err is None:
                contents[url] = text
            else:
                tprint(f"    [!] download failed: {url} ({err})")

    seen, items, order = {}, [], []
    for url in urls:
        if url not in contents:
            continue
        links = content_to_links(contents[url], allow_ss2022=allow_ss2022, allow_vmess=allow_vmess, allow_wireguard=allow_wireguard)
        st = {"url": url, "fetched": len(links), "unique": 0,
              "alive": 0, "gemini": 0, "no_fp": 0}
        order.append(st)
        for i, raw in enumerate(links):
            sig = dedup_signature(raw)
            if sig in seen:
                if isinstance(seen[sig], dict):
                    seen[sig]["subs"].add(url)
                continue
            if require_fp and not link_has_fp(raw):
                seen[sig] = True
                st["no_fp"] += 1
                continue
            it = {"raw": raw, "sub": url, "subs": {url},
                  "name": link_remark(raw, f"node_{len(items) + 1}")}
            seen[sig] = it
            items.append(it)
            st["unique"] += 1

    # Second-pass dedup: among configs that share the same server/port/uuid
    # but differ only in their TLS fingerprint, keep the highest-priority fp
    # (chrome > firefox > safari > others; Reality beats all).
    before = len(items)
    items = deduplicate_by_fp_priority(items)
    removed = before - len(items)
    if removed:
        tprint(f"    [i] fp-priority dedup removed {removed} lower-priority "
               f"fingerprint duplicates (kept chrome/firefox/safari over others)")
    # Re-number names to stay sequential after dedup
    for idx, it in enumerate(items):
        if it["name"].startswith("node_"):
            it["name"] = f"node_{idx + 1}"
    return items, order


def load_local_configs(path, require_fp=False, allow_ss2022=True, allow_vmess=True, allow_wireguard=True):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    links = content_to_links(content, allow_ss2022=allow_ss2022, allow_vmess=allow_vmess, allow_wireguard=allow_wireguard)
    label = f"local:{os.path.basename(path)}"
    seen, items, no_fp = {}, [], 0
    for raw in links:
        sig = dedup_signature(raw)
        if sig in seen:
            continue
        seen[sig] = True
        if require_fp and not link_has_fp(raw):
            no_fp += 1
            continue
        items.append({"raw": raw, "sub": label, "subs": {label},
                      "name": link_remark(raw, f"node_{len(items) + 1}")})

    # Second-pass dedup: keep highest-priority fingerprint per base signature
    before = len(items)
    items = deduplicate_by_fp_priority(items)
    removed = before - len(items)
    if removed:
        print(f"    [i] fp-priority dedup removed {removed} lower-priority "
              f"fingerprint duplicates (kept chrome/firefox/safari over others)")
    return items, [{"url": label, "fetched": len(links),
                    "unique": len(items), "alive": 0, "gemini": 0,
                    "no_fp": no_fp}]


# ---------------------------------------------------------------- testing

_tls = threading.local()
_idx_lock = threading.Lock()
_next_idx = [0]


def worker_index():
    """Stable unique index per thread -> unique SOCKS port & temp file."""
    idx = getattr(_tls, "idx", None)
    if idx is None:
        with _idx_lock:
            idx = _next_idx[0]
            _next_idx[0] += 1
        _tls.idx = idx
    return idx


def curl_text(args, timeout):
    try:
        out = subprocess.run([CURL] + args, capture_output=True,
                             timeout=timeout + 4)
        return out.stdout.decode("utf-8", "ignore")
    except Exception:
        return ""


def curl_run(args, timeout):
    try:
        out = subprocess.run([CURL] + args, capture_output=True,
                             timeout=timeout + 4)
        return out.returncode, out.stdout.decode("utf-8", "ignore")
    except Exception:
        return 1, ""


def quality_battery(port, q, workdir):
    """Stage-3 quality gate on one reused xray inbound:
    1) keep-alive stability + jitter: N tiny transfers on ONE connection
    2) download stall test: sustained throughput must never stall
    3) upload test: POST random bytes (catches broken upload path / Telegram
       stuck on 'Updating...').
    Returns (passed, fail_reason)."""
    socks = ["--socks5-hostname", f"127.0.0.1:{port}"]
    devnull = "NUL" if os.name == "nt" else "/dev/null"

    # 1) keep-alive + jitter (curl reuses the connection across URLs)
    n = q["ka_requests"]
    url1 = "https://speed.cloudflare.com/__down?bytes=1"
    ka_total = n * q["ka_req_timeout"] + 4
    rc, out = curl_run(["-s", "-m", str(q["ka_req_timeout"]), *socks,
                        "-o", devnull, "-w", "%{time_total}\n",
                        *([url1] * n)], ka_total)
    try:
        times = [float(x) for x in out.split() if x]
    except ValueError:
        times = []
    if rc != 0 or len(times) != n:
        return False, "ka"
    spread = max(times) / max(min(times), 0.001)
    if spread > q["ka_spread"]:
        return False, "jitter"

    # 2) download stall test: full file within dl_max, never stalled
    want = q["dl_bytes"]
    rc, out = curl_run(["-s", "-m", str(q["dl_max"]), *socks,
                        "-o", devnull, "-w", "%{size_download}",
                        "--speed-limit", str(q["dl_min_bps"]),
                        "--speed-time", str(q["dl_stall"]),
                        f"https://speed.cloudflare.com/__down?bytes={want}"],
                       q["dl_max"])
    try:
        got = int(out.strip() or 0)
    except ValueError:
        got = 0
    if rc != 0 or got < want * 0.98:
        return False, "dl"

    # 3) upload test
    up_file = os.path.join(workdir, f"up_{port}.bin")
    try:
        if not os.path.isfile(up_file) or os.path.getsize(up_file) != q["up_bytes"]:
            with open(up_file, "wb") as f:
                f.write(os.urandom(q["up_bytes"]))
    except OSError:
        return False, "up"
    rc, out = curl_run(["-s", "-m", str(q["up_max"]), *socks,
                        "-o", devnull, "-w", "%{http_code}",
                        "--data-binary", f"@{up_file}",
                        "-H", "Content-Type: application/octet-stream",
                        "https://speed.cloudflare.com/__up"], q["up_max"])
    if rc != 0 or out.strip() != "200":
        return False, "up"

    return True, ""


def country_sub_allowed(loc, item, country_allowed_subs):
    """If loc has a per-country subscription whitelist, return True only when
    at least one source URL for this item matches one of the allowed patterns."""
    if not country_allowed_subs:
        return True
    patterns = country_allowed_subs.get((loc or "").upper())
    if not patterns:
        return True
    item_subs = item.get("subs") or {item.get("sub", "")}
    return any(pat in s for s in item_subs for pat in patterns)


_CORE_CRASH_LOCK = threading.Lock()
_CORE_CRASH_COUNTS = {}
_CORE_CRASH_SAMPLES = {}


def _record_core_crash(key, stderr_text):
    msg = " ".join((stderr_text or "").strip().splitlines())[:180] or "(no stderr)"
    with _CORE_CRASH_LOCK:
        _CORE_CRASH_COUNTS[key] = _CORE_CRASH_COUNTS.get(key, 0) + 1
        samples = _CORE_CRASH_SAMPLES.setdefault(key, [])
        if len(samples) < 3 and msg not in samples:
            samples.append(msg)


def _wait_local_port(port, proc, timeout=3.0):
    """Wait until 127.0.0.1:port accepts TCP or proc exits."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        if proc.poll() is not None:
            return False
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.1)
        try:
            s.connect(("127.0.0.1", port))
            return True
        except OSError:
            time.sleep(0.05)
        finally:
            s.close()
    return proc.poll() is None


def test_config(xray_path, singbox_path, item, base_port, max_latency_ms, allowed,
                gemini_timeout, workdir, qcfg, country_allowed_subs=None,
                xray_allowed=None):
    idx = worker_index()
    port = base_port + idx
    raw_link = item["raw"]
    core = core_for_link(raw_link)
    cfg_path = os.path.join(workdir, f"{core or 'xray'}_w{idx}.json")

    res = {**item, "alive": False, "status": "DEAD", "ping": 0, "loc": "",
           "ip": "", "gemini": False, "quality_ok": True, "q_fail": "",
           "google_loc": "", "core": core or "none", "proto": proto_label(raw_link)}

    if core == "xray":
        outbound = link_outbound(raw_link)
        if outbound is None:
            res["status"] = "UNSUPPORTED"
            return res
        cfg = {
            "log": {"loglevel": "none"},
            "inbounds": [{"port": port, "listen": "127.0.0.1", "protocol": "socks",
                          "settings": {"auth": "noauth", "udp": True}}],
            "outbounds": [outbound, {"protocol": "freedom", "tag": "direct"}],
        }
        cmd = [xray_path, "run", "-c", cfg_path]
        proc_env = None
    elif core == "singbox":
        if not singbox_path:
            res["status"] = "UNSUPPORTED"
            return res
        outbound = singbox_outbound(raw_link)
        if outbound is None:
            res["status"] = "UNSUPPORTED"
            return res
        if outbound.get("type") == "wireguard":
            cfg = {
                "log": {"level": "error"},
                "inbounds": [{"type": "socks", "tag": "socks-in",
                              "listen": "127.0.0.1", "listen_port": port}],
                "endpoints": [outbound],
                "outbounds": [{"type": "direct", "tag": "direct"}],
                "route": {"final": "proxy"},
            }
        else:
            cfg = {
                "log": {"level": "error"},
                "inbounds": [{"type": "socks", "tag": "socks-in",
                              "listen": "127.0.0.1", "listen_port": port}],
                "outbounds": [outbound, {"type": "direct", "tag": "direct"}],
                "route": {"final": "proxy"},
            }
        cmd = [singbox_path, "run", "-c", cfg_path]
        proc_env = os.environ.copy()
        sb_dir = os.path.dirname(os.path.abspath(singbox_path))
        prev_ld = proc_env.get("LD_LIBRARY_PATH", "")
        proc_env["LD_LIBRARY_PATH"] = f"{sb_dir}:{prev_ld}" if prev_ld else sb_dir
    else:
        res["status"] = "UNSUPPORTED"
        return res

    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)

    trace_t = max(3, int(round(max_latency_ms / 1000)))
    proc = None
    try:
        proc = subprocess.Popen(cmd,
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.PIPE,
                                env=proc_env)
        if not _wait_local_port(port, proc, timeout=3.0):
            if proc.poll() is not None:
                err_b = proc.stderr.read() if proc.stderr else b""
                _record_core_crash(f"{core}:{res['proto']}", err_b.decode("utf-8", "ignore"))
                res["status"] = "CRASH"
            else:
                _record_core_crash(f"{core}:{res['proto']}", f"port {port} not ready in 3.0s")
                res["status"] = "TIMEOUT"
            return res

        t0 = time.time()
        trace = curl_text(["-s", "-m", str(trace_t), "--socks5-hostname",
                           f"127.0.0.1:{port}",
                           "https://www.cloudflare.com/cdn-cgi/trace"], trace_t)
        ping = int((time.time() - t0) * 1000)

        loc = re.search(r"^loc=([A-Z]{2})$", trace, re.M)
        if not loc or ping > max_latency_ms:
            res["status"] = "TIMEOUT" if not loc else "SLOW"
            return res
        ip_m = re.search(r"^ip=(\S+)$", trace, re.M)
        res.update(alive=True, ping=ping, loc=loc.group(1),
                   ip=ip_m.group(1) if ip_m else "")

        # Special Exception for Iran (IR):
        # Iran configs cannot unlock Gemini, but are kept as a special domestic/intranet/tunnel
        # utility if they pass the quality battery (keep-alive, download, upload).
        if res["loc"] == "IR":
            res["gemini"] = False
            res["status"] = "PASS_IRAN"
            if qcfg["enabled"]:
                q_ok, q_why = quality_battery(port, qcfg, workdir)
                res["quality_ok"] = q_ok
                res["q_fail"] = q_why
                if not q_ok:
                    res["status"] = "IRAN_QFAIL"
            return res

        eff_allowed = xray_allowed if (core == "xray" and xray_allowed is not None) else allowed
        if res["loc"] not in eff_allowed or not country_sub_allowed(res["loc"], item, country_allowed_subs):
            res["status"] = "OTHER_COUNTRY"
            return res

        # deep Gemini check:
        # Request gemini.google.com/app with -i (include response headers) without -L.
        # Avoiding -L prevents curl from getting stuck/timed out on Google's /sorry/ captcha page.
        # - HTTP 200: Direct app shell. We check body size, geo-block text, and vXmutd country.
        # - HTTP 301/302/303/307: Redirect to accounts.google.com, consent.google.com, or sorry.
        #   If it redirects to a valid Google domain (and NOT support.google.com), it's a valid node!
        gemini_cmd = [
            "-s", "-i", "-m", str(gemini_timeout),
            "--socks5-hostname", f"127.0.0.1:{port}",
            "-H", "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
            "-H", "Accept-Language: en-US,en;q=0.9",
            "https://gemini.google.com/app"
        ]
        rc, gout = curl_run(gemini_cmd, gemini_timeout)
        header_text, _, body = gout.partition("\r\n\r\n")
        if not body:
            header_text, _, body = gout.partition("\n\n")

        lines = header_text.splitlines()
        status_line = lines[0] if lines else ""
        code_match = re.search(r"HTTP/\S+\s+(\d+)", status_line)
        code = code_match.group(1) if code_match else ""

        loc_header = ""
        for l in lines:
            if l.lower().startswith("location:"):
                loc_header = l.partition(":")[2].strip().lower()
                break

        body_lower = body.lower()
        has_block_text = any(pat in body_lower for pat in BLOCKED_PATTERNS)

        # Extract Google's actual detected country code from WIZ_global_data
        # Format in Gemini web app HTML: "vXmutd":"%.@.\"US\",\"ZZ\",..."
        g_loc_match = re.search(r'["\']vXmutd["\']\s*:\s*["\']%\.@\.\\?["\']([A-Z]{2})\\?["\']', body)
        google_loc = g_loc_match.group(1).upper() if g_loc_match else ""
        res["google_loc"] = google_loc

        # Google detected country validation:
        # 1. Must NOT be an unsupported/sanctioned Gemini country (RU, IR, CN, KP, CU, SY, BY)
        # 2. If google_loc is detected, it must be in the allowed_countries list
        google_geo_ok = True
        if google_loc:
            if google_loc in UNSUPPORTED_GEMINI_COUNTRIES or google_loc not in eff_allowed:
                google_geo_ok = False

        gemini_pass = False
        if rc == 0 and google_geo_ok and not has_block_text:
            if code == "200" and len(body) > MIN_GEMINI_HTML_LEN:
                gemini_pass = True
            elif code in ("301", "302", "303", "307"):
                # Must NOT redirect to support.google.com (unsupported region article)
                # and must target a legitimate Google domain (accounts, consent, sorry, gemini)
                if ("support.google.com" not in loc_header and
                        any(dom in loc_header for dom in ("gemini.google.com", "accounts.google.com", "consent.google.com", "google.com"))):
                    gemini_pass = True

        if gemini_pass:
            res["gemini"] = True
            res["status"] = "PASS_GEMINI"
        else:
            res["status"] = "GEMINI_BLOCKED"

        # stage 3: quality battery for everything about to enter the sub
        if qcfg["enabled"]:
            q_ok, q_why = quality_battery(port, qcfg, workdir)
            res["quality_ok"] = q_ok
            res["q_fail"] = q_why
            if not q_ok and res["status"] == "PASS_GEMINI":
                res["status"] = "GEMINI_QFAIL"
        return res
    except Exception:
        res["status"] = "ERROR"
        return res
    finally:
        if proc is not None:
            proc.kill()
            try:
                proc.wait(timeout=3)
            except Exception:
                pass
        try:
            os.remove(cfg_path)
        except OSError:
            pass


# ---------------------------------------------------------------- greynoise

def extract_candidate_ips(r):
    ips = set()
    egress_ip = r.get("ip", "")
    if egress_ip and re.match(r"^\d+\.\d+\.\d+\.\d+$", egress_ip):
        ips.add(egress_ip)
    m = re.search(r"@([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+):", r.get("raw", ""))
    if m:
        ips.add(m.group(1))
    return ips


GREYNOISE_CACHE_DEFAULT = ".cache/greynoise_cache.json"
GREYNOISE_CACHE_TTL_S = 7 * 86400  # 7 days


def _load_greynoise_cache(cache_path, ttl_s=GREYNOISE_CACHE_TTL_S):
    if not cache_path or not os.path.isfile(cache_path):
        return {}
    now = time.time()
    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        if not isinstance(raw, dict):
            return {}
        out = {}
        for ip, entry in raw.items():
            if not isinstance(entry, dict):
                continue
            cls = str(entry.get("cls", "")).lower()
            ts = float(entry.get("ts", 0))
            if cls and cls != "error" and (now - ts) < ttl_s:
                out[ip] = {"cls": cls, "ts": ts}
        return out
    except Exception:
        return {}


def _save_greynoise_cache(cache_path, cache):
    if not cache_path:
        return
    try:
        parent = os.path.dirname(os.path.abspath(cache_path))
        os.makedirs(parent, exist_ok=True)
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=2, sort_keys=True)
    except Exception:
        pass


def query_greynoise_classification(ip, timeout=4, api_key=None):
    """
    Query GreyNoise Community API for IP threat intelligence.
    Uses optional GREYNOISE_API_KEY env var (header 'key').
    Retries once on HTTP 429 rate-limit.
    Returns: 'clean', 'unknown', 'benign', 'suspicious', 'malicious', or 'error'
    """
    if not ip or not re.match(r"^\d+\.\d+\.\d+\.\d+$", ip):
        return "clean"
    url = f"https://api.greynoise.io/v3/community/{ip}"
    headers = {"User-Agent": "curl/8.2.1"}
    key = (api_key if api_key is not None else os.environ.get("GREYNOISE_API_KEY", "")).strip()
    if key:
        headers["key"] = key
    for attempt in (1, 2):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = json.loads(resp.read().decode())
                return data.get("classification", "unknown").lower()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return "clean"  # 404 = IP not observed scanning the internet
            if e.code == 429 and attempt == 1:
                time.sleep(1.2)
                continue
            return "error"
        except Exception:
            return "error"
    return "error"


def filter_candidates_by_greynoise(candidates, blocked_classes, max_workers=4,
                                   stats_out=None, cache_path=GREYNOISE_CACHE_DEFAULT):
    """
    Check egress and server IPs of candidate configs against GreyNoise Community API.
    - Uses a 7-day JSON cache (default: .cache/greynoise_cache.json) to skip repeat IPs.
    - NEVER caches 'error' (rate-limit/timeout), so unchecked IPs are retried on the next run.
    - Fails-open on API errors or timeouts (unchecked IPs stay in the sub for this run).
    Returns: (kept_candidates, excluded_candidates)
    """
    if not candidates or not blocked_classes:
        return list(candidates), []

    cand_ips = {}
    all_ips = set()
    for r in candidates:
        ips = extract_candidate_ips(r)
        cand_ips[id(r)] = ips
        all_ips.update(ips)

    unique_ips = sorted(list(all_ips))
    if not unique_ips:
        return list(candidates), []

    eff_cache_path = os.environ.get("GREYNOISE_CACHE_PATH", cache_path) if cache_path else None
    cache = _load_greynoise_cache(eff_cache_path) if eff_cache_path else {}
    now = time.time()

    ip_classifications = {}
    uncached_ips = []
    cached_hits = 0
    for ip in unique_ips:
        if ip in cache:
            ip_classifications[ip] = cache[ip]["cls"]
            cached_hits += 1
        else:
            uncached_ips.append(ip)

    if uncached_ips:
        rate_limited = threading.Event()

        def _query(ip):
            if rate_limited.is_set():
                return "error"
            cls = query_greynoise_classification(ip)
            if cls == "error":
                # Keep checking conservatively only for first transient error;
                # if multiple errors occur back-to-back, caller still fails-open.
                return "error"
            return cls

        with ThreadPoolExecutor(max_workers=min(max_workers, len(uncached_ips))) as ex:
            futs = {ex.submit(_query, ip): ip for ip in uncached_ips}
            consec_errors = 0
            for fut in futs:
                ip = futs[fut]
                try:
                    cls = fut.result()
                except Exception:
                    cls = "error"
                ip_classifications[ip] = cls
                if cls == "error":
                    consec_errors += 1
                    if consec_errors >= 3:
                        rate_limited.set()
                else:
                    consec_errors = 0
                    cache[ip] = {"cls": cls, "ts": now}

        if eff_cache_path:
            _save_greynoise_cache(eff_cache_path, cache)

    if stats_out is not None:
        cls_counts = Counter(ip_classifications.values())
        stats_out.update({
            "ips": len(unique_ips),
            "cached": cached_hits,
            "clean": cls_counts.get("clean", 0),
            "errors": cls_counts.get("error", 0),
            "flagged": sum(cls_counts.get(c, 0) for c in blocked_classes),
        })

    kept = []
    excluded = []
    for r in candidates:
        ips = cand_ips.get(id(r), set())
        bad_class = None
        for ip in ips:
            cls = ip_classifications.get(ip, "clean")
            if cls in blocked_classes:
                bad_class = (cls, ip)
                break
        if bad_class:
            r["greynoise_class"] = bad_class[0]
            r["greynoise_ip"] = bad_class[1]
            excluded.append(r)
        else:
            kept.append(r)

    return kept, excluded


# ---------------------------------------------------------------- report

def sub_short_name(url):
    m = re.search(r"github(?:usercontent)?\.com/([^/]+)/|cdn\.jsdelivr\.net/gh/([^/@]+)", url)
    owner = ((m.group(1) or m.group(2)) + "/") if m else ""
    tail = [p for p in url.rstrip("/").split("/") if p]
    return (owner + (tail[-1] if tail else ""))[:42]


def write_report(path, sub_stats, summary, gemini_ok, started, prefix):
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    run_link = (f"https://github.com/{repo}/actions/runs/{run_id}"
                if repo and run_id else "_local run_")
    xray_ver = os.environ.get("XRAY_VERSION", "n/a")
    sb_ver = os.environ.get("SINGBOX_VERSION", "n/a")
    cc = Counter(r["loc"] for r in gemini_ok)
    pc = Counter(r.get("proto") or proto_label(r["raw"]) for r in gemini_ok)
    s = summary

    lines = ["# Github-Gemini — Build Report", ""]
    lines.append(f"- **Run:** {run_link}")
    lines.append(f"- **Date (UTC):** {time.strftime('%Y-%m-%d %H:%M')}")
    lines.append(f"- **Duration:** {int((time.time() - started) / 60)} min")
    lines.append(f"- **Xray core:** {xray_ver}")
    lines.append(f"- **Sing-box core:** {sb_ver}")
    lines += ["", "## Funnel", ""]
    if s.get("no_fp"):
        lines.append(f"- **No-fingerprint excluded:** {s['no_fp']} configs "
                     f"(require_fingerprint=true — no uTLS fp in link)")
    lines.append(f"- **Tested:** {s['tested']} configs — **alive:** {s['alive']} "
                 f"({s['allowed_alive']} in allowed countries, "
                 f"{s['foreign_alive']} in other countries skipped)")
    lines.append(f"- **Gemini-OK:** {s['raw_gemini']} of {s['allowed_alive']} "
                 f"({s['blocked']} Gemini-blocked)")
    if s["qf"]:
        qs = ", ".join(f"{k}={v}" for k, v in
                       sorted(s["qf"].items(), key=lambda x: -x[1]))
        lines.append(f"- **Quality rejects:** {sum(s['qf'].values())} ({qs}) — "
                     f"ka=keep-alive, jitter, dl=download/speed, up=upload")
    if s.get("gn_enabled"):
        gn_st = s.get("gn_stats") or {}
        gn_exc = s.get("gn_excluded", 0)
        cfg_word = "config" if gn_exc == 1 else "configs"
        if gn_st:
            cached_note = f", {gn_st['cached']} cached" if gn_st.get("cached") else ""
            lines.append(
                f"- **GreyNoise check:** {gn_exc} {cfg_word} excluded "
                f"(checked {gn_st.get('ips', 0)} unique IPs{cached_note} — "
                f"{gn_st.get('clean', 0)} clean, {gn_st.get('errors', 0)} API/rate-limit errors)"
            )
        else:
            lines.append(
                f"- **GreyNoise excluded:** {gn_exc} {cfg_word} "
                f"(super-noisy / suspicious / malicious scanner IPs filtered out)"
            )
    lines.append(f"- **In sub:** **{s['in_sub']}** configs = "
                 f"**{s['gemini_in_sub']}** \u264aGemini"
                 + (f" + **{s['iran_in_sub']}** Iran (\U0001f1ee\U0001f1f7 domestic/tunnel)" if s.get("iran_in_sub") else "")
                 + f" + **{s['alive_in_sub']}** alive-only "
                 f"(allowed country, no Gemini, passed quality)")
    if s.get("alive_excluded"):
        lines.append(f"- **Excluded alive-only:** {s['alive_excluded']} configs "
                     f"passed quality but are NOT in the sub "
                     f"(include_alive_no_gemini=false)")
    lines += ["", "## \u264aGemini configs in sub by country", ""]
    if cc:
        sb_cc = Counter(r["loc"] for r in gemini_ok if (r.get("core") or core_for_link(r["raw"])) == "singbox")
        xr_cc = Counter(r["loc"] for r in gemini_ok if (r.get("core") or core_for_link(r["raw"])) == "xray")
        lines += ["| Country | Sing-box core | Xray core |", "|---|---|---|"]
        for c, _ in cc.most_common():
            lines.append(f"| {c} {flag_of(c)} | {sb_cc.get(c, 0)} | {xr_cc.get(c, 0)} |")
    else:
        lines.append("_none_")
    lines += ["", "## Protocols in sub", ""]
    if pc:
        lines += ["| Protocol / Transport | Count |", "|---|---|"]
        for p_name, n in pc.most_common():
            lines.append(f"| {p_name} | {n} |")
    else:
        lines.append("_none_")
    lines += ["", "## Per-subscription performance", "",
              "| # | Subscription | Fetched | Unique | Alive | Gemini OK |",
              "|---|---|---|---|---|---|"]
    for i, st in enumerate(sub_stats, 1):
        lines.append(f"| {i} | {sub_short_name(st['url'])} | {st['fetched']} | "
                     f"{st['unique']} | {st['alive']} | {st['gemini']} |")
    tot = {k: sum(s[k] for s in sub_stats)
           for k in ("fetched", "unique", "alive", "gemini")}
    lines.append(f"| | **TOTAL** | **{tot['fetched']}** | **{tot['unique']}** | "
                 f"**{tot['alive']}** | **{tot['gemini']}** |")
    if repo:
        lines += ["", f"**Subscription:** https://raw.githubusercontent.com/"
                      f"{repo}/main/{prefix}.txt"]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Github-Gemini subscription builder")
    ap.add_argument("--settings", default="settings.json")
    ap.add_argument("--configs-file", help="skip downloads; test this local file")
    ap.add_argument("--out-prefix", default="Github-Gemini")
    ap.add_argument("--xray", help="path to xray binary")
    ap.add_argument("--singbox", help="path to sing-box binary")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--max-configs", type=int)
    ap.add_argument("--dry-run", action="store_true",
                    help="parse + dedup only, no testing")
    args = ap.parse_args()

    settings = {}
    if os.path.isfile(args.settings):
        with open(args.settings, "r", encoding="utf-8") as f:
            settings = json.load(f)

    allowed = set(settings.get("allowed_countries",
                 ["US", "CA", "DE", "FR", "NL", "GB", "CH", "NO", "TR", "AE", "SG", "AU", "NZ", "FI", "SE", "IE", "BE"]))
    xray_allowed = (
        {c.upper() for c in settings["xray_allowed_countries"]}
        if "xray_allowed_countries" in settings else None
    )
    country_allowed_subs = {
        k.upper(): v for k, v in settings.get("country_allowed_subs", {}).items() if v
    }
    workers = args.workers or int(settings.get("workers", 24))
    max_latency = int(settings.get("max_latency_ms", 5000))
    gemini_timeout = int(settings.get("gemini_timeout_s", 6))
    base_port = int(settings.get("base_port", 28100))
    max_configs = args.max_configs or int(settings.get("max_configs", 20000))
    budget_min = float(settings.get("runtime_budget_min", 90))
    include_alive = bool(settings.get("include_alive_no_gemini", True))
    enable_singbox = bool(settings.get("enable_singbox", True))
    enable_xray = bool(settings.get("enable_xray", True))
    require_fp = bool(settings.get("require_fingerprint", False))
    allow_ss2022 = bool(settings.get("allow_ss2022", True))
    allow_vmess = bool(settings.get("allow_vmess", True))
    allow_wireguard = bool(settings.get("allow_wireguard", True))
    gn_enabled = bool(settings.get("greynoise_filter", True))
    gn_blocked = set(c.lower() for c in settings.get("greynoise_block_classifications", ["suspicious", "malicious"]))
    qcfg = {
        "enabled":        bool(settings.get("quality_test", True)),
        "ka_requests":    int(settings.get("ka_requests", 6)),
        "ka_req_timeout": int(settings.get("ka_req_timeout", 2)),
        "ka_spread":      float(settings.get("ka_spread", 8)),
        "dl_bytes":       int(settings.get("dl_bytes", 2500000)),
        "dl_min_bps":     int(settings.get("dl_min_bps", 30000)),
        "dl_stall":       int(settings.get("dl_stall_secs", 3)),
        "dl_max":         int(settings.get("dl_max_secs", 12)),
        "up_bytes":       int(settings.get("up_bytes", 524288)),
        "up_max":         int(settings.get("up_max_secs", 10)),
    }

    started = time.time()
    print("=" * 70)
    print("       GITHUB-GEMINI SUBSCRIPTION BUILDER")
    print(f"       workers={workers}  max_latency={max_latency}ms  "
          f"countries={','.join(sorted(allowed))}")
    print("=" * 70, flush=True)

    # 1. collect configs
    if args.configs_file:
        items, sub_stats = load_local_configs(
            args.configs_file, require_fp,
            allow_ss2022=allow_ss2022, allow_vmess=allow_vmess, allow_wireguard=allow_wireguard)
    else:
        urls = settings.get("subscription_urls", [])
        if not urls:
            print("[!] no subscription_urls in settings and no --configs-file")
            sys.exit(2)
        disabled_protos = [
            name for name, on in (("SS-2022", allow_ss2022), ("VMess", allow_vmess), ("WireGuard", allow_wireguard)) if not on
        ]
        note = f" ({', '.join(disabled_protos)} disabled)" if disabled_protos else ""
        print(f"[*] downloading {len(urls)} subscriptions{note} ...", flush=True)
        items, sub_stats = download_subs(
            urls, require_fp,
            allow_ss2022=allow_ss2022, allow_vmess=allow_vmess, allow_wireguard=allow_wireguard)

    # Filter to enabled cores and always order Sing-box before Xray
    if not enable_singbox and not enable_xray:
        print("[!] both enable_singbox and enable_xray are false — nothing to test")
        sys.exit(2)
    items = [
        it for it in items
        if (enable_singbox and core_for_link(it["raw"]) == "singbox")
        or (enable_xray and core_for_link(it["raw"]) == "xray")
    ]
    sb_count = sum(1 for it in items if core_for_link(it["raw"]) == "singbox")
    xr_count = sum(1 for it in items if core_for_link(it["raw"]) == "xray")
    items.sort(key=lambda it: 0 if core_for_link(it["raw"]) == "singbox" else 1)

    total_no_fp = sum(st.get("no_fp", 0) for st in sub_stats)
    total_unique = len(items)
    if total_unique > max_configs:
        items = items[:max_configs]
    print(f"[+] unique configs: {total_unique} (sing-box: {sb_count}, xray: {xr_count})"
          + (f" (testing first {len(items)})" if total_unique > len(items) else "")
          + (f" | excluded {total_no_fp} without fingerprint"
             if require_fp and total_no_fp else ""))

    if args.dry_run:
        ok = sum(1 for it in items
                 if link_outbound(it["raw"]) is not None or singbox_outbound(it["raw"]) is not None)
        print(f"[dry-run] parseable: {ok}/{len(items)}  "
              f"unsupported: {len(items) - ok}")
        for st in sub_stats:
            print(f"    {st['url'][:70]:<70} fetched={st['fetched']} unique={st['unique']}")
        sys.exit(0)

    # 2. cores (sing-box first, then xray)
    singbox_path = None
    if enable_singbox:
        singbox_path = find_singbox(args.singbox)
        if singbox_path:
            print(f"[+] sing-box: {singbox_path}")
        elif not enable_xray:
            print("[!] sing-box binary not found — pass --singbox PATH")
            sys.exit(2)
        else:
            print("[!] sing-box binary not found — sing-box protocols (hy2/tuic/anytls/ss2022/naive) will be skipped")
    else:
        print("[*] sing-box disabled via settings.json (enable_singbox=false)")

    xray_path = None
    if enable_xray:
        xray_path = find_xray(args.xray)
        if not xray_path:
            print("[!] xray binary not found — pass --xray PATH")
            sys.exit(2)
        print(f"[+] xray: {xray_path}")
    else:
        print("[*] xray disabled via settings.json (enable_xray=false)")

    workdir = os.path.join(os.environ.get("RUNNER_TEMP", os.environ.get("TEMP", "/tmp")),
                           "gemini_tester")
    os.makedirs(workdir, exist_ok=True)

    # 3. phased parallel test: sing-box phase FIRST, then xray phase
    sb_items = [it for it in items if core_for_link(it["raw"]) == "singbox"] if enable_singbox and singbox_path else []
    xr_items = [it for it in items if core_for_link(it["raw"]) == "xray"] if enable_xray and xray_path else []
    phases = []
    if sb_items:
        phases.append(("sing-box", sb_items))
    if xr_items:
        phases.append(("xray", xr_items))
    total_to_test = len(sb_items) + len(xr_items)

    print(f"[*] testing {total_to_test} configs with {workers} workers "
          f"(order: {' -> '.join(p[0] for p in phases) or 'none'}, budget {budget_min:.0f} min) ...", flush=True)

    results = []
    deadline = started + budget_min * 60
    done = 0
    for phase_name, phase_items in phases:
        if time.time() > deadline:
            tprint(f"[!] runtime budget reached before {phase_name} phase")
            break
        print(f"[*] --- Phase: {phase_name} ({len(phase_items)} configs) ---", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = {pool.submit(test_config, xray_path, singbox_path, it, base_port, max_latency,
                                allowed, gemini_timeout, workdir, qcfg, country_allowed_subs,
                                xray_allowed): it
                    for it in phase_items}
            for fut in as_completed(futs):
                done += 1
                res = fut.result()
                results.append(res)
                name = res["name"][:38]
                tag = f"[{done}/{total_to_test}]"
                g_hint = f" (Google:{res['google_loc']})" if res.get("google_loc") and res["google_loc"] != res["loc"] else ""
                if res["status"] == "PASS_GEMINI":
                    tprint(f"{tag} PASS {res['loc']} {res['ping']:>5}ms gemini=OK{g_hint}  {name}")
                elif res["status"] == "GEMINI_QFAIL":
                    tprint(f"{tag} QF   {res['loc']} {res['ping']:>5}ms "
                           f"gemini=OK qfail={res['q_fail']}  {name}")
                elif res["status"] == "PASS_IRAN":
                    tprint(f"{tag} PASS IR {res['ping']:>5}ms iran=OK (quality passed)  {name}")
                elif res["status"] == "IRAN_QFAIL":
                    tprint(f"{tag} QF   IR {res['ping']:>5}ms iran=FAIL qfail={res['q_fail']}  {name}")
                elif res["status"] == "GEMINI_BLOCKED":
                    blk_hint = f" (Google:{res['google_loc']})" if res.get("google_loc") else ""
                    tprint(f"{tag} blk  {res['loc']} {res['ping']:>5}ms gemini=NO{blk_hint}  {name}")
                elif res["status"] == "OTHER_COUNTRY":
                    tprint(f"{tag} skip {res['loc']:>2} {res['ping']:>5}ms           {name}")
                elif res["alive"]:
                    tprint(f"{tag} slow {res['loc']:>2} {res['ping']:>5}ms           {name}")
                else:
                    tprint(f"{tag} dead          --              {name}")
                if time.time() > deadline and done < total_to_test:
                    tprint(f"[!] runtime budget reached — cancelling remaining tests")
                    for f2 in futs:
                        f2.cancel()
                    break
        with _CORE_CRASH_LOCK:
            phase_crashes = [(k, v, _CORE_CRASH_SAMPLES.get(k, []))
                             for k, v in sorted(_CORE_CRASH_COUNTS.items())
                             if k.startswith(phase_name.replace("-", "") + ":")]
        if phase_crashes:
            print(f"[!] {phase_name} early-exit diagnostics:", flush=True)
            for k, cnt, samples in phase_crashes:
                print(f"    - {k}: {cnt} crashed", flush=True)
                for s in samples:
                    print(f"        {s}", flush=True)

    # 4. build subscription (quality gate applies to every entry)
    gemini_ok = sorted([r for r in results if r["gemini"] and r["quality_ok"]],
                       key=lambda r: r["ping"])
    iran_ok = sorted([r for r in results if r["loc"] == "IR" and r["alive"] and r["quality_ok"]],
                     key=lambda r: r["ping"])
    alive_only = sorted([r for r in results if r["alive"] and not r["gemini"]
                         and r["loc"] in allowed and r["loc"] != "IR" and r["quality_ok"]],
                        key=lambda r: r["ping"])

    # GreyNoise threat intelligence filter (drop suspicious/malicious scanner IPs)
    gn_excluded = []
    gn_stats = {}
    if gn_enabled and gn_blocked:
        candidates = gemini_ok + iran_ok + (alive_only if include_alive else [])
        if candidates:
            print()
            print(f"[*] Checking GreyNoise threat intelligence for {len(candidates)} candidates "
                  f"(blocking: {', '.join(sorted(gn_blocked))})...")
            _, gn_excluded = filter_candidates_by_greynoise(candidates, gn_blocked, stats_out=gn_stats)
            if gn_excluded:
                excluded_ids = {id(r) for r in gn_excluded}
                gemini_ok = [r for r in gemini_ok if id(r) not in excluded_ids]
                iran_ok = [r for r in iran_ok if id(r) not in excluded_ids]
                alive_only = [r for r in alive_only if id(r) not in excluded_ids]
                print(f"[-] GreyNoise excluded {len(gn_excluded)} configs (suspicious/malicious scanner noise):")
                for ex in gn_excluded:
                    ip_disp = ex.get("greynoise_ip") or ex.get("ip") or "unknown"
                    print(f"    - [{ex.get('greynoise_class', '').upper()}] {ip_disp:15} | {ex.get('loc', '??')} | {ex.get('name', '')}")
            else:
                print(f"[+] GreyNoise check done ({gn_stats.get('ips', 0)} IPs checked, {gn_stats.get('errors', 0)} errors) — all candidates passed!")

    final_links = []
    for r in gemini_ok:
        final_links.append(rename_link(r["raw"], build_prefix(r["loc"], True)
                                       + strip_old_prefix(r["name"])))
    for r in iran_ok:
        final_links.append(rename_link(r["raw"], build_prefix(r["loc"], False)
                                       + strip_old_prefix(r["name"])))
    if include_alive:
        for r in alive_only:
            final_links.append(rename_link(r["raw"], build_prefix(r["loc"], False)
                                           + strip_old_prefix(r["name"])))

    # per-sub stats
    by_sub = {st["url"]: st for st in sub_stats}
    for r in results:
        st = by_sub.get(r.get("sub"))
        if not st:
            continue
        if r["alive"]:
            st["alive"] += 1
            if r["gemini"]:
                st["gemini"] += 1

    print()
    print("=" * 80)
    print("  PER-SUBSCRIPTION PERFORMANCE REPORT")
    print("=" * 80)
    alive_count = sum(1 for r in results if r["alive"])
    allowed_alive = [r for r in results if r["alive"] and r["loc"] in allowed]
    raw_gemini = sum(1 for r in results if r["gemini"])
    foreign = alive_count - len(allowed_alive)
    blocked = len(allowed_alive) - raw_gemini
    qf = Counter(r["q_fail"] for r in results
                 if r["alive"] and r["loc"] in allowed and r["q_fail"])
    print(f"  tested={len(results)}  alive={alive_count}  "
          f"(allowed countries: {len(allowed_alive)}, other: {foreign} skipped)")
    print(f"  gemini_ok={raw_gemini}/{len(allowed_alive)}  "
          f"({blocked} gemini-blocked)")
    if qf:
        print("  quality rejects: " + "  ".join(
            f"{k}:{v}" for k, v in qf.most_common()))
    if gn_excluded:
        print(f"  greynoise rejects: {len(gn_excluded)} (suspicious/malicious scanner noise)")
    print(f"  IN SUB: {len(final_links)} = {len(gemini_ok)} with \u264aGemini"
          + (f" + {len(iran_ok)} Iran (IR\U0001f1ee\U0001f1f7 domestic)" if iran_ok else "")
          + (f" + {len(alive_only)} alive-only" if include_alive else
             (f"  (+{len(alive_only)} alive-only excluded: "
              f"include_alive_no_gemini=false)" if alive_only else "")))
    summary = {
        "tested": len(results),
        "alive": alive_count,
        "allowed_alive": len(allowed_alive),
        "foreign_alive": foreign,
        "raw_gemini": raw_gemini,
        "blocked": blocked,
        "qf": dict(qf),
        "gn_enabled": gn_enabled and bool(gn_blocked),
        "gn_excluded": len(gn_excluded),
        "gn_stats": gn_stats,
        "gemini_in_sub": len(gemini_ok),
        "iran_in_sub": len(iran_ok),
        "alive_in_sub": len(alive_only) if include_alive else 0,
        "alive_excluded": 0 if include_alive else len(alive_only),
        "in_sub": len(final_links),
        "no_fp": total_no_fp,
    }
    print(f"  {'#':<3} {'subscription':<42} {'fetched':>7} {'unique':>7} "
          f"{'alive':>6} {'gemini':>6}")
    print("  " + "-" * 78)
    for i, st in enumerate(sub_stats, 1):
        print(f"  {i:<3} {sub_short_name(st['url']):<42} {st['fetched']:>7} "
              f"{st['unique']:>7} {st['alive']:>6} {st['gemini']:>6}")
    tot = {k: sum(s[k] for s in sub_stats)
           for k in ("fetched", "unique", "alive", "gemini")}
    print("  " + "-" * 78)
    print(f"  {'ALL':<3} {'OVERALL TOTALS':<42} {tot['fetched']:>7} "
          f"{tot['unique']:>7} {tot['alive']:>6} {tot['gemini']:>6}")
    cc = Counter(r["loc"] for r in gemini_ok)
    if cc:
        print("  Gemini-OK by country: " + "  ".join(
            f"{c}:{n}" for c, n in cc.most_common()))
    pc = Counter(r.get("proto") or proto_label(r["raw"]) for r in gemini_ok)
    if pc:
        print("  Gemini-OK by protocol: " + "  ".join(
            f"{p}:{n}" for p, n in pc.most_common()))

    # 5. write outputs (UTF-8, no BOM, LF)
    if final_links:
        plain = os.path.abspath(f"{args.out_prefix}-plain.txt")
        b64_file = os.path.abspath(f"{args.out_prefix}.txt")
        with open(plain, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(final_links) + "\n")
        blob = base64.b64encode("\n".join(final_links).encode("utf-8")).decode()
        with open(b64_file, "w", encoding="utf-8", newline="\n") as f:
            f.write(blob + "\n")
        print()
        print(f"[+] wrote {len(final_links)} configs:")
        print(f"    {b64_file}")
        print(f"    {plain}")
        report_path = os.path.abspath("REPORT.md")
        write_report(report_path, sub_stats, summary, gemini_ok,
                     started, args.out_prefix)
        print(f"    {report_path}")
        repo = os.environ.get("GITHUB_REPOSITORY")
        if repo:
            print(f"    sub link: https://raw.githubusercontent.com/{repo}/main/{args.out_prefix}.txt")
            print(f"    jsDelivr: https://cdn.jsdelivr.net/gh/{repo}@main/{args.out_prefix}.txt")
        print(f"[*] total runtime: {int((time.time() - started) / 60)} min")
        sys.exit(0)

    print(f"[!] zero configs passed — keeping previous sub "
          f"(no output written). runtime: {int((time.time() - started) / 60)} min")
    sys.exit(3)


if __name__ == "__main__":
    main()
