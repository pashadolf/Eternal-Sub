# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/48977640604
- **Date (UTC):** 2026-12-12 13:10
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 10924 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11587 configs — **alive:** 385 (263 in allowed countries, 122 in other countries skipped)
- **Gemini-OK:** 142 of 263 (121 Gemini-blocked)
- **Quality rejects:** 62 (jitter=25, dl=20, ka=9, up=8) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 115 unique IPs — 24 clean, 90 API/rate-limit errors)
- **In sub:** **118** configs = **118** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 83 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 33 |
| US 🇺🇸 | 32 |
| NL 🇳🇱 | 20 |
| SG 🇸🇬 | 11 |
| FR 🇫🇷 | 4 |
| GB 🇬🇧 | 4 |
| FI 🇫🇮 | 4 |
| CH 🇨🇭 | 3 |
| TR 🇹🇷 | 3 |
| SE 🇸🇪 | 2 |
| CA 🇨🇦 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 52 |
| hysteria2 | 29 |
| anytls | 17 |
| ss-2022 | 12 |
| vless (grpc/reality) | 6 |
| vmess (tcp/none) | 1 |
| vless (xhttp/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 108 | 60 | 25 |
| 2 | miladtahanian/sub.txt | 653 | 591 | 6 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 151 | 67 | 7 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 32 | 9 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 122 | 66 | 6 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 1 | 0 |
| 7 | iampedii/base64.txt | 81 | 40 | 4 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 1598 | 460 | 66 | 23 |
| 9 | 0xRadikal/configs.txt | 691 | 80 | 23 | 9 |
| 10 | 0xRadikal/configs_base64.txt | 6190 | 700 | 18 | 2 |
| 11 | ermaozi/v2ray.txt | 37 | 19 | 2 | 1 |
| 12 | ninjastrikers/all.txt | 2306 | 447 | 7 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 733 | 155 | 1 | 0 |
| 14 | liketolivefree/sub.txt | 65 | 50 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 314 | 62 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1668 | 677 | 2 | 0 |
| 17 | sinavm/mix | 153 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 265 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 375 | 4 | 0 | 0 |
| 20 | Pawdroid/sub | 5 | 1 | 0 | 0 |
| 21 | Twiddllo/result.txt | 716 | 40 | 3 | 0 |
| 22 | shabane/merged.txt | 1711 | 106 | 1 | 0 |
| 23 | lanzm/list.b64 | 77 | 6 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 96 | 3 | 1 |
| 25 | lagzian/subscription-all.b64 | 75 | 13 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 3 | 0 | 0 |
| 27 | Mahdi0024/proxies.txt | 60 | 0 | 0 | 0 |
| 28 | acymz/V2.txt | 269 | 152 | 3 | 1 |
| 29 | pourih/pfs_servers.txt | 173 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 528 | 144 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 119 | 28 | 6 | 4 |
| 32 | wuqb2i4f/mix | 297 | 54 | 1 | 0 |
| 33 | whoahaow/bypass-all.txt | 176 | 82 | 12 | 5 |
| 34 | peasoft/list_raw.txt | 227 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 922 | 498 | 25 | 6 |
| 36 | MustafaBaqer/mix-base64.txt | 6666 | 1160 | 10 | 5 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7049 | 1491 | 2 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 492 | 77 | 0 | 0 |
| 39 | SoliSpirit/sub2.txt | 17 | 0 | 0 | 0 |
| 40 | iboxz/mix.txt | 302 | 49 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5107 | 1024 | 43 | 16 |
| 42 | awesome-vpn/all | 8 | 2 | 0 | 0 |
| 43 | free18/v.txt | 296 | 131 | 2 | 1 |
| 44 | hamedcode/top100.txt | 81 | 2 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 3 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 34 | 0 | 0 |
| 47 | itsyebekhe/mix | 272 | 67 | 1 | 0 |
| 48 | ripaojiedian/sub | 18 | 11 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3770 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 74 | 27 | 10 | 6 |
| 52 | snakem982/v2ray-2.txt | 37 | 0 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 67 | 47 | 2 | 2 |
| 54 | Surfboardv2ray/mixed | 6741 | 11 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 208 | 93 | 16 | 8 |
| 56 | lm705/all_alive.txt | 20 | 9 | 0 | 0 |
| 57 | Kolandone/vless.txt | 116 | 10 | 0 | 0 |
| 58 | nikita29a/1.txt | 4973 | 1752 | 19 | 5 |
| 59 | sakha1370/all_valid_proxies.txt | 4973 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 121 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 94 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 73 | 13 | 0 | 0 |
| 63 | mheidari98/all | 13942 | 2592 | 21 | 9 |
| 64 | Firmfox/subscription-1.txt | 84 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 241 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 15 | 13 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 6 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 53 | 0 | 0 | 0 |
| | **TOTAL** | **77742** | **13691** | **385** | **142** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
