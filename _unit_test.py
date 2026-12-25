import base64
import json

import tester

# --- vless h2 ---
o = tester.link_outbound(
    'vless://uuid@h2.example.com:443?security=tls&type=h2&host=h2.example.com&path=%2Fh2&sni=h2.example.com#t')
assert o['streamSettings']['network'] == 'http', o['streamSettings']
assert o['streamSettings']['httpSettings'] == {'path': '/h2', 'host': ['h2.example.com']}, \
    o['streamSettings']['httpSettings']
print('vless h2 OK')

# --- vmess h2 ---
vm = base64.b64encode(json.dumps({'add': 'vh2.com', 'port': '443', 'id': 'x',
                                  'net': 'h2', 'path': '/vm', 'host': 'vh2.com',
                                  'tls': 'tls', 'ps': 't'}).encode()).decode()
o2 = tester.link_outbound('vmess://' + vm)
assert o2['streamSettings']['network'] == 'http', o2['streamSettings']
assert o2['streamSettings']['httpSettings']['path'] == '/vm'
print('vmess h2 OK')

# --- trojan h2 ---
o3 = tester.link_outbound('trojan://pw@th2.com:443?security=tls&sni=th2.com&type=h2&host=th2.com&path=%2Ft#t')
assert o3['streamSettings']['network'] == 'http', o3['streamSettings']
assert 'host' in o3['streamSettings']['httpSettings']
print('trojan h2 OK')

# --- legacy ss banned; ss-2022 allowed via sing-box ---
assert 'ss://' not in tester.XRAY_SCHEMES
assert tester.link_outbound('ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#x') is None
assert tester.singbox_outbound('ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#x') is None
ss22_link = 'ss://' + base64.b64encode(b'2022-blake3-aes-256-gcm:j4DddfVg3zON1s3Wfbmdn2WWhLCWAaOJyKqdeKvxh4A=').decode() + '@1.2.3.4:8388#s22'
links = tester.content_to_links('ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#old\n' + ss22_link + '\nvless://u@2.3.4.5:443?security=tls#y')
assert links == [ss22_link, 'vless://u@2.3.4.5:443?security=tls#y'], links
links_no_ss = tester.content_to_links('ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#old\n' + ss22_link + '\nvless://u@2.3.4.5:443?security=tls#y', allow_ss2022=False)
assert links_no_ss == ['vless://u@2.3.4.5:443?security=tls#y'], links_no_ss
links_no_vmess = tester.content_to_links('vmess://' + vm + '\nvless://u@2.3.4.5:443?security=tls#y', allow_vmess=False)
assert links_no_vmess == ['vless://u@2.3.4.5:443?security=tls#y'], links_no_vmess
sb_ss22 = tester.singbox_outbound(ss22_link)
assert sb_ss22 and sb_ss22['type'] == 'shadowsocks' and sb_ss22['method'] == '2022-blake3-aes-256-gcm', sb_ss22
assert tester.link_has_fp(ss22_link) is True
assert tester.link_has_fp('ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#old') is False
print('legacy ss banned + ss-2022 OK')

# --- ws/grpc/tls still fine ---
o4 = tester.link_outbound('vless://u@w.com:443?security=tls&type=ws&host=w.com&path=%2Fws#z')
assert o4['streamSettings']['wsSettings']['path'] == '/ws'
o5 = tester.link_outbound('vless://u@g.com:443?security=reality&type=grpc&serviceName=svc&pbk=PK&sid=1&fp=chrome&sni=g.com#z')
assert o5['streamSettings']['grpcSettings']['serviceName'] == 'svc'
print('ws/grpc OK')

