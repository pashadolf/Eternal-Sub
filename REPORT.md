# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52103891037
- **Date (UTC):** 2026-12-27 11:54
- **Duration:** 6 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 4889 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3206 configs — **alive:** 126 (92 in allowed countries, 34 in other countries skipped)
- **Gemini-OK:** 50 of 92 (42 Gemini-blocked)
- **Quality rejects:** 30 (ka=15, jitter=10, dl=4, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 26 unique IPs, 21 cached — 25 clean, 0 API/rate-limit errors)
- **In sub:** **31** configs = **31** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 31 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 20 |
| NL 🇳🇱 | 3 |
| AU 🇦🇺 | 2 |
| FR 🇫🇷 | 1 |
| DE 🇩🇪 | 1 |
| SE 🇸🇪 | 1 |
| CH 🇨🇭 | 1 |
| GB 🇬🇧 | 1 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 21 |
| anytls | 10 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 228 | 185 | 24 | 8 |
| 2 | miladtahanian/sub.txt | 121 | 90 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 182 | 102 | 1 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 8 | 3 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 113 | 53 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 412 | 49 | 4 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 868 | 144 | 8 | 3 |
| 9 | 0xRadikal/configs.txt | 810 | 196 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2817 | 822 | 11 | 6 |
| 11 | ermaozi/v2ray.txt | 210 | 118 | 1 | 0 |
| 12 | ninjastrikers/all.txt | 1203 | 204 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 99 | 18 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 37 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1365 | 646 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 183 | 10 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 280 | 9 | 0 | 0 |
| 18 | shabane/merged.txt | 1629 | 92 | 0 | 0 |
| 19 | lanzm/list.b64 | 119 | 34 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 321 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 60 | 9 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 182 | 65 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 228 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 481 | 159 | 0 | 0 |
| 26 | cbusifabcap/Z.txt | 1317 | 531 | 21 | 12 |
| 27 | wuqb2i4f/mix | 70 | 44 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1287 | 188 | 2 | 1 |
| 29 | peasoft/list_raw.txt | 162 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 1922 | 459 | 5 | 3 |
| 31 | MustafaBaqer/mix-base64.txt | 1744 | 1003 | 1 | 1 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4959 | 1246 | 1 | 1 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 290 | 64 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 12 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 232 | 44 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 5028 | 322 | 2 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 12 | 0 | 0 |
| 39 | itsyebekhe/mix | 251 | 66 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2936 | 35 | 0 | 0 |
| 41 | ssrsub/v2ray | 26 | 3 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 32 | 4 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 40 | 17 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4766 | 5 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 323 | 160 | 2 | 1 |
| 46 | lm705/all_alive.txt | 19 | 3 | 0 | 0 |
| 47 | nikita29a/1.txt | 6224 | 2010 | 5 | 1 |
| 48 | sakha1370/all_valid_proxies.txt | 6224 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 103 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 23 | 4 | 0 | 0 |
| 51 | mheidari98/all | 11389 | 2165 | 23 | 8 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 60 | 53 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 5 | 0 | 0 | 0 |
| 54 | NiREvil/SSTime | 40 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 30 | 25 | 1 | 0 |
| 56 | wiki/hy2.txt | 2151 | 1807 | 13 | 1 |
| 57 | wiki/tuic.txt | 182 | 166 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 138 | 18 | 0 | 0 |
| 59 | anytls.txt | 13 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 640 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 263 | 193 | 1 | 0 |
| 66 | MustafaBaqer/tuic.txt | 44 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **65713** | **14228** | **126** | **50** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
