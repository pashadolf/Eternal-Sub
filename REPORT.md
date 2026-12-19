# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/50477922503
- **Date (UTC):** 2026-12-19 10:51
- **Duration:** 4 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.10

## Funnel

- **No-fingerprint excluded:** 13614 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 10610 configs — **alive:** 367 (265 in allowed countries, 102 in other countries skipped)
- **Gemini-OK:** 110 of 265 (155 Gemini-blocked)
- **Quality rejects:** 71 (jitter=38, dl=21, ka=8, up=4) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 88 unique IPs — 22 clean, 63 API/rate-limit errors)
- **In sub:** **85** configs = **85** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 109 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 23 |
| US 🇺🇸 | 20 |
| NL 🇳🇱 | 17 |
| SG 🇸🇬 | 8 |
| FR 🇫🇷 | 3 |
| GB 🇬🇧 | 3 |
| FI 🇫🇮 | 3 |
| SE 🇸🇪 | 3 |
| CH 🇨🇭 | 2 |
| AU 🇦🇺 | 2 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 41 |
| hysteria2 | 33 |
| vless (grpc/reality) | 6 |
| anytls | 3 |
| vmess (tcp/none) | 1 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 1591 | 471 | 111 | 43 |
| 2 | miladtahanian/sub.txt | 164 | 100 | 7 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 135 | 57 | 5 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 35 | 0 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 127 | 69 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 80 | 0 | 0 |
| 7 | iampedii/base64.txt | 581 | 48 | 5 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 1637 | 126 | 10 | 6 |
| 9 | 0xRadikal/configs.txt | 1549 | 86 | 23 | 10 |
| 10 | 0xRadikal/configs_base64.txt | 7586 | 685 | 12 | 3 |
| 11 | ermaozi/v2ray.txt | 238 | 103 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2223 | 172 | 7 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 213 | 51 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 361 | 94 | 1 | 1 |
| 15 | MhdiTaheri/mix.txt | 316 | 72 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1479 | 600 | 29 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 1036 | 10 | 1 | 1 |
| 18 | Danialsamadi/AllConfigsSub.txt | 553 | 21 | 4 | 0 |
| 19 | Pawdroid/sub | 16 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 814 | 5 | 0 | 0 |
| 21 | shabane/merged.txt | 2171 | 42 | 3 | 1 |
| 22 | lanzm/list.b64 | 298 | 4 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 277 | 7 | 2 |
| 24 | lagzian/subscription-all.b64 | 40 | 2 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 878 | 208 | 0 | 0 |
| 27 | acymz/V2.txt | 333 | 36 | 1 | 0 |
| 28 | pourih/pfs_servers.txt | 1591 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1312 | 152 | 0 | 0 |
| 30 | cbusifabcap/Z.txt | 2892 | 675 | 10 | 4 |
| 31 | wuqb2i4f/mix | 362 | 62 | 8 | 0 |
| 32 | whoahaow/bypass-all.txt | 533 | 108 | 8 | 2 |
| 33 | peasoft/list_raw.txt | 202 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2862 | 478 | 21 | 7 |
| 35 | MustafaBaqer/mix-base64.txt | 6649 | 1181 | 7 | 2 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6622 | 1315 | 3 | 0 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 939 | 56 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 33 | 0 | 0 | 0 |
| 39 | iboxz/mix.txt | 297 | 46 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 7766 | 779 | 20 | 5 |
| 41 | awesome-vpn/all | 9 | 2 | 0 | 0 |
| 42 | free18/v.txt | 279 | 0 | 0 | 0 |
| 43 | hamedcode/top100.txt | 64 | 0 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 16 | 2 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 60 | 0 | 0 |
| 46 | itsyebekhe/mix | 275 | 74 | 0 | 0 |
| 47 | ripaojiedian/sub | 20 | 9 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3882 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 70 | 36 | 5 | 1 |
| 51 | snakem982/v2ray-2.txt | 48 | 1 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 30 | 19 | 2 | 1 |
| 53 | Surfboardv2ray/mixed | 6346 | 77 | 2 | 1 |
| 54 | bobrinaw/working_configs.txt | 674 | 62 | 15 | 4 |
| 55 | lm705/all_alive.txt | 56 | 2 | 0 | 0 |
| 56 | Kolandone/vless.txt | 76 | 15 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 1702 | 11 | 3 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 148 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 95 | 1 | 0 |
| 61 | zieng2/vless_lite.txt | 72 | 27 | 0 | 0 |
| 62 | mheidari98/all | 14619 | 2376 | 26 | 8 |
| 63 | Firmfox/subscription-1.txt | 85 | 2 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 223 | 4 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 63 | 37 | 0 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 13 | 2 | 0 | 0 |
| 68 | NiREvil/SSTime | 36 | 0 | 0 | 0 |
| | **TOTAL** | **95603** | **13042** | **367** | **110** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