# --- fingerprint gate ---
assert tester.link_has_fp('vless://u@a.com:443?security=reality&pbk=X&sni=a.com#r') is True
assert tester.link_has_fp('vless://u@a.com:443?security=tls&fp=chrome&sni=a.com#t') is True
assert tester.link_has_fp('vless://u@a.com:443?security=tls&sni=a.com#t') is False
assert tester.link_has_fp('vless://u@a.com:443?type=tcp#plain') is False
assert tester.link_has_fp('trojan://pw@a.com:443?security=tls&fp=firefox&sni=a.com#t') is True
assert tester.link_has_fp('trojan://pw@a.com:443?security=tls&sni=a.com#t') is False
vm_fp = base64.b64encode(json.dumps({'add': 'a.com', 'port': '443', 'id': 'x',
                                     'net': 'tcp', 'tls': 'tls', 'fp': 'chrome',
                                     'ps': 't'}).encode()).decode()
vm_nofp = base64.b64encode(json.dumps({'add': 'a.com', 'port': '443', 'id': 'x',
                                       'net': 'tcp', 'tls': 'tls',
                                       'ps': 't'}).encode()).decode()
assert tester.link_has_fp('vmess://' + vm_fp) is True
assert tester.link_has_fp('vmess://' + vm_nofp) is False
# faithful TLS outbound: no fp in link -> no fingerprint injected
o6 = tester.link_outbound('vless://u@t.com:443?security=tls&sni=t.com#z')
assert 'fingerprint' not in o6['streamSettings']['tlsSettings']
o7 = tester.link_outbound('vless://u@t.com:443?security=tls&fp=safari&sni=t.com#z')
assert o7['streamSettings']['tlsSettings']['fingerprint'] == 'safari'
o8 = tester.link_outbound('vless://u@r.com:443?security=reality&pbk=K&sni=r.com#z')
assert o8['streamSettings']['realitySettings']['fingerprint'] == 'chrome'
print('fp gate OK')

# --- fp_priority + deduplicate_by_fp_priority ---
# chrome wins over firefox / safari / unknown
chrome_link  = 'vless://uuid@srv.com:443?security=tls&fp=chrome&sni=srv.com#c'
firefox_link = 'vless://uuid@srv.com:443?security=tls&fp=firefox&sni=srv.com#f'
safari_link  = 'vless://uuid@srv.com:443?security=tls&fp=safari&sni=srv.com#s'
unknown_link = 'vless://uuid@srv.com:443?security=tls&fp=randomized&sni=srv.com#r'
nofp_link    = 'vless://uuid@srv.com:443?security=tls&sni=srv.com#n'

assert tester.fp_priority(chrome_link)  == (0, 1),  tester.fp_priority(chrome_link)
assert tester.fp_priority(firefox_link) == (1, 1),  tester.fp_priority(firefox_link)
assert tester.fp_priority(safari_link)  == (2, 1),  tester.fp_priority(safari_link)
assert tester.fp_priority(unknown_link) > (2, 1),   tester.fp_priority(unknown_link)
assert tester.fp_priority(nofp_link)    > (2, 1),   tester.fp_priority(nofp_link)

# Reality fp priority: chrome (0, 0) beats firefox (1, 0) and safari (2, 0)
reality_link = 'vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=chrome#re'
reality_ff   = 'vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=firefox#rf'
reality_sf   = 'vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=safari#rs'
assert tester.fp_priority(reality_link) == (0, 0), tester.fp_priority(reality_link)
assert tester.fp_priority(reality_ff)   == (1, 0), tester.fp_priority(reality_ff)
assert tester.fp_priority(reality_sf)   == (2, 0), tester.fp_priority(reality_sf)
assert tester.fp_priority(reality_link) < tester.fp_priority(reality_ff)
assert tester.fp_priority(reality_ff) < tester.fp_priority(reality_sf)

# base_signature strips fp= and normalizes params
assert tester.base_signature(chrome_link) == tester.base_signature(firefox_link)
assert tester.base_signature(chrome_link) == tester.base_signature(safari_link)
assert tester.base_signature(chrome_link) == tester.base_signature(nofp_link)

