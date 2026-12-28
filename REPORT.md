# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52313335980
- **Date (UTC):** 2026-12-28 14:23
- **Duration:** 6 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 5245 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3155 configs — **alive:** 130 (86 in allowed countries, 44 in other countries skipped)
- **Gemini-OK:** 39 of 86 (47 Gemini-blocked)
- **Quality rejects:** 41 (ka=31, jitter=7, dl=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 23 unique IPs, 20 cached — 20 clean, 0 API/rate-limit errors)
- **In sub:** **24** configs = **24** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 19 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 11 |
| NL 🇳🇱 | 5 |
| GB 🇬🇧 | 3 |
| CA 🇨🇦 | 1 |
| FR 🇫🇷 | 1 |
| DE 🇩🇪 | 1 |
| CH 🇨🇭 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 14 |
| anytls | 10 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 472 | 392 | 14 | 6 |
| 2 | miladtahanian/sub.txt | 110 | 86 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 178 | 99 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 4 | 2 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 110 | 58 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 387 | 48 | 4 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 140 | 13 | 2 |
| 9 | 0xRadikal/configs.txt | 1703 | 338 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2899 | 699 | 10 | 5 |
| 11 | ermaozi/v2ray.txt | 170 | 111 | 2 | 2 |
| 12 | ninjastrikers/all.txt | 1184 | 303 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 86 | 13 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 39 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1377 | 617 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 184 | 12 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 275 | 12 | 0 | 0 |
| 18 | shabane/merged.txt | 780 | 59 | 0 | 0 |
| 19 | lanzm/list.b64 | 124 | 36 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 322 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 57 | 6 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 199 | 91 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 472 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 453 | 155 | 0 | 0 |
| 26 | cbusifabcap/Z.txt | 852 | 201 | 19 | 10 |
| 27 | wuqb2i4f/mix | 70 | 47 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1441 | 237 | 2 | 0 |
| 29 | peasoft/list_raw.txt | 134 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2202 | 823 | 7 | 3 |
| 31 | MustafaBaqer/mix-base64.txt | 1485 | 841 | 1 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4993 | 1288 | 1 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 290 | 77 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 2 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 233 | 41 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7553 | 748 | 4 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 13 | 0 | 0 |
| 39 | itsyebekhe/mix | 246 | 66 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2932 | 43 | 0 | 0 |
| 41 | ssrsub/v2ray | 14 | 2 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 21 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 88 | 62 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4803 | 5 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 263 | 57 | 10 | 0 |
| 46 | lm705/all_alive.txt | 19 | 12 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2036 | 5 | 0 |
| 48 | sakha1370/all_valid_proxies.txt | 6476 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 101 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 27 | 7 | 0 | 0 |
| 51 | mheidari98/all | 12271 | 2574 | 20 | 6 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 77 | 41 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 3 | 0 | 0 | 0 |
| 54 | NiREvil/SSTime | 35 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 32 | 29 | 3 | 2 |
| 56 | wiki/hy2.txt | 2076 | 1737 | 15 | 2 |
| 57 | wiki/tuic.txt | 180 | 166 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 130 | 8 | 0 | 0 |
| 59 | anytls.txt | 14 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 1 | 1 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 597 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 262 | 187 | 0 | 0 |
| 66 | MustafaBaqer/tuic.txt | 49 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **69757** | **15198** | **130** | **39** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
