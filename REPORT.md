# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/50044422181
- **Date (UTC):** 2026-12-17 11:46
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11810 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11110 configs — **alive:** 433 (307 in allowed countries, 126 in other countries skipped)
- **Gemini-OK:** 173 of 307 (134 Gemini-blocked)
- **Quality rejects:** 78 (jitter=36, dl=19, ka=12, up=11) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 144 unique IPs — 24 clean, 119 API/rate-limit errors)
- **In sub:** **129** configs = **129** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 99 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 33 |
| DE 🇩🇪 | 32 |
| US 🇺🇸 | 25 |
| FR 🇫🇷 | 8 |
| FI 🇫🇮 | 8 |
| SG 🇸🇬 | 7 |
| SE 🇸🇪 | 5 |
| CH 🇨🇭 | 4 |
| GB 🇬🇧 | 3 |
| TR 🇹🇷 | 2 |
| AU 🇦🇺 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 80 |
| hysteria2 | 28 |
| vless (grpc/reality) | 11 |
| anytls | 4 |
| vless (xhttp/reality) | 3 |
| vless (raw/reality) | 2 |
| vmess (ws/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 361 | 202 | 39 | 17 |
| 2 | miladtahanian/sub.txt | 192 | 108 | 17 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 116 | 42 | 6 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 45 | 5 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 132 | 73 | 6 | 3 |
| 6 | luckylukam/configs_tested.txt | 127 | 80 | 1 | 0 |
| 7 | iampedii/base64.txt | 215 | 51 | 7 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 1663 | 217 | 29 | 17 |
| 9 | 0xRadikal/configs.txt | 1189 | 135 | 57 | 24 |
| 10 | 0xRadikal/configs_base64.txt | 6741 | 665 | 25 | 7 |
| 11 | ermaozi/v2ray.txt | 286 | 107 | 4 | 2 |
| 12 | ninjastrikers/all.txt | 2283 | 325 | 7 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 648 | 135 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 270 | 154 | 3 | 0 |
| 15 | MhdiTaheri/mix.txt | 308 | 63 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1371 | 501 | 2 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 537 | 6 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 412 | 4 | 0 | 0 |
| 19 | Pawdroid/sub | 12 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 434 | 3 | 0 | 0 |
| 21 | shabane/merged.txt | 1366 | 46 | 3 | 2 |
| 22 | lanzm/list.b64 | 128 | 6 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 242 | 91 | 1 | 1 |
| 24 | lagzian/subscription-all.b64 | 79 | 21 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 261 | 3 | 0 | 0 |
| 27 | acymz/V2.txt | 284 | 19 | 0 | 0 |
| 28 | pourih/pfs_servers.txt | 361 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 810 | 142 | 1 | 0 |
| 30 | cbusifabcap/Z.txt | 286 | 93 | 3 | 1 |
| 31 | wuqb2i4f/mix | 338 | 62 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 459 | 174 | 45 | 26 |
| 33 | peasoft/list_raw.txt | 214 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2146 | 1107 | 57 | 18 |
| 35 | MustafaBaqer/mix-base64.txt | 6799 | 1240 | 6 | 1 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6795 | 1363 | 5 | 0 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 690 | 50 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 24 | 1 | 0 | 0 |
| 39 | iboxz/mix.txt | 297 | 42 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 5165 | 843 | 27 | 9 |
| 41 | awesome-vpn/all | 18 | 1 | 0 | 0 |
| 42 | free18/v.txt | 106 | 9 | 0 | 0 |
| 43 | hamedcode/top100.txt | 72 | 1 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 17 | 3 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 51 | 1 | 1 |
| 46 | itsyebekhe/mix | 266 | 67 | 1 | 0 |
| 47 | ripaojiedian/sub | 19 | 12 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 14 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 4023 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 70 | 34 | 5 | 1 |
| 51 | snakem982/v2ray-2.txt | 47 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 94 | 49 | 3 | 2 |
| 53 | Surfboardv2ray/mixed | 6544 | 6 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 492 | 128 | 26 | 15 |
| 55 | lm705/all_alive.txt | 82 | 14 | 3 | 3 |
| 56 | Kolandone/vless.txt | 99 | 10 | 0 | 0 |
| 57 | nikita29a/1.txt | 5322 | 1801 | 20 | 7 |
| 58 | sakha1370/all_valid_proxies.txt | 5322 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 126 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 98 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 68 | 14 | 0 | 0 |
| 62 | mheidari98/all | 14568 | 2724 | 20 | 5 |
| 63 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 226 | 1 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 155 | 41 | 0 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 9 | 1 | 0 | 0 |
| 68 | NiREvil/SSTime | 24 | 0 | 0 | 0 |
| | **TOTAL** | **82488** | **13390** | **433** | **173** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
