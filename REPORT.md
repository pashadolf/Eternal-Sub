# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52654740200
- **Date (UTC):** 2026-12-30 01:33
- **Duration:** 4 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.12

## Funnel

- **No-fingerprint excluded:** 4720 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3211 configs — **alive:** 123 (92 in allowed countries, 31 in other countries skipped)
- **Gemini-OK:** 44 of 92 (48 Gemini-blocked)
- **Quality rejects:** 10 (jitter=5, dl=3, up=1, ka=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 37 unique IPs, 33 cached — 35 clean, 0 API/rate-limit errors)
- **In sub:** **42** configs = **42** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 39 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 13 |
| NL 🇳🇱 | 10 |
| GB 🇬🇧 | 4 |
| SG 🇸🇬 | 4 |
| FR 🇫🇷 | 3 |
| CA 🇨🇦 | 2 |
| DE 🇩🇪 | 2 |
| AU 🇦🇺 | 2 |
| CH 🇨🇭 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 31 |
| anytls | 11 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 390 | 321 | 15 | 6 |
| 2 | miladtahanian/sub.txt | 108 | 84 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 174 | 110 | 1 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 15 | 11 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 111 | 44 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 457 | 69 | 7 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 133 | 11 | 2 |
| 9 | 0xRadikal/configs.txt | 1880 | 448 | 2 | 1 |
| 10 | 0xRadikal/configs_base64.txt | 2573 | 533 | 18 | 13 |
| 11 | ermaozi/v2ray.txt | 208 | 142 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1004 | 197 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 172 | 52 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 38 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1389 | 594 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 232 | 15 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 243 | 9 | 0 | 0 |
| 18 | shabane/merged.txt | 780 | 83 | 0 | 0 |
| 19 | lanzm/list.b64 | 146 | 53 | 1 | 1 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 323 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 74 | 10 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 3 | 0 | 0 |
| 23 | acymz/V2.txt | 179 | 5 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 390 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 463 | 150 | 0 | 0 |
| 26 | cbusifabcap/Z.txt | 704 | 106 | 14 | 5 |
| 27 | wuqb2i4f/mix | 70 | 49 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 2071 | 792 | 1 | 1 |
| 29 | peasoft/list_raw.txt | 177 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2229 | 794 | 1 | 1 |
| 31 | MustafaBaqer/mix-base64.txt | 1590 | 939 | 2 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 5226 | 1361 | 1 | 1 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 341 | 102 | 1 | 1 |
| 34 | SoliSpirit/sub2.txt | 20 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 222 | 37 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7516 | 604 | 2 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 31 | 4 | 3 |
| 39 | itsyebekhe/mix | 249 | 69 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 3116 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 16 | 9 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 31 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 232 | 108 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 5013 | 71 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 313 | 37 | 1 | 0 |
| 46 | lm705/all_alive.txt | 19 | 18 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2197 | 3 | 0 |
| 48 | sakha1370/all_valid_proxies.txt | 6476 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 103 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 39 | 14 | 0 | 0 |
| 51 | mheidari98/all | 11198 | 2085 | 20 | 5 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 111 | 70 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 25 | 9 | 0 | 0 |
| 54 | NiREvil/SSTime | 40 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 40 | 36 | 2 | 1 |
| 56 | wiki/hy2.txt | 2111 | 1757 | 16 | 2 |
| 57 | wiki/tuic.txt | 211 | 197 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 137 | 21 | 0 | 0 |
| 59 | anytls.txt | 5 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 0 | 0 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 659 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 266 | 168 | 0 | 0 |
| 66 | MustafaBaqer/tuic.txt | 30 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **70153** | **15317** | **123** | **44** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
