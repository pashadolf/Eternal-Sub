# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47660759596
- **Date (UTC):** 2026-12-06 14:30
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.8

## Funnel

- **No-fingerprint excluded:** 11547 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11825 configs — **alive:** 444 (312 in allowed countries, 132 in other countries skipped)
- **Gemini-OK:** 203 of 312 (109 Gemini-blocked)
- **Quality rejects:** 122 (jitter=53, dl=36, ka=17, up=16) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **133** configs = **133** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 57 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 38 |
| US 🇺🇸 | 26 |
| NL 🇳🇱 | 19 |
| SG 🇸🇬 | 10 |
| FI 🇫🇮 | 8 |
| SE 🇸🇪 | 8 |
| GB 🇬🇧 | 7 |
| FR 🇫🇷 | 6 |
| AU 🇦🇺 | 4 |
| CH 🇨🇭 | 3 |
| CA 🇨🇦 | 2 |
| NO 🇳🇴 | 1 |
| TR 🇹🇷 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 70 |
| hysteria2 | 33 |
| ss-2022 | 18 |
| vless (grpc/reality) | 7 |
| anytls | 2 |
| vless (xhttp/reality) | 2 |
| vmess (tcp/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 92 | 39 | 23 |
| 2 | miladtahanian/sub.txt | 178 | 133 | 3 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 144 | 93 | 12 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 37 | 13 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 129 | 66 | 2 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 1 | 1 |
| 7 | iampedii/base64.txt | 95 | 50 | 9 | 8 |
| 8 | Au1rxx/v2ray-base64.txt | 1655 | 438 | 62 | 24 |
| 9 | 0xRadikal/configs.txt | 822 | 145 | 46 | 29 |
| 10 | configs_base64.txt | 6258 | 779 | 22 | 10 |
| 11 | ermaozi/v2ray.txt | 335 | 226 | 2 | 0 |
| 12 | ninjastrikers/all.txt | 2216 | 366 | 8 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 507 | 115 | 3 | 1 |
| 14 | liketolivefree/sub.txt | 222 | 120 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 320 | 62 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1393 | 554 | 6 | 1 |
| 17 | sinavm/mix | 138 | 3 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 298 | 4 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 608 | 9 | 2 | 1 |
| 20 | Pawdroid/sub | 9 | 4 | 0 | 0 |
| 21 | Twiddllo/result.txt | 815 | 29 | 2 | 0 |
| 22 | shabane/merged.txt | 1501 | 64 | 2 | 1 |
| 23 | lanzm/list.b64 | 165 | 7 | 1 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 78 | 3 | 2 |
| 25 | lagzian/subscription-all.b64 | 102 | 13 | 1 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 27 | Mahdi0024/proxies.txt | 9 | 1 | 0 | 0 |
| 28 | acymz/V2.txt | 303 | 10 | 0 | 0 |
| 29 | pourih/pfs_servers.txt | 173 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 577 | 154 | 3 | 3 |
| 31 | cbusifabcap/Z.txt | 84 | 2 | 0 | 0 |
| 32 | wuqb2i4f/mix | 288 | 47 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 363 | 184 | 18 | 5 |
| 34 | peasoft/list_raw.txt | 263 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 604 | 295 | 18 | 4 |
| 36 | MustafaBaqer/mix-base64.txt | 7199 | 1230 | 4 | 2 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7087 | 1465 | 1 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 829 | 146 | 5 | 2 |
| 39 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 40 | iboxz/mix.txt | 317 | 57 | 1 | 1 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 6852 | 1574 | 76 | 32 |
| 42 | awesome-vpn/all | 19 | 3 | 0 | 0 |
| 43 | free18/v.txt | 237 | 8 | 0 | 0 |
| 44 | hamedcode/top100.txt | 81 | 4 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 21 | 2 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 10 | 0 | 0 |
| 47 | itsyebekhe/mix | 273 | 60 | 0 | 0 |
| 48 | ripaojiedian/sub | 22 | 16 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3798 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 72 | 14 | 8 | 2 |
| 52 | snakem982/v2ray-2.txt | 57 | 31 | 2 | 2 |
| 53 | luxxuria/ping_tested.txt | 35 | 22 | 0 | 0 |
| 54 | Surfboardv2ray/mixed | 6806 | 125 | 12 | 9 |
| 55 | bobrinaw/working_configs.txt | 231 | 83 | 4 | 0 |
| 56 | lm705/all_alive.txt | 57 | 32 | 1 | 0 |
| 57 | Kolandone/vless.txt | 21 | 3 | 0 | 0 |
| 58 | nikita29a/1.txt | 4930 | 1760 | 13 | 3 |
| 59 | sakha1370/all_valid_proxies.txt | 4722 | 42 | 13 | 4 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 116 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 92 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 112 | 42 | 7 | 2 |
| 63 | mheidari98/all | 14829 | 3033 | 27 | 19 |
| 64 | Firmfox/subscription-1.txt | 71 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 257 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 208 | 33 | 1 | 1 |
| 67 | shaoyouvip/base64.txt | 4 | 2 | 1 | 1 |
| 68 | zhuhaiuk/nodes.txt | 12 | 1 | 0 | 0 |
| 69 | NiREvil/SSTime | 81 | 0 | 0 | 0 |
| | **TOTAL** | **81114** | **14262** | **444** | **203** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
