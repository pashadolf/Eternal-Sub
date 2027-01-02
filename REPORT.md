# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/53229533643
- **Date (UTC):** 2027-01-02 01:33
- **Duration:** 5 min
- **Xray core:** v26.12.31
- **Sing-box core:** v1.14.13

## Funnel

- **No-fingerprint excluded:** 5448 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13981 configs — **alive:** 238 (96 in allowed countries, 142 in other countries skipped)
- **Gemini-OK:** 47 of 96 (49 Gemini-blocked)
- **Quality rejects:** 33 (ka=16, jitter=11, dl=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 27 unique IPs, 12 cached — 23 clean, 0 API/rate-limit errors)
- **In sub:** **34** configs = **34** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 28 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Sing-box core | Xray core |
|---|---|---|
| US 🇺🇸 | 10 | 0 |
| FR 🇫🇷 | 8 | 0 |
| SG 🇸🇬 | 4 | 0 |
| FI 🇫🇮 | 3 | 0 |
| NL 🇳🇱 | 2 | 0 |
| DE 🇩🇪 | 2 | 0 |
| GB 🇬🇧 | 2 | 0 |
| AU 🇦🇺 | 2 | 0 |
| SE 🇸🇪 | 1 | 0 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 21 |
| anytls | 13 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 189 | 159 | 24 | 6 |
| 2 | miladtahanian/sub.txt | 104 | 79 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 153 | 87 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 11 | 6 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 113 | 50 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 315 | 73 | 4 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 136 | 11 | 2 |
| 9 | 0xRadikal/configs.txt | 1811 | 453 | 2 | 1 |
| 10 | 0xRadikal/configs_base64.txt | 2717 | 682 | 16 | 9 |
| 11 | ermaozi/v2ray.txt | 203 | 141 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 1064 | 181 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 89 | 27 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 47 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1355 | 579 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 245 | 18 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 322 | 10 | 0 | 0 |
| 18 | shabane/merged.txt | 521 | 45 | 0 | 0 |
| 19 | lanzm/list.b64 | 850 | 30 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 324 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 48 | 7 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 156 | 3 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 189 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 515 | 154 | 1 | 1 |
| 26 | cbusifabcap/Z.txt | 835 | 185 | 27 | 6 |
| 27 | wuqb2i4f/mix | 70 | 45 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 2504 | 1249 | 33 | 0 |
| 29 | peasoft/list_raw.txt | 162 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2210 | 716 | 3 | 3 |
| 31 | MustafaBaqer/mix-base64.txt | 1713 | 865 | 1 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4244 | 1202 | 1 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 295 | 33 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 12 | 1 | 0 | 0 |
| 35 | iboxz/mix.txt | 228 | 37 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7672 | 726 | 20 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 46 | 2 | 2 |
| 39 | itsyebekhe/mix | 246 | 71 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2638 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 19 | 8 | 1 | 1 |
| 42 | snakem982/v2ray-2.txt | 41 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 123 | 43 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4054 | 4 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 207 | 8 | 3 | 0 |
| 46 | lm705/all_alive.txt | 19 | 19 | 0 | 0 |
| 47 | nikita29a/1.txt | 6421 | 1780 | 26 | 4 |
| 48 | sakha1370/all_valid_proxies.txt | 6421 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 101 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 26 | 7 | 0 | 0 |
| 51 | mheidari98/all | 12997 | 3574 | 19 | 5 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 5 | 1 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 15 | 3 | 0 | 0 |
| 54 | NiREvil/SSTime | 62 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 30 | 26 | 0 | 0 |
| 56 | wiki/hy2.txt | 2147 | 1525 | 35 | 2 |
| 57 | wiki/tuic.txt | 190 | 145 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 172 | 27 | 1 | 1 |
| 59 | anytls.txt | 11 | 3 | 3 | 1 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 1 | 1 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 441 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 254 | 186 | 4 | 0 |
| 66 | MustafaBaqer/tuic.txt | 38 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 6 | 1 | 0 | 0 |
| | **TOTAL** | **69680** | **16038** | **238** | **47** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