# Different server → different base_signature
other_link = 'vless://uuid@other.com:443?security=tls&fp=firefox&sni=other.com#o'
assert tester.base_signature(chrome_link) != tester.base_signature(other_link)

# security=reality vs security=tls → different configs (correctly separate)
plain_tls = 'vless://uuid@srv.com:443?security=tls&fp=chrome&sni=srv.com#c'
assert tester.base_signature(plain_tls) != tester.base_signature(reality_link)

# Reality IP vs Domain equivalence test (same uuid + port + pbk = same server)
r_user_ip = 'vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@91.107.179.0:10105?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality&fp=firefox&sni=play.google.com&pbk=PFC3JN1er1JE2vAemwRhNjewz8I4NUWP4XHf2Dza4Es&sid=12e321badd07906e#name1'
r_user_domain = 'vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@germany1.xorsand.eu:10105?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality&fp=chrome&sni=play.google.com&pbk=PFC3JN1er1JE2vAemwRhNjewz8I4NUWP4XHf2Dza4Es&sid=12e321badd07906e#name2'
assert tester.base_signature(r_user_ip) == tester.base_signature(r_user_domain)

def _item(link): return {'raw': link, 'name': 'test'}

# chrome wins regardless of insertion order
result = tester.deduplicate_by_fp_priority([_item(firefox_link), _item(chrome_link)])
assert len(result) == 1
assert result[0]['raw'] == chrome_link, result[0]['raw']

result2 = tester.deduplicate_by_fp_priority([_item(safari_link), _item(firefox_link)])
assert len(result2) == 1
assert result2[0]['raw'] == firefox_link, result2[0]['raw']

# In reality group: chrome beats firefox even if firefox is inserted first
result3 = tester.deduplicate_by_fp_priority([_item(reality_ff), _item(reality_link)])
assert len(result3) == 1
assert result3[0]['raw'] == reality_link, result3[0]['raw']

# Testing exact user case: IP with firefox vs Domain with chrome -> Domain with chrome wins!
result_user = tester.deduplicate_by_fp_priority([_item(r_user_ip), _item(r_user_domain)])
assert len(result_user) == 1
assert result_user[0]['raw'] == r_user_domain, result_user[0]['raw']

# Reverse order test: Domain with chrome first, IP with firefox second -> Domain with chrome wins!
result_user_rev = tester.deduplicate_by_fp_priority([_item(r_user_domain), _item(r_user_ip)])
assert len(result_user_rev) == 1
assert result_user_rev[0]['raw'] == r_user_domain, result_user_rev[0]['raw']

# different servers → both kept
result4 = tester.deduplicate_by_fp_priority([_item(chrome_link), _item(other_link)])
assert len(result4) == 2

# insertion order of winners is preserved
mixed = [_item(other_link), _item(safari_link), _item(firefox_link)]
result5 = tester.deduplicate_by_fp_priority(mixed)
assert len(result5) == 2
assert result5[0]['raw'] == other_link    # other_link comes first (different sig)
assert result5[1]['raw'] == firefox_link  # firefox beats safari

print('fp_priority / deduplicate_by_fp_priority OK')

# --- dedup_signature: vmess fp-aware pass-1 ---
import base64 as _b64, json as _json

def _vmess(fp=None, add='s.com', port='443', uid='uid'):
    o = {'add': add, 'port': port, 'id': uid, 'tls': 'tls', 'ps': 'n'}
    if fp: o['fp'] = fp
    return 'vmess://' + _b64.b64encode(_json.dumps(o).encode()).decode()

# Same server+port+id, different fp -> pass-1 keeps BOTH (fp in signature)
sig_cr = tester.dedup_signature(_vmess('chrome'))
sig_ff = tester.dedup_signature(_vmess('firefox'))
assert sig_cr != sig_ff, f'vmess chrome/firefox should differ in pass-1: {sig_cr}'

