# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/50805810601
- **Date (UTC):** 2026-12-21 13:03
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.10

## Funnel

- **No-fingerprint excluded:** 14348 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 10753 configs — **alive:** 357 (238 in allowed countries, 119 in other countries skipped)
- **Gemini-OK:** 104 of 238 (134 Gemini-blocked)
- **Quality rejects:** 78 (jitter=43, dl=24, ka=10, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 88 unique IPs — 24 clean, 63 API/rate-limit errors)
- **In sub:** **79** configs = **79** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 81 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 26 |
| DE 🇩🇪 | 16 |
| US 🇺🇸 | 14 |
| SG 🇸🇬 | 6 |
| FR 🇫🇷 | 4 |
| FI 🇫🇮 | 3 |
| SE 🇸🇪 | 3 |
| GB 🇬🇧 | 2 |
| CA 🇨🇦 | 1 |
| AU 🇦🇺 | 1 |
| CH 🇨🇭 | 1 |
| NO 🇳🇴 | 1 |
| TR 🇹🇷 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 47 |
| hysteria2 | 25 |
| vless (grpc/reality) | 5 |
| vmess (tcp/none) | 1 |
| naive | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 1119 | 279 | 37 | 20 |
| 2 | miladtahanian/sub.txt | 152 | 49 | 9 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 139 | 33 | 7 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 62 | 2 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 128 | 77 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 1 | 0 |
| 7 | iampedii/base64.txt | 756 | 38 | 11 | 4 |
| 8 | Au1rxx/v2ray-base64.txt | 1707 | 114 | 18 | 5 |
| 9 | 0xRadikal/configs.txt | 2109 | 103 | 44 | 14 |
| 10 | 0xRadikal/configs_base64.txt | 8501 | 645 | 14 | 2 |
| 11 | ermaozi/v2ray.txt | 312 | 130 | 4 | 2 |
| 12 | ninjastrikers/all.txt | 2210 | 168 | 3 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 361 | 53 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 181 | 81 | 11 | 3 |
| 15 | MhdiTaheri/mix.txt | 313 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1540 | 627 | 4 | 1 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 1300 | 9 | 1 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 1004 | 8 | 0 | 0 |
| 19 | Pawdroid/sub | 2 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 1007 | 10 | 2 | 0 |
| 21 | shabane/merged.txt | 2171 | 72 | 0 | 0 |
| 22 | lanzm/list.b64 | 446 | 21 | 1 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 313 | 5 | 1 |
| 24 | lagzian/subscription-all.b64 | 44 | 3 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 1059 | 220 | 0 | 0 |
| 27 | acymz/V2.txt | 424 | 3 | 0 | 0 |
| 28 | pourih/pfs_servers.txt | 1119 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1573 | 151 | 0 | 0 |
| 30 | cbusifabcap/Z.txt | 1806 | 130 | 1 | 1 |
| 31 | wuqb2i4f/mix | 360 | 54 | 1 | 0 |
| 32 | whoahaow/bypass-all.txt | 450 | 86 | 14 | 6 |
| 33 | peasoft/list_raw.txt | 261 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 4009 | 1155 | 44 | 9 |
| 35 | MustafaBaqer/mix-base64.txt | 6579 | 1156 | 6 | 0 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6839 | 1321 | 3 | 1 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 798 | 78 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 41 | 0 | 0 | 0 |
| 39 | iboxz/mix.txt | 297 | 46 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 9211 | 744 | 34 | 5 |
| 41 | awesome-vpn/all | 28 | 1 | 0 | 0 |
| 42 | free18/v.txt | 4 | 0 | 0 | 0 |
| 43 | hamedcode/top100.txt | 62 | 0 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 14 | 2 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 163 | 3 | 0 | 0 |
| 46 | itsyebekhe/mix | 265 | 71 | 0 | 0 |
| 47 | ripaojiedian/sub | 26 | 10 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3945 | 34 | 2 | 1 |
| 50 | ssrsub/v2ray | 403 | 13 | 7 | 1 |
| 51 | snakem982/v2ray-2.txt | 51 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 34 | 25 | 2 | 1 |
| 53 | Surfboardv2ray/mixed | 6517 | 8 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 165 | 73 | 28 | 10 |
| 55 | lm705/all_alive.txt | 89 | 7 | 0 | 0 |
| 56 | Kolandone/vless.txt | 21 | 3 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 1867 | 7 | 0 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 135 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 98 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 80 | 30 | 0 | 0 |
| 62 | mheidari98/all | 15583 | 2522 | 30 | 10 |
| 63 | Firmfox/subscription-1.txt | 87 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 212 | 5 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 46 | 37 | 1 | 0 |
| 66 | shaoyouvip/base64.txt | 2 | 0 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 4 | 0 | 0 | 0 |
| 68 | NiREvil/SSTime | 12 | 0 | 0 | 0 |
| | **TOTAL** | **100284** | **13088** | **357** | **104** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
