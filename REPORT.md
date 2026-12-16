# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49690470846
- **Date (UTC):** 2026-12-16 01:17
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11863 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12221 configs — **alive:** 516 (356 in allowed countries, 160 in other countries skipped)
- **Gemini-OK:** 228 of 356 (128 Gemini-blocked)
- **Quality rejects:** 54 (jitter=31, dl=14, ka=5, up=4) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 3 configs excluded (checked 206 unique IPs — 22 clean, 181 API/rate-limit errors)
- **In sub:** **198** configs = **198** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 101 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 54 |
| NL 🇳🇱 | 51 |
| DE 🇩🇪 | 39 |
| FR 🇫🇷 | 13 |
| FI 🇫🇮 | 12 |
| SG 🇸🇬 | 10 |
| SE 🇸🇪 | 8 |
| TR 🇹🇷 | 5 |
| CA 🇨🇦 | 2 |
| GB 🇬🇧 | 2 |
| CH 🇨🇭 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 140 |
| hysteria2 | 28 |
| tuic | 11 |
| anytls | 6 |
| vless (xhttp/reality) | 5 |
| vless (grpc/reality) | 5 |
| vmess (ws/none) | 2 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 343 | 219 | 77 | 35 |
| 2 | miladtahanian/sub.txt | 171 | 98 | 14 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 127 | 48 | 11 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 45 | 13 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 136 | 69 | 6 | 3 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 1 | 0 |
| 7 | iampedii/base64.txt | 95 | 37 | 9 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 1626 | 418 | 60 | 34 |
| 9 | 0xRadikal/configs.txt | 1078 | 148 | 48 | 15 |
| 10 | 0xRadikal/configs_base64.txt | 6424 | 595 | 11 | 5 |
| 11 | ermaozi/v2ray.txt | 301 | 128 | 5 | 3 |
| 12 | ninjastrikers/all.txt | 2320 | 458 | 7 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 584 | 138 | 3 | 1 |
| 14 | liketolivefree/sub.txt | 270 | 123 | 8 | 5 |
| 15 | MhdiTaheri/mix.txt | 312 | 62 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1599 | 644 | 1 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 241 | 5 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 315 | 9 | 0 | 0 |
| 19 | Pawdroid/sub | 17 | 6 | 0 | 0 |
| 20 | Twiddllo/result.txt | 233 | 14 | 3 | 2 |
| 21 | shabane/merged.txt | 1416 | 55 | 3 | 2 |
| 22 | lanzm/list.b64 | 92 | 6 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 242 | 91 | 1 | 1 |
| 24 | lagzian/subscription-all.b64 | 120 | 28 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 2 | 2 | 0 | 0 |
| 26 | Mahdi0024/proxies.txt | 20 | 0 | 0 | 0 |
| 27 | acymz/V2.txt | 292 | 5 | 1 | 0 |
| 28 | pourih/pfs_servers.txt | 343 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 506 | 145 | 0 | 0 |
| 30 | cbusifabcap/Z.txt | 284 | 47 | 7 | 5 |
| 31 | wuqb2i4f/mix | 350 | 66 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 400 | 172 | 42 | 22 |
| 33 | peasoft/list_raw.txt | 257 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2130 | 1027 | 40 | 12 |
| 35 | MustafaBaqer/mix-base64.txt | 6912 | 1119 | 5 | 2 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6639 | 1400 | 6 | 4 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 668 | 125 | 1 | 1 |
| 38 | SoliSpirit/sub2.txt | 34 | 3 | 1 | 0 |
| 39 | iboxz/mix.txt | 289 | 52 | 2 | 2 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 7233 | 2180 | 45 | 14 |
| 41 | awesome-vpn/all | 9 | 2 | 0 | 0 |
| 42 | free18/v.txt | 172 | 20 | 0 | 0 |
| 43 | hamedcode/top100.txt | 86 | 3 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 20 | 4 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 44 | 0 | 0 |
| 46 | itsyebekhe/mix | 265 | 68 | 0 | 0 |
| 47 | ripaojiedian/sub | 18 | 11 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3790 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 70 | 30 | 4 | 0 |
| 51 | snakem982/v2ray-2.txt | 44 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 49 | 31 | 1 | 1 |
| 53 | Surfboardv2ray/mixed | 6342 | 7 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 398 | 100 | 36 | 19 |
| 55 | lm705/all_alive.txt | 29 | 14 | 1 | 0 |
| 56 | Kolandone/vless.txt | 44 | 6 | 0 | 0 |
| 57 | nikita29a/1.txt | 4814 | 1225 | 14 | 5 |
| 58 | sakha1370/all_valid_proxies.txt | 4803 | 49 | 2 | 2 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 125 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 95 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 70 | 12 | 1 | 0 |
| 62 | mheidari98/all | 14608 | 2840 | 36 | 23 |
| 63 | Firmfox/subscription-1.txt | 77 | 1 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 249 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 158 | 35 | 2 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 5 | 2 | 0 | 0 |
| 68 | NiREvil/SSTime | 34 | 0 | 0 | 0 |
| | **TOTAL** | **81419** | **14573** | **516** | **228** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
