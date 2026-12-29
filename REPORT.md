# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52438706055
- **Date (UTC):** 2026-12-29 03:15
- **Duration:** 5 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.12

## Funnel

- **No-fingerprint excluded:** 4765 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3042 configs — **alive:** 133 (98 in allowed countries, 35 in other countries skipped)
- **Gemini-OK:** 49 of 98 (49 Gemini-blocked)
- **Quality rejects:** 14 (jitter=9, dl=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 36 unique IPs, 31 cached — 33 clean, 0 API/rate-limit errors)
- **In sub:** **40** configs = **40** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 42 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 15 |
| NL 🇳🇱 | 10 |
| FR 🇫🇷 | 5 |
| GB 🇬🇧 | 5 |
| CH 🇨🇭 | 2 |
| CA 🇨🇦 | 1 |
| DE 🇩🇪 | 1 |
| SG 🇸🇬 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 26 |
| anytls | 14 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 314 | 262 | 20 | 9 |
| 2 | miladtahanian/sub.txt | 107 | 91 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 169 | 100 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 12 | 5 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 117 | 55 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 513 | 90 | 6 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 137 | 13 | 2 |
| 9 | 0xRadikal/configs.txt | 1733 | 362 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2708 | 545 | 2 | 0 |
| 11 | ermaozi/v2ray.txt | 187 | 132 | 3 | 1 |
| 12 | ninjastrikers/all.txt | 1113 | 190 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 315 | 135 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 41 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1292 | 521 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 198 | 8 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 210 | 5 | 0 | 0 |
| 18 | shabane/merged.txt | 780 | 74 | 0 | 0 |
| 19 | lanzm/list.b64 | 157 | 60 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 320 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 55 | 9 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 166 | 4 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 314 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 476 | 173 | 7 | 4 |
| 26 | cbusifabcap/Z.txt | 747 | 134 | 20 | 11 |
| 27 | wuqb2i4f/mix | 70 | 47 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1942 | 638 | 0 | 0 |
| 29 | peasoft/list_raw.txt | 148 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2202 | 761 | 7 | 5 |
| 31 | MustafaBaqer/mix-base64.txt | 1561 | 874 | 0 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4993 | 1327 | 0 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 290 | 103 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 8 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 228 | 41 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7447 | 742 | 5 | 2 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 13 | 0 | 0 |
| 39 | itsyebekhe/mix | 249 | 68 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2911 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 17 | 2 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 39 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 111 | 26 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 5106 | 182 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 209 | 27 | 2 | 1 |
| 46 | lm705/all_alive.txt | 19 | 18 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2131 | 6 | 0 |
| 48 | sakha1370/all_valid_proxies.txt | 6476 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 102 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 24 | 8 | 0 | 0 |
| 51 | mheidari98/all | 10896 | 1911 | 19 | 7 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 95 | 41 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 36 | 19 | 0 | 0 |
| 54 | NiREvil/SSTime | 40 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 31 | 29 | 4 | 3 |
| 56 | wiki/hy2.txt | 1910 | 1538 | 18 | 2 |
| 57 | wiki/tuic.txt | 210 | 189 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 130 | 8 | 0 | 0 |
| 59 | anytls.txt | 15 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 1 | 1 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 697 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 265 | 163 | 1 | 0 |
| 66 | MustafaBaqer/tuic.txt | 49 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **68770** | **14572** | **133** | **49** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
