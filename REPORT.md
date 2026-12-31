# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52970042820
- **Date (UTC):** 2026-12-31 13:12
- **Duration:** 5 min
- **Xray core:** v26.12.31
- **Sing-box core:** v1.14.13

## Funnel

- **No-fingerprint excluded:** 5135 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 2677 configs — **alive:** 122 (92 in allowed countries, 30 in other countries skipped)
- **Gemini-OK:** 42 of 92 (50 Gemini-blocked)
- **Quality rejects:** 30 (jitter=14, ka=10, dl=5, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 28 unique IPs, 27 cached — 27 clean, 0 API/rate-limit errors)
- **In sub:** **32** configs = **32** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 30 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 12 |
| NL 🇳🇱 | 5 |
| DE 🇩🇪 | 3 |
| GB 🇬🇧 | 3 |
| SG 🇸🇬 | 3 |
| CH 🇨🇭 | 2 |
| FR 🇫🇷 | 2 |
| FI 🇫🇮 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 24 |
| anytls | 8 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 259 | 227 | 16 | 6 |
| 2 | miladtahanian/sub.txt | 113 | 89 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 157 | 75 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 7 | 3 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 108 | 50 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 437 | 62 | 4 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 137 | 12 | 2 |
| 9 | 0xRadikal/configs.txt | 1689 | 298 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2753 | 591 | 20 | 14 |
| 11 | ermaozi/v2ray.txt | 212 | 144 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1102 | 179 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 130 | 39 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 40 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1357 | 623 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 249 | 20 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 245 | 4 | 0 | 0 |
| 18 | shabane/merged.txt | 774 | 41 | 0 | 0 |
| 19 | lanzm/list.b64 | 103 | 28 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 326 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 60 | 12 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 191 | 2 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 259 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 512 | 157 | 1 | 1 |
| 26 | cbusifabcap/Z.txt | 865 | 147 | 16 | 5 |
| 27 | wuqb2i4f/mix | 70 | 47 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1092 | 133 | 0 | 0 |
| 29 | peasoft/list_raw.txt | 174 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2256 | 930 | 3 | 1 |
| 31 | MustafaBaqer/mix-base64.txt | 1713 | 858 | 1 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 5141 | 1349 | 0 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 278 | 16 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 16 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 230 | 37 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7283 | 591 | 5 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 44 | 4 | 3 |
| 39 | itsyebekhe/mix | 254 | 72 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 3081 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 21 | 3 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 38 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 73 | 35 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4847 | 80 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 134 | 15 | 0 | 0 |
| 46 | lm705/all_alive.txt | 19 | 18 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2339 | 5 | 1 |
| 48 | sakha1370/all_valid_proxies.txt | 6476 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 104 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 21 | 5 | 0 | 0 |
| 51 | mheidari98/all | 13406 | 3827 | 20 | 6 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 5 | 4 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 2 | 1 | 1 | 0 |
| 54 | NiREvil/SSTime | 32 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 35 | 32 | 2 | 1 |
| 56 | wiki/hy2.txt | 1969 | 1446 | 12 | 1 |
| 57 | wiki/tuic.txt | 187 | 144 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 163 | 22 | 0 | 0 |
| 59 | anytls.txt | 9 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 0 | 0 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 441 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 262 | 198 | 0 | 0 |
| 66 | MustafaBaqer/tuic.txt | 38 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **70010** | **15754** | **122** | **42** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
