# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/53295796476
- **Date (UTC):** 2027-01-02 12:19
- **Duration:** 4 min
- **Xray core:** v26.12.31
- **Sing-box core:** v1.14.13

## Funnel

- **No-fingerprint excluded:** 5110 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13308 configs — **alive:** 196 (101 in allowed countries, 95 in other countries skipped)
- **Gemini-OK:** 51 of 101 (50 Gemini-blocked)
- **Quality rejects:** 40 (ka=17, jitter=14, dl=7, up=2) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 3 configs excluded (checked 32 unique IPs, 19 cached — 26 clean, 0 API/rate-limit errors)
- **In sub:** **29** configs = **29** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 29 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Sing-box core | Xray core |
|---|---|---|
| US 🇺🇸 | 15 | 0 |
| SG 🇸🇬 | 4 | 0 |
| FR 🇫🇷 | 3 | 0 |
| GB 🇬🇧 | 2 | 0 |
| DE 🇩🇪 | 2 | 0 |
| SE 🇸🇪 | 1 | 0 |
| CH 🇨🇭 | 1 | 0 |
| AU 🇦🇺 | 1 | 0 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 19 |
| anytls | 10 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 251 | 221 | 53 | 10 |
| 2 | miladtahanian/sub.txt | 98 | 82 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 88 | 46 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 14 | 8 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 100 | 53 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 441 | 88 | 2 | 0 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 134 | 11 | 2 |
| 9 | 0xRadikal/configs.txt | 1721 | 370 | 2 | 1 |
| 10 | 0xRadikal/configs_base64.txt | 2893 | 766 | 16 | 10 |
| 11 | ermaozi/v2ray.txt | 212 | 142 | 3 | 2 |
| 12 | ninjastrikers/all.txt | 1168 | 169 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 200 | 61 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 54 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1355 | 588 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 264 | 16 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 313 | 5 | 0 | 0 |
| 18 | shabane/merged.txt | 521 | 47 | 0 | 0 |
| 19 | lanzm/list.b64 | 831 | 23 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 327 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 49 | 4 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 2 | 1 | 0 | 0 |
| 23 | acymz/V2.txt | 186 | 1 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 251 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 513 | 152 | 1 | 1 |
| 26 | cbusifabcap/Z.txt | 934 | 164 | 19 | 5 |
| 27 | wuqb2i4f/mix | 70 | 48 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1302 | 160 | 2 | 0 |
| 29 | peasoft/list_raw.txt | 170 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2846 | 1537 | 3 | 2 |
| 31 | MustafaBaqer/mix-base64.txt | 678 | 40 | 0 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 3504 | 1081 | 1 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 266 | 34 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 24 | 1 | 0 | 0 |
| 35 | iboxz/mix.txt | 231 | 47 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7772 | 884 | 4 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 52 | 3 | 3 |
| 39 | itsyebekhe/mix | 227 | 59 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2283 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 20 | 5 | 1 | 1 |
| 42 | snakem982/v2ray-2.txt | 42 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 24 | 4 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 3320 | 3 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 243 | 38 | 2 | 0 |
| 46 | lm705/all_alive.txt | 19 | 19 | 0 | 0 |
| 47 | nikita29a/1.txt | 6244 | 1814 | 29 | 2 |
| 48 | sakha1370/all_valid_proxies.txt | 6256 | 12 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 104 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 27 | 9 | 0 | 0 |
| 51 | mheidari98/all | 12896 | 3712 | 20 | 5 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 26 | 18 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 3 | 1 | 0 | 0 |
| 54 | NiREvil/SSTime | 62 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 26 | 23 | 1 | 1 |
| 56 | wiki/hy2.txt | 1922 | 1526 | 15 | 4 |
| 57 | wiki/tuic.txt | 158 | 149 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 148 | 38 | 0 | 0 |
| 59 | anytls.txt | 10 | 5 | 5 | 2 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 7 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 245 | 194 | 3 | 0 |
| 66 | MustafaBaqer/tuic.txt | 1 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 6 | 1 | 0 | 0 |
| | **TOTAL** | **65662** | **15246** | **196** | **51** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
