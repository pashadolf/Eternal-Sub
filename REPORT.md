# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52027884710
- **Date (UTC):** 2026-12-27 00:01
- **Duration:** 6 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 4635 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3176 configs — **alive:** 134 (94 in allowed countries, 40 in other countries skipped)
- **Gemini-OK:** 46 of 94 (48 Gemini-blocked)
- **Quality rejects:** 5 (jitter=3, dl=2) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 38 unique IPs, 30 cached — 35 clean, 0 API/rate-limit errors)
- **In sub:** **41** configs = **41** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 46 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 22 |
| NL 🇳🇱 | 7 |
| FR 🇫🇷 | 3 |
| CH 🇨🇭 | 2 |
| GB 🇬🇧 | 2 |
| AU 🇦🇺 | 2 |
| SG 🇸🇬 | 2 |
| DE 🇩🇪 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 27 |
| anytls | 14 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 301 | 248 | 20 | 8 |
| 2 | miladtahanian/sub.txt | 92 | 71 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 161 | 105 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 12 | 4 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 116 | 49 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 575 | 100 | 10 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 858 | 159 | 12 | 3 |
| 9 | 0xRadikal/configs.txt | 1807 | 338 | 2 | 1 |
| 10 | 0xRadikal/configs_base64.txt | 2562 | 573 | 10 | 5 |
| 11 | ermaozi/v2ray.txt | 191 | 108 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1255 | 208 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 99 | 15 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 34 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1365 | 642 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 209 | 12 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 212 | 5 | 0 | 0 |
| 18 | shabane/merged.txt | 1629 | 86 | 0 | 0 |
| 19 | lanzm/list.b64 | 132 | 39 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 320 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 66 | 10 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 3 | 0 | 0 |
| 23 | acymz/V2.txt | 118 | 10 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 301 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 454 | 148 | 2 | 0 |
| 26 | cbusifabcap/Z.txt | 739 | 141 | 19 | 10 |
| 27 | wuqb2i4f/mix | 70 | 45 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1614 | 258 | 2 | 2 |
| 29 | peasoft/list_raw.txt | 158 | 14 | 0 | 0 |
| 30 | Barabama/merged.txt | 1907 | 794 | 9 | 4 |
| 31 | MustafaBaqer/mix-base64.txt | 1888 | 928 | 4 | 1 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4924 | 1189 | 0 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 290 | 35 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 23 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 233 | 40 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 4577 | 253 | 3 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 12 | 0 | 0 |
| 39 | itsyebekhe/mix | 252 | 69 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2852 | 34 | 0 | 0 |
| 41 | ssrsub/v2ray | 17 | 2 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 15 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 100 | 6 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4729 | 6 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 265 | 25 | 0 | 0 |
| 46 | lm705/all_alive.txt | 1 | 0 | 0 | 0 |
| 47 | nikita29a/1.txt | 5871 | 1896 | 3 | 1 |
| 48 | sakha1370/all_valid_proxies.txt | 5871 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 103 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 22 | 4 | 0 | 0 |
| 51 | mheidari98/all | 10614 | 1982 | 19 | 7 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 25 | 7 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 15 | 1 | 0 | 0 |
| 54 | NiREvil/SSTime | 40 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 30 | 26 | 2 | 1 |
| 56 | wiki/hy2.txt | 2194 | 1841 | 13 | 0 |
| 57 | wiki/tuic.txt | 175 | 161 | 1 | 0 |
| 58 | DaBao-Lee/base64 | 357 | 7 | 0 | 0 |
| 59 | anytls.txt | 16 | 1 | 1 | 1 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 556 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 263 | 200 | 1 | 0 |
| 66 | MustafaBaqer/tuic.txt | 26 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 6 | 2 | 1 | 0 |
| | **TOTAL** | **64518** | **13475** | **134** | **46** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