# Same server+port+id, same fp -> pass-1 deduplicates (identical)
sig_cr2 = tester.dedup_signature(_vmess('chrome'))
assert sig_cr == sig_cr2

# No-fp vmess treated consistently (empty fp= in key)
sig_nofp = tester.dedup_signature(_vmess())
assert sig_nofp != sig_cr  # nofp differs from chrome
assert sig_nofp == tester.dedup_signature(_vmess())  # two nofp same server -> same sig

# pass-2 (base_signature) groups chrome+firefox+nofp all together for vmess
assert tester.base_signature(_vmess('chrome'))  == tester.base_signature(_vmess('firefox'))
assert tester.base_signature(_vmess('chrome'))  == tester.base_signature(_vmess())

# End-to-end: firefox-first vmess -> chrome should still win after both passes
items_vmess = [
    {'raw': _vmess('firefox'), 'name': 'ff'},
    {'raw': _vmess('chrome'),  'name': 'cr'},
]
# Simulate pass-1
seen1, after_p1 = {}, []
for it in items_vmess:
    sig = tester.dedup_signature(it['raw'])
    if sig not in seen1:
        seen1[sig] = True
        after_p1.append(it)
assert len(after_p1) == 2, 'pass-1 should keep both vmess (different fp sigs)'
# pass-2
after_p2 = tester.deduplicate_by_fp_priority(after_p1)
assert len(after_p2) == 1
winner_fp = _json.loads(tester.b64_decode(after_p2[0]['raw'][8:]))['fp']
assert winner_fp == 'chrome', f'chrome should win, got {winner_fp}'
print('vmess fp-aware dedup_signature OK')

# --- Gemini validation & Google GeoIP extraction ---
import re

for bad_c in ("RU", "IR", "CN", "KP", "CU", "SY", "BY"):
    assert bad_c in tester.UNSUPPORTED_GEMINI_COUNTRIES, f"{bad_c} missing from UNSUPPORTED_GEMINI_COUNTRIES"

# Test vXmutd regex extraction
sample_html_us = 'window.WIZ_global_data={"cfb2h":"boq","vXmutd":"%.@.\\"US\\",\\"ZZ\\",\\"Kg8nRoABeiVDD0wKMg9W6w\\\\u003d\\\\"}'
m_us = re.search(r'["\']vXmutd["\']\s*:\s*["\']%\.@\.\\?["\']([A-Z]{2})\\?["\']', sample_html_us)
assert m_us and m_us.group(1).upper() == "US", m_us

sample_html_ru = '{"vXmutd":"%.@.\\"RU\\",\\"ZZ\\""}'
m_ru = re.search(r'["\']vXmutd["\']\s*:\s*["\']%\.@\.\\?["\']([A-Z]{2})\\?["\']', sample_html_ru)
assert m_ru and m_ru.group(1).upper() == "RU", m_ru
assert m_ru.group(1).upper() in tester.UNSUPPORTED_GEMINI_COUNTRIES

# Test redirect domains and support blocking
is_valid_redirect = lambda url: ("support.google.com" not in url and any(dom in url for dom in ("gemini.google.com", "accounts.google.com", "consent.google.com", "google.com")))
assert is_valid_redirect("https://accounts.google.com/InteractiveLogin") is True
assert is_valid_redirect("https://consent.google.com/?continue=https://gemini.google.com") is True
assert is_valid_redirect("https://www.google.com/sorry/index?continue=https://gemini.google.com/app") is True
assert is_valid_redirect("https://support.google.com/gemini/answer/13594961") is False
assert is_valid_redirect("https://unrelated-domain.com/path") is False

print('Gemini validation & Google GeoIP extraction OK')

# --- GreyNoise threat filter ---
item_susp = {'raw': 'vless://u@15.204.97.197:443#susp1', 'ip': '15.204.97.197', 'name': 'susp1'}
item_clean = {'raw': 'vless://u@51.77.217.70:2053#fr', 'ip': '51.77.217.70', 'name': 'fr'}
item_noise = {'raw': 'vless://u@107.173.237.146:443#us_noise', 'ip': '107.173.237.146', 'name': 'us_noise'}

