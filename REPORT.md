# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/51799217154
- **Date (UTC):** 2026-12-25 14:32
- **Duration:** 8 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 4560 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3672 configs — **alive:** 479 (443 in allowed countries, 36 in other countries skipped)
- **Gemini-OK:** 402 of 443 (41 Gemini-blocked)
- **Quality rejects:** 90 (jitter=83, dl=4, ka=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 245 unique IPs — 23 clean, 220 API/rate-limit errors)
- **In sub:** **318** configs = **318** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 33 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 303 |
| NL 🇳🇱 | 7 |
| FR 🇫🇷 | 2 |
| SG 🇸🇬 | 2 |
| CA 🇨🇦 | 1 |
| AU 🇦🇺 | 1 |
| GB 🇬🇧 | 1 |
| CH 🇨🇭 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| wireguard | 289 |
| hysteria2 | 23 |
| anytls | 6 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 328 | 259 | 11 | 8 |
| 2 | miladtahanian/sub.txt | 75 | 58 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 149 | 81 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 3 | 1 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 0 | 0 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 503 | 73 | 3 | 0 |
| 8 | Au1rxx/v2ray-base64.txt | 740 | 127 | 10 | 1 |
| 9 | 0xRadikal/configs.txt | 1537 | 271 | 4 | 3 |
| 10 | 0xRadikal/configs_base64.txt | 2508 | 587 | 8 | 2 |
| 11 | ermaozi/v2ray.txt | 180 | 114 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 1025 | 141 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 83 | 18 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 37 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1347 | 587 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 199 | 15 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 242 | 6 | 0 | 0 |
| 18 | Twiddllo/result.txt | 158 | 7 | 0 | 0 |
| 19 | shabane/merged.txt | 1629 | 68 | 0 | 0 |
| 20 | lanzm/list.b64 | 145 | 45 | 0 | 0 |
| 21 | BlueKnightNet/BlueKnight.txt | 661 | 319 | 0 | 0 |
| 22 | lagzian/subscription-all.b64 | 47 | 7 | 0 | 0 |
| 23 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 24 | acymz/V2.txt | 167 | 2 | 0 | 0 |
| 25 | pourih/pfs_servers.txt | 328 | 0 | 0 | 0 |
| 26 | ShatakVPN/all.txt | 471 | 153 | 0 | 0 |
| 27 | cbusifabcap/Z.txt | 886 | 218 | 18 | 11 |
| 28 | wuqb2i4f/mix | 70 | 48 | 0 | 0 |
| 29 | whoahaow/bypass-all.txt | 1678 | 231 | 1 | 0 |
| 30 | peasoft/list_raw.txt | 153 | 0 | 0 | 0 |
| 31 | Barabama/merged.txt | 1870 | 752 | 13 | 9 |
| 32 | MustafaBaqer/mix-base64.txt | 2079 | 1248 | 359 | 355 |
| 33 | barry-far/All_Configs_base64_Sub.txt | 4907 | 1273 | 0 | 0 |
| 34 | VPN-Subcription-Links/v2ray.config.txt | 310 | 63 | 0 | 0 |
| 35 | SoliSpirit/sub2.txt | 12 | 0 | 0 | 0 |
| 36 | iboxz/mix.txt | 219 | 72 | 0 | 0 |
| 37 | DukeMehdi/All-DukeMehdi-Configs.txt | 7073 | 691 | 3 | 0 |
| 38 | free18/v.txt | 4 | 0 | 0 | 0 |
| 39 | Q3dlaXpoaQ/cg1.txt | 84 | 20 | 0 | 0 |
| 40 | itsyebekhe/mix | 249 | 65 | 0 | 0 |
| 41 | Surfboardv2ray/converted.txt | 2905 | 0 | 0 | 0 |
| 42 | ssrsub/v2ray | 50 | 16 | 3 | 1 |
| 43 | snakem982/v2ray-2.txt | 12 | 0 | 0 | 0 |
| 44 | luxxuria/ping_tested.txt | 43 | 12 | 0 | 0 |
| 45 | Surfboardv2ray/mixed | 4705 | 3 | 0 | 0 |
| 46 | bobrinaw/working_configs.txt | 252 | 54 | 0 | 0 |
| 47 | lm705/all_alive.txt | 13 | 4 | 1 | 1 |
| 48 | nikita29a/1.txt | 4421 | 1276 | 5 | 0 |
| 49 | sakha1370/all_valid_proxies.txt | 4537 | 8 | 0 | 0 |
| 50 | Hidashimora/3.1.txt | 227 | 105 | 0 | 0 |
| 51 | zieng2/vless_lite.txt | 26 | 6 | 0 | 0 |
| 52 | mheidari98/all | 10295 | 2304 | 15 | 2 |
| 53 | igareck/WHITE-CIDR-RU-all.txt | 32 | 25 | 0 | 0 |
| 54 | shaoyouvip/base64.txt | 0 | 0 | 0 | 0 |
| 55 | NiREvil/SSTime | 25 | 3 | 0 | 0 |
| 56 | wiki/anytls.txt | 28 | 28 | 4 | 3 |
| 57 | wiki/hy2.txt | 2225 | 1897 | 14 | 3 |
| 58 | wiki/tuic.txt | 191 | 180 | 0 | 0 |
| 59 | DaBao-Lee/base64 | 192 | 23 | 3 | 2 |
| 60 | anytls.txt | 17 | 5 | 2 | 0 |
| 61 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 62 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 63 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 64 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 65 | MustafaBaqer/hy2.txt | 567 | 0 | 0 | 0 |
| 66 | morpheusadam/tuic.txt | 273 | 179 | 0 | 0 |
| 67 | MustafaBaqer/tuic.txt | 31 | 0 | 0 | 0 |
| 68 | kort0881/tuic.txt | 8 | 3 | 1 | 0 |
| | **TOTAL** | **63435** | **13898** | **479** | **402** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
