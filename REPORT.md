# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52192738093
- **Date (UTC):** 2026-12-28 00:15
- **Duration:** 5 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 3050 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 2928 configs — **alive:** 125 (87 in allowed countries, 38 in other countries skipped)
- **Gemini-OK:** 45 of 87 (42 Gemini-blocked)
- **Quality rejects:** 36 (ka=26, jitter=5, dl=4, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 23 unique IPs, 20 cached — 21 clean, 0 API/rate-limit errors)
- **In sub:** **29** configs = **29** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 22 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 16 |
| NL 🇳🇱 | 4 |
| DE 🇩🇪 | 3 |
| FR 🇫🇷 | 2 |
| GB 🇬🇧 | 2 |
| SE 🇸🇪 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 16 |
| anytls | 13 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 491 | 416 | 19 | 6 |
| 2 | miladtahanian/sub.txt | 112 | 84 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 153 | 92 | 1 | 1 |
| 4 | MahanKenway/vless.txt | 112 | 54 | 0 | 0 |
| 5 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 6 | iampedii/base64.txt | 322 | 44 | 6 | 2 |
| 7 | Au1rxx/v2ray-base64.txt | 879 | 157 | 11 | 3 |
| 8 | 0xRadikal/configs_base64.txt | 2640 | 840 | 14 | 8 |
| 9 | ermaozi/v2ray.txt | 194 | 128 | 0 | 0 |
| 10 | Farid-Karimi/mixed_iran.txt | 86 | 11 | 0 | 0 |
| 11 | 10ium/merged_base64 | 1377 | 641 | 0 | 0 |
| 12 | Danialsamadi/AllConfigsSub.txt | 220 | 28 | 0 | 0 |
| 13 | shabane/merged.txt | 1629 | 111 | 0 | 0 |
| 14 | lanzm/list.b64 | 126 | 29 | 0 | 0 |
| 15 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 16 | acymz/V2.txt | 191 | 64 | 1 | 1 |
| 17 | pourih/pfs_servers.txt | 491 | 0 | 0 | 0 |
| 18 | ShatakVPN/all.txt | 438 | 155 | 1 | 0 |
| 19 | cbusifabcap/Z.txt | 852 | 187 | 21 | 9 |
| 20 | wuqb2i4f/mix | 70 | 47 | 0 | 0 |
| 21 | peasoft/list_raw.txt | 164 | 0 | 0 | 0 |
| 22 | Barabama/merged.txt | 1922 | 770 | 7 | 5 |
| 23 | MustafaBaqer/mix-base64.txt | 1671 | 941 | 1 | 0 |
| 24 | barry-far/All_Configs_base64_Sub.txt | 4951 | 1343 | 1 | 1 |
| 25 | VPN-Subcription-Links/v2ray.config.txt | 290 | 68 | 0 | 0 |
| 26 | iboxz/mix.txt | 230 | 42 | 0 | 0 |
| 27 | DukeMehdi/All-DukeMehdi-Configs.txt | 7492 | 863 | 5 | 0 |
| 28 | Q3dlaXpoaQ/cg1.txt | 135 | 13 | 0 | 0 |
| 29 | itsyebekhe/mix | 245 | 72 | 0 | 0 |
| 30 | Surfboardv2ray/converted.txt | 2918 | 4 | 0 | 0 |
| 31 | ssrsub/v2ray | 26 | 3 | 0 | 0 |
| 32 | snakem982/v2ray-2.txt | 22 | 1 | 0 | 0 |
| 33 | luxxuria/ping_tested.txt | 182 | 110 | 0 | 0 |
| 34 | Surfboardv2ray/mixed | 4763 | 5 | 0 | 0 |
| 35 | bobrinaw/working_configs.txt | 416 | 117 | 5 | 0 |
| 36 | lm705/all_alive.txt | 19 | 13 | 0 | 0 |
| 37 | nikita29a/1.txt | 6315 | 2028 | 5 | 1 |
| 38 | sakha1370/all_valid_proxies.txt | 6476 | 16 | 3 | 1 |
| 39 | Hidashimora/3.1.txt | 227 | 103 | 0 | 0 |
| 40 | zieng2/vless_lite.txt | 49 | 26 | 0 | 0 |
| 41 | igareck/WHITE-CIDR-RU-all.txt | 117 | 94 | 0 | 0 |
| 42 | NiREvil/SSTime | 35 | 0 | 0 | 0 |
| 43 | wiki/hy2.txt | 2123 | 1843 | 15 | 2 |
| 44 | DaBao-Lee/base64 | 138 | 19 | 0 | 0 |
| 45 | anytls.txt | 15 | 5 | 5 | 5 |
| 46 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 47 | MustafaBaqer/hy2.txt | 571 | 0 | 0 | 0 |
| 48 | morpheusadam/tuic.txt | 263 | 245 | 3 | 0 |
| 49 | MustafaBaqer/tuic.txt | 42 | 0 | 0 | 0 |
| 50 | kort0881/tuic.txt | 5 | 2 | 1 | 0 |
| | **TOTAL** | **52330** | **11920** | **125** | **45** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
