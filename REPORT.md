# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/51803768967
- **Date (UTC):** 2026-12-25 15:07
- **Duration:** 6 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 4577 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3292 configs — **alive:** 114 (78 in allowed countries, 36 in other countries skipped)
- **Gemini-OK:** 36 of 78 (42 Gemini-blocked)
- **Quality rejects:** 23 (jitter=16, dl=5, ka=2) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 27 unique IPs — 23 clean, 2 API/rate-limit errors)
- **In sub:** **30** configs = **30** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 23 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 16 |
| NL 🇳🇱 | 7 |
| FR 🇫🇷 | 2 |
| GB 🇬🇧 | 2 |
| SG 🇸🇬 | 2 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 20 |
| anytls | 10 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 328 | 259 | 13 | 8 |
| 2 | miladtahanian/sub.txt | 75 | 58 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 149 | 81 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 3 | 1 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 0 | 0 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 503 | 73 | 3 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 737 | 131 | 10 | 1 |
| 9 | 0xRadikal/configs.txt | 1532 | 280 | 2 | 1 |
| 10 | 0xRadikal/configs_base64.txt | 2510 | 583 | 7 | 2 |
| 11 | ermaozi/v2ray.txt | 180 | 114 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 1025 | 140 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 83 | 18 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 36 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1151 | 519 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 199 | 15 | 1 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 242 | 5 | 0 | 0 |
| 18 | Twiddllo/result.txt | 158 | 6 | 0 | 0 |
| 19 | shabane/merged.txt | 1629 | 67 | 0 | 0 |
| 20 | lanzm/list.b64 | 143 | 48 | 0 | 0 |
| 21 | BlueKnightNet/BlueKnight.txt | 661 | 318 | 0 | 0 |
| 22 | lagzian/subscription-all.b64 | 47 | 7 | 0 | 0 |
| 23 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 24 | acymz/V2.txt | 167 | 2 | 0 | 0 |
| 25 | pourih/pfs_servers.txt | 328 | 0 | 0 | 0 |
| 26 | ShatakVPN/all.txt | 471 | 153 | 0 | 0 |
| 27 | cbusifabcap/Z.txt | 885 | 214 | 17 | 11 |
| 28 | wuqb2i4f/mix | 70 | 48 | 0 | 0 |
| 29 | whoahaow/bypass-all.txt | 1694 | 245 | 1 | 0 |
| 30 | peasoft/list_raw.txt | 153 | 0 | 0 | 0 |
| 31 | Barabama/merged.txt | 1861 | 742 | 5 | 1 |
| 32 | MustafaBaqer/mix-base64.txt | 1792 | 944 | 2 | 0 |
| 33 | barry-far/All_Configs_base64_Sub.txt | 4907 | 1273 | 0 | 0 |
| 34 | VPN-Subcription-Links/v2ray.config.txt | 310 | 62 | 0 | 0 |
| 35 | SoliSpirit/sub2.txt | 12 | 0 | 0 | 0 |
| 36 | iboxz/mix.txt | 219 | 72 | 0 | 0 |
| 37 | DukeMehdi/All-DukeMehdi-Configs.txt | 7073 | 690 | 4 | 0 |
| 38 | free18/v.txt | 4 | 0 | 0 | 0 |
| 39 | Q3dlaXpoaQ/cg1.txt | 84 | 20 | 0 | 0 |
| 40 | itsyebekhe/mix | 249 | 65 | 0 | 0 |
| 41 | Surfboardv2ray/converted.txt | 2905 | 0 | 0 | 0 |
| 42 | ssrsub/v2ray | 50 | 18 | 3 | 1 |
| 43 | snakem982/v2ray-2.txt | 12 | 0 | 0 | 0 |
| 44 | luxxuria/ping_tested.txt | 62 | 33 | 0 | 0 |
| 45 | Surfboardv2ray/mixed | 4705 | 4 | 0 | 0 |
| 46 | bobrinaw/working_configs.txt | 209 | 40 | 0 | 0 |
| 47 | lm705/all_alive.txt | 13 | 4 | 0 | 0 |
| 48 | nikita29a/1.txt | 4421 | 1268 | 5 | 0 |
| 49 | sakha1370/all_valid_proxies.txt | 4537 | 6 | 0 | 0 |
| 50 | Hidashimora/3.1.txt | 227 | 104 | 0 | 0 |
| 51 | zieng2/vless_lite.txt | 34 | 12 | 0 | 0 |
| 52 | mheidari98/all | 10295 | 2323 | 16 | 2 |
| 53 | igareck/WHITE-CIDR-RU-all.txt | 25 | 20 | 0 | 0 |
| 54 | shaoyouvip/base64.txt | 0 | 0 | 0 | 0 |
| 55 | NiREvil/SSTime | 25 | 3 | 1 | 0 |
| 56 | wiki/anytls.txt | 28 | 28 | 4 | 3 |
| 57 | wiki/hy2.txt | 2225 | 1886 | 14 | 2 |
| 58 | wiki/tuic.txt | 191 | 177 | 1 | 0 |
| 59 | DaBao-Lee/base64 | 183 | 22 | 2 | 2 |
| 60 | anytls.txt | 17 | 5 | 1 | 0 |
| 61 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 62 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 63 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 64 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 65 | MustafaBaqer/hy2.txt | 627 | 0 | 0 | 0 |
| 66 | morpheusadam/tuic.txt | 273 | 181 | 0 | 0 |
| 67 | MustafaBaqer/tuic.txt | 37 | 0 | 0 | 0 |
| 68 | kort0881/tuic.txt | 8 | 3 | 1 | 0 |
| | **TOTAL** | **62984** | **13536** | **114** | **36** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