ips = tester.extract_candidate_ips(item_susp)
assert '15.204.97.197' in ips, ips

# Mock query_greynoise_classification to test filter_candidates_by_greynoise logic without network reliance
orig_query = tester.query_greynoise_classification
try:
    mock_db = {
        '15.204.97.197': 'suspicious',
        '6.6.6.6': 'malicious',
        '51.77.217.70': 'clean',
        '107.173.237.146': 'unknown',
    }
    tester.query_greynoise_classification = lambda ip, timeout=4: mock_db.get(ip, 'clean')

    test_cands = [item_susp, item_clean, item_noise, {'raw': 'trojan://p@6.6.6.6:443#mal', 'ip': '6.6.6.6', 'name': 'mal'}]
    gn_stats = {}
    kept, excluded = tester.filter_candidates_by_greynoise(test_cands, {'suspicious', 'malicious'}, stats_out=gn_stats)
    
    assert [k['name'] for k in kept] == ['fr', 'us_noise'], f"Unexpected kept: {kept}"
    assert [x['name'] for x in excluded] == ['susp1', 'mal'], f"Unexpected excluded: {excluded}"
    assert excluded[0]['greynoise_class'] == 'suspicious'
    assert excluded[1]['greynoise_class'] == 'malicious'
    assert gn_stats['ips'] == 4 and gn_stats['clean'] == 1 and gn_stats['flagged'] == 2, gn_stats
    assert tester.sub_short_name('https://cdn.jsdelivr.net/gh/0xRadikal/Free-v2ray-Configs@main/light/configs_base64.txt') == '0xRadikal/configs_base64.txt'
finally:
    tester.query_greynoise_classification = orig_query

print('GreyNoise threat filter OK')

# --- Sing-box dual-core parsers (hy2, tuic, anytls, naive, ss2022) ---
hy2_l = 'hy2://pw123@1.2.3.4:443?sni=ex.com&insecure=1&obfs=salamander&obfs-password=opw&mport=50000-51000&upmbps=100#h'
h2_l  = 'hysteria2://pw123@1.2.3.4:443?sni=ex.com&insecure=1&obfs=salamander&obfs-password=opw&mport=50000-51000&upmbps=100#other'
out_hy2 = tester.singbox_outbound(hy2_l)
assert out_hy2['type'] == 'hysteria2' and out_hy2['server_ports'] == ['50000:51000']
assert out_hy2['obfs'] == {'type': 'salamander', 'password': 'opw'}
assert out_hy2['up_mbps'] == 100 and out_hy2['tls']['insecure'] is True
assert tester.dedup_signature(hy2_l) == tester.dedup_signature(h2_l)
assert tester.base_signature(hy2_l) == tester.base_signature(h2_l)
assert tester.link_has_fp(hy2_l) is True

tuic_l = 'tuic://uuid1:pw@5.6.7.8:8443?congestion_control=bbr&alpn=h3&sni=t.com&allowInsecure=1&udp_relay_mode=native#tu'
out_tuic = tester.singbox_outbound(tuic_l)
assert out_tuic['type'] == 'tuic' and out_tuic['uuid'] == 'uuid1' and out_tuic['password'] == 'pw'
assert out_tuic['tls']['alpn'] == ['h3'] and out_tuic['tls']['insecure'] is True
assert tester.link_has_fp(tuic_l) is True

any_l = 'anytls://secpw@9.8.7.6:443?sni=docs.microsoft.com&fp=chrome&insecure=1#any'
out_any = tester.singbox_outbound(any_l)
assert out_any['type'] == 'anytls' and out_any['password'] == 'secpw'
assert out_any['tls']['utls'] == {'enabled': True, 'fingerprint': 'chrome'}
assert tester.link_has_fp(any_l) is True

