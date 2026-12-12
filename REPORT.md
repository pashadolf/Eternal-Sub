# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49024038448
- **Date (UTC):** 2026-12-12 20:50
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11160 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11880 configs — **alive:** 389 (267 in allowed countries, 122 in other countries skipped)
- **Gemini-OK:** 164 of 267 (103 Gemini-blocked)
- **Quality rejects:** 81 (dl=30, jitter=26, up=15, ka=10) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 121 unique IPs — 25 clean, 96 API/rate-limit errors)
- **In sub:** **118** configs = **118** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 68 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 34 |
| DE 🇩🇪 | 32 |
| NL 🇳🇱 | 21 |
| SG 🇸🇬 | 9 |
| FI 🇫🇮 | 5 |
| FR 🇫🇷 | 4 |
| SE 🇸🇪 | 4 |
| CA 🇨🇦 | 3 |
| GB 🇬🇧 | 3 |
| CH 🇨🇭 | 2 |
| TR 🇹🇷 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 51 |
| hysteria2 | 31 |
| anytls | 11 |
| ss-2022 | 11 |
| tuic | 7 |
| vless (raw/reality) | 3 |
| vless (grpc/reality) | 2 |
| vmess (tcp/none) | 1 |
| vless (xhttp/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 167 | 96 | 46 | 20 |
| 2 | miladtahanian/sub.txt | 653 | 592 | 6 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 150 | 75 | 7 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 23 | 9 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 122 | 71 | 4 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 1 | 0 |
| 7 | iampedii/base64.txt | 83 | 39 | 9 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1550 | 441 | 67 | 29 |
| 9 | 0xRadikal/configs.txt | 703 | 69 | 21 | 9 |
| 10 | 0xRadikal/configs_base64.txt | 6195 | 660 | 12 | 5 |
| 11 | ermaozi/v2ray.txt | 37 | 20 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2306 | 454 | 8 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 733 | 156 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 65 | 50 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 314 | 62 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1668 | 675 | 1 | 0 |
| 17 | sinavm/mix | 123 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 261 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 375 | 6 | 0 | 0 |
| 20 | Pawdroid/sub | 3 | 0 | 0 | 0 |
| 21 | Twiddllo/result.txt | 716 | 52 | 1 | 0 |
| 22 | shabane/merged.txt | 1711 | 110 | 0 | 0 |
| 23 | lanzm/list.b64 | 76 | 6 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 96 | 3 | 1 |
| 25 | lagzian/subscription-all.b64 | 75 | 13 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 27 | Mahdi0024/proxies.txt | 60 | 0 | 0 | 0 |
| 28 | acymz/V2.txt | 269 | 153 | 2 | 2 |
| 29 | pourih/pfs_servers.txt | 167 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 528 | 144 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 83 | 18 | 4 | 3 |
| 32 | wuqb2i4f/mix | 289 | 54 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 189 | 101 | 11 | 5 |
| 34 | peasoft/list_raw.txt | 203 | 42 | 4 | 2 |
| 35 | Barabama/merged.txt | 995 | 545 | 26 | 10 |
| 36 | MustafaBaqer/mix-base64.txt | 6810 | 1284 | 7 | 2 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7049 | 1499 | 2 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 492 | 80 | 0 | 0 |
| 39 | SoliSpirit/sub2.txt | 37 | 2 | 1 | 0 |
| 40 | iboxz/mix.txt | 302 | 50 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5107 | 1050 | 40 | 15 |
| 42 | awesome-vpn/all | 10 | 3 | 0 | 0 |
| 43 | free18/v.txt | 296 | 147 | 2 | 1 |
| 44 | hamedcode/top100.txt | 79 | 0 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 2 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 35 | 0 | 0 |
| 47 | itsyebekhe/mix | 272 | 68 | 0 | 0 |
| 48 | ripaojiedian/sub | 18 | 10 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3770 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 74 | 29 | 10 | 6 |
| 52 | snakem982/v2ray-2.txt | 41 | 10 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 48 | 29 | 2 | 1 |
| 54 | Surfboardv2ray/mixed | 6886 | 189 | 12 | 5 |
| 55 | bobrinaw/working_configs.txt | 203 | 104 | 29 | 12 |
| 56 | lm705/all_alive.txt | 20 | 14 | 3 | 1 |
| 57 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 58 | nikita29a/1.txt | 4973 | 1756 | 15 | 5 |
| 59 | sakha1370/all_valid_proxies.txt | 4848 | 24 | 2 | 1 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 119 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 94 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 91 | 25 | 0 | 0 |
| 63 | mheidari98/all | 14382 | 2582 | 26 | 16 |
| 64 | Firmfox/subscription-1.txt | 84 | 1 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 241 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 148 | 82 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 6 | 1 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 6 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 53 | 0 | 0 | 0 |
| | **TOTAL** | **78311** | **14199** | **389** | **164** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
