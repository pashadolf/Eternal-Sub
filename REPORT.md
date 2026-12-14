# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49410955805
- **Date (UTC):** 2026-12-14 22:45
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11000 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12372 configs — **alive:** 429 (289 in allowed countries, 140 in other countries skipped)
- **Gemini-OK:** 181 of 289 (108 Gemini-blocked)
- **Quality rejects:** 59 (dl=26, jitter=18, up=9, ka=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 140 unique IPs — 25 clean, 115 API/rate-limit errors)
- **In sub:** **151** configs = **151** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 79 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 47 |
| DE 🇩🇪 | 32 |
| NL 🇳🇱 | 26 |
| SG 🇸🇬 | 11 |
| FR 🇫🇷 | 9 |
| FI 🇫🇮 | 9 |
| SE 🇸🇪 | 6 |
| TR 🇹🇷 | 3 |
| CH 🇨🇭 | 3 |
| CA 🇨🇦 | 2 |
| GB 🇬🇧 | 2 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 77 |
| hysteria2 | 33 |
| tuic | 12 |
| anytls | 8 |
| vless (grpc/reality) | 8 |
| vless (raw/reality) | 8 |
| vless (xhttp/reality) | 4 |
| vmess (ws/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 524 | 348 | 109 | 53 |
| 2 | miladtahanian/sub.txt | 1102 | 1052 | 2 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 125 | 56 | 11 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 55 | 30 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 135 | 67 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 70 | 26 | 1 | 0 |
| 8 | Au1rxx/v2ray-base64.txt | 1527 | 445 | 42 | 19 |
| 9 | 0xRadikal/configs.txt | 700 | 96 | 24 | 10 |
| 10 | 0xRadikal/configs_base64.txt | 6256 | 661 | 10 | 6 |
| 11 | ermaozi/v2ray.txt | 244 | 155 | 2 | 1 |
| 12 | ninjastrikers/all.txt | 2302 | 405 | 4 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 604 | 130 | 4 | 1 |
| 14 | liketolivefree/sub.txt | 270 | 136 | 8 | 6 |
| 15 | MhdiTaheri/mix.txt | 295 | 63 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1611 | 641 | 7 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 270 | 5 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 284 | 3 | 0 | 0 |
| 19 | Pawdroid/sub | 10 | 1 | 0 | 0 |
| 20 | Twiddllo/result.txt | 234 | 8 | 0 | 0 |
| 21 | shabane/merged.txt | 1416 | 34 | 1 | 0 |
| 22 | lanzm/list.b64 | 138 | 5 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 242 | 90 | 1 | 1 |
| 24 | lagzian/subscription-all.b64 | 96 | 8 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 26 | Mahdi0024/proxies.txt | 109 | 2 | 0 | 0 |
| 27 | acymz/V2.txt | 311 | 26 | 0 | 0 |
| 28 | pourih/pfs_servers.txt | 524 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 574 | 147 | 0 | 0 |
| 30 | cbusifabcap/Z.txt | 834 | 144 | 11 | 5 |
| 31 | wuqb2i4f/mix | 309 | 49 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 251 | 133 | 18 | 9 |
| 33 | peasoft/list_raw.txt | 212 | 37 | 1 | 1 |
| 34 | Barabama/merged.txt | 2045 | 873 | 24 | 5 |
| 35 | MustafaBaqer/mix-base64.txt | 6661 | 1219 | 9 | 3 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6685 | 1391 | 5 | 3 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 774 | 166 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 48 | 1 | 0 | 0 |
| 39 | iboxz/mix.txt | 293 | 47 | 1 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 4714 | 1050 | 25 | 5 |
| 41 | awesome-vpn/all | 9 | 2 | 0 | 0 |
| 42 | free18/v.txt | 210 | 5 | 0 | 0 |
| 43 | hamedcode/top100.txt | 81 | 2 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 21 | 6 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 47 | 1 | 1 |
| 46 | itsyebekhe/mix | 267 | 64 | 0 | 0 |
| 47 | ripaojiedian/sub | 20 | 10 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 14 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3750 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 70 | 30 | 5 | 1 |
| 51 | snakem982/v2ray-2.txt | 50 | 20 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 75 | 43 | 14 | 11 |
| 53 | Surfboardv2ray/mixed | 6375 | 172 | 8 | 4 |
| 54 | bobrinaw/working_configs.txt | 272 | 133 | 45 | 18 |
| 55 | lm705/all_alive.txt | 26 | 17 | 1 | 1 |
| 56 | Kolandone/vless.txt | 36 | 8 | 0 | 0 |
| 57 | nikita29a/1.txt | 4814 | 1489 | 15 | 3 |
| 58 | sakha1370/all_valid_proxies.txt | 4814 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 127 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 98 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 94 | 12 | 0 | 0 |
| 62 | mheidari98/all | 14221 | 2511 | 17 | 10 |
| 63 | Firmfox/subscription-1.txt | 76 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 254 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 177 | 57 | 1 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 1 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 6 | 0 | 0 | 0 |
| 68 | NiREvil/SSTime | 41 | 0 | 0 | 0 |
| | **TOTAL** | **79416** | **14701** | **429** | **181** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