naive_l = 'naive+https://user:pass@1.1.1.1:443?sni=n.com#nv'
out_naive = tester.singbox_outbound(naive_l)
assert out_naive['type'] == 'naive' and out_naive['username'] == 'user' and out_naive['quic'] is False
naive_q = 'naive+quic://user:pass@1.1.1.1:443?sni=n.com#nvq'
assert tester.singbox_outbound(naive_q)['quic'] is True
assert tester.link_has_fp(naive_l) is True

assert tester.core_for_link('vless://u@1.2.3.4:443#v') == 'xray'
assert tester.core_for_link(hy2_l) == 'singbox'
assert tester.core_for_link(tuic_l) == 'singbox'
assert tester.core_for_link(any_l) == 'singbox'
assert tester.core_for_link(naive_l) == 'singbox'
assert tester.core_for_link(ss22_link) == 'singbox'
assert tester.proto_label(hy2_l) == 'hysteria2'
assert tester.proto_label(ss22_link) == 'ss-2022'

# Hysteria2 dedup by password@host:port (ignore sni/insecure/mport differences; keep diff hosts separate)
hy2_bad_sni = 'hy2://pw123@38.76.150.108:36712?insecure=1&sni=off#bad'
hy2_no_insec = 'hysteria2://pw123@38.76.150.108:36712?sni=example.com#noinsec'
hy2_best = 'hysteria2://pw123@38.76.150.108:36712?insecure=1&sni=example.com#best'
hy2_other_host = 'hy2://pw123@13.36.234.11:36712?insecure=1&sni=example.com#other'
assert tester.base_signature(hy2_bad_sni) == tester.base_signature(hy2_no_insec) == tester.base_signature(hy2_best)
assert tester.base_signature(hy2_best) != tester.base_signature(hy2_other_host)
deduped_hy2 = tester.deduplicate_by_fp_priority([
    {'raw': hy2_bad_sni, 'name': 'bad'},
    {'raw': hy2_no_insec, 'name': 'noinsec'},
    {'raw': hy2_best, 'name': 'best'},
    {'raw': hy2_other_host, 'name': 'other'},
])
assert [x['name'] for x in deduped_hy2] == ['best', 'other'], deduped_hy2

# Reality tcp vs raw dedup (same uuid+port+pbk -> same sig; tcp beats raw; grpc stays separate)
r_raw = 'vless://SoonTeam@v2ray.x0netbot.net:443?type=raw&security=reality&fp=chrome&pbk=PK1&sni=a.com#raw'
r_tcp = 'vless://SoonTeam@v2ray.x0netbot.net:443?type=tcp&security=reality&fp=chrome&pbk=PK1&sni=b.com#tcp'
r_grpc = 'vless://SoonTeam@v2ray.x0netbot.net:443?type=grpc&security=reality&fp=chrome&pbk=PK1&sni=a.com#grpc'
assert tester.base_signature(r_raw) == tester.base_signature(r_tcp)
assert tester.base_signature(r_raw) != tester.base_signature(r_grpc)
deduped_real = tester.deduplicate_by_fp_priority([
    {'raw': r_raw, 'name': 'raw'},
    {'raw': r_tcp, 'name': 'tcp'},
    {'raw': r_grpc, 'name': 'grpc'},
])
assert [x['name'] for x in deduped_real] == ['tcp', 'grpc'], deduped_real

