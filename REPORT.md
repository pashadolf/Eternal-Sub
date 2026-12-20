# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/50615521294
- **Date (UTC):** 2026-12-20 10:55
- **Duration:** 4 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.10

## Funnel

- **No-fingerprint excluded:** 13885 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 10882 configs — **alive:** 338 (232 in allowed countries, 106 in other countries skipped)
- **Gemini-OK:** 111 of 232 (121 Gemini-blocked)
- **Quality rejects:** 60 (jitter=29, dl=18, up=8, ka=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 91 unique IPs — 22 clean, 66 API/rate-limit errors)
- **In sub:** **86** configs = **86** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 86 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 24 |
| DE 🇩🇪 | 19 |
| NL 🇳🇱 | 19 |
| SG 🇸🇬 | 6 |
| FI 🇫🇮 | 4 |
| SE 🇸🇪 | 4 |
| TR 🇹🇷 | 3 |
| CH 🇨🇭 | 2 |
| AU 🇦🇺 | 2 |
| CA 🇨🇦 | 1 |
| FR 🇫🇷 | 1 |
| GB 🇬🇧 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 48 |
| hysteria2 | 29 |
| vless (grpc/reality) | 5 |
| anytls | 2 |
| vmess (tcp/none) | 1 |
| vmess (ws/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 1221 | 456 | 51 | 26 |
| 2 | miladtahanian/sub.txt | 220 | 103 | 10 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 46 | 4 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 66 | 1 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 129 | 74 | 3 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 80 | 1 | 0 |
| 7 | iampedii/base64.txt | 592 | 46 | 8 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 1741 | 132 | 22 | 4 |
| 9 | 0xRadikal/configs.txt | 1923 | 82 | 38 | 12 |
| 10 | 0xRadikal/configs_base64.txt | 8094 | 630 | 12 | 6 |
| 11 | ermaozi/v2ray.txt | 305 | 126 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2270 | 213 | 7 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 283 | 41 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 361 | 115 | 5 | 1 |
| 15 | MhdiTaheri/mix.txt | 330 | 74 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1467 | 611 | 3 | 1 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 921 | 6 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 762 | 8 | 2 | 0 |
| 19 | Pawdroid/sub | 14 | 1 | 0 | 0 |
| 20 | Twiddllo/result.txt | 976 | 8 | 1 | 1 |
| 21 | shabane/merged.txt | 2171 | 61 | 2 | 1 |
| 22 | lanzm/list.b64 | 345 | 4 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 284 | 5 | 2 |
| 24 | lagzian/subscription-all.b64 | 49 | 4 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 480 | 2 | 0 | 0 |
| 27 | acymz/V2.txt | 441 | 45 | 1 | 0 |
| 28 | pourih/pfs_servers.txt | 1221 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1398 | 151 | 1 | 0 |
| 30 | cbusifabcap/Z.txt | 1850 | 183 | 3 | 3 |
| 31 | wuqb2i4f/mix | 377 | 67 | 1 | 0 |
| 32 | whoahaow/bypass-all.txt | 487 | 119 | 15 | 6 |
| 33 | peasoft/list_raw.txt | 273 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 3636 | 868 | 44 | 17 |
| 35 | MustafaBaqer/mix-base64.txt | 6195 | 1055 | 8 | 1 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6932 | 1338 | 1 | 0 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 1050 | 44 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 34 | 3 | 1 | 0 |
| 39 | iboxz/mix.txt | 297 | 46 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 8368 | 795 | 21 | 4 |
| 41 | awesome-vpn/all | 9 | 2 | 0 | 0 |
| 42 | free18/v.txt | 458 | 48 | 0 | 0 |
| 43 | hamedcode/top100.txt | 67 | 0 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 18 | 2 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 163 | 3 | 0 | 0 |
| 46 | itsyebekhe/mix | 272 | 63 | 0 | 0 |
| 47 | ripaojiedian/sub | 20 | 9 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3990 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 334 | 12 | 5 | 0 |
| 51 | snakem982/v2ray-2.txt | 47 | 3 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 34 | 31 | 1 | 1 |
| 53 | Surfboardv2ray/mixed | 6697 | 6 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 133 | 63 | 16 | 2 |
| 55 | lm705/all_alive.txt | 89 | 6 | 0 | 0 |
| 56 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 1752 | 16 | 3 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 131 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 97 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 75 | 25 | 0 | 0 |
| 62 | mheidari98/all | 15650 | 2797 | 27 | 8 |
| 63 | Firmfox/subscription-1.txt | 74 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 214 | 6 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 74 | 37 | 0 | 0 |
| 66 | shaoyouvip/base64.txt | 55 | 0 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 23 | 0 | 0 | 0 |
| 68 | NiREvil/SSTime | 18 | 0 | 0 | 0 |
| | **TOTAL** | **98012** | **13032** | **338** | **111** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