# SG Hysteria2 link from @Raydikalx + country_allowed_subs gate
sg_hy2 = 'hysteria2://5c02ab88-7b9c-11ea-8fc9-f23c913c8d2b@f3e81f7d-tpp9c0-tvvhcz-tl32.sg7.hyhuawei.com:443?fm=%257B%250A%2520%2520%2522quicParams%2522%2520:%2520%257B%250A%2520%2520%2520%2520%2522congestion%2522%2520:%2520%2522brutal%2522%250A%2520%2520%257D%250A%257D&type=hysteria&security=tls&sni=f3e81f7d-tpp9c0-tvvhcz-tl32.sg7.hyhuawei.com&alpn=h3#SG'
out_sg = tester.singbox_outbound(sg_hy2)
assert out_sg and out_sg['type'] == 'hysteria2' and out_sg['server'] == 'f3e81f7d-tpp9c0-tvvhcz-tl32.sg7.hyhuawei.com'
assert out_sg['tls']['alpn'] == ['h3']

c_rules = {'SG': ['0xRadikal/Free-v2ray-Configs@main/light/configs_base64.txt']}
radikal_light = 'https://cdn.jsdelivr.net/gh/0xRadikal/Free-v2ray-Configs@main/light/configs_base64.txt'
other_sub = 'https://raw.githubusercontent.com/pourih/pfs-servers-list/refs/heads/main/verified.txt'
assert tester.country_sub_allowed('SG', {'sub': radikal_light, 'subs': {radikal_light}}, c_rules) is True
assert tester.country_sub_allowed('SG', {'sub': other_sub, 'subs': {other_sub}}, c_rules) is False
assert tester.country_sub_allowed('SG', {'sub': other_sub, 'subs': {other_sub, radikal_light}}, c_rules) is True
assert tester.country_sub_allowed('DE', {'sub': other_sub, 'subs': {other_sub}}, c_rules) is True

# Ensure deduplicate_by_fp_priority merges subs when collapsing duplicates
m_dedup = tester.deduplicate_by_fp_priority([
    {'raw': r_tcp, 'name': 'a', 'sub': other_sub, 'subs': {other_sub}},
    {'raw': r_raw, 'name': 'b', 'sub': radikal_light, 'subs': {radikal_light}},
])
assert len(m_dedup) == 1 and m_dedup[0]['subs'] == {other_sub, radikal_light}, m_dedup

sb_tuic_ai = tester.singbox_outbound('tuic://c11ff50c-f582-11ee-94df-f23c9164ca5d:pw@1.2.3.4:443?alpn=h3&congestion_control=bbr&sni=t.com&allow_insecure=1#tuic-ai')
assert sb_tuic_ai and sb_tuic_ai['tls']['insecure'] is True, sb_tuic_ai
sb_ssh = tester.singbox_outbound('ssh://demo_user:demo_pass@203.0.113.10:2222#ssh-node')
assert sb_ssh and sb_ssh['type'] == 'ssh' and sb_ssh['user'] == 'demo_user' and sb_ssh['password'] == 'demo_pass' and sb_ssh['server_port'] == 2222, sb_ssh
assert tester.proto_label('ssh://u:p@1.2.3.4:22#s') == 'ssh'
assert tester.link_has_fp('ssh://u:p@1.2.3.4:22#s') is True
sb_wg = tester.singbox_outbound('wireguard://PRIVKEY=@162.159.192.1:2408?address=172.16.0.2/32&publickey=PUBKEY=&reserved=1,2,3&mtu=1280#wg')
assert sb_wg and sb_wg['type'] == 'wireguard' and sb_wg['peers'][0]['public_key'] == 'PUBKEY=' and sb_wg['peers'][0]['reserved'] == [1, 2, 3], sb_wg
assert tester.singbox_outbound('wireguard://ONLYKEY=@162.159.192.1:2408') is None
links_no_wg = tester.content_to_links('wireguard://PRIVKEY=@162.159.192.1:2408?address=172.16.0.2/32&publickey=PUBKEY=#wg\nvless://u@2.3.4.5:443?security=tls#y', allow_wireguard=False)
assert links_no_wg == ['vless://u@2.3.4.5:443?security=tls#y'], links_no_wg
print('Sing-box dual-core parsers OK')

print('ALL UNIT TESTS PASSED')
