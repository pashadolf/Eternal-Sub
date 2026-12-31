# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/52877072420
- **Date (UTC):** 2026-12-31 01:20
- **Duration:** 5 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.12

## Funnel

- **No-fingerprint excluded:** 4830 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 2672 configs — **alive:** 122 (92 in allowed countries, 30 in other countries skipped)
- **Gemini-OK:** 40 of 92 (52 Gemini-blocked)
- **Quality rejects:** 7 (dl=4, jitter=2, ka=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 35 unique IPs, 32 cached — 33 clean, 0 API/rate-limit errors)
- **In sub:** **37** configs = **37** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 47 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 11 |
| NL 🇳🇱 | 7 |
| FR 🇫🇷 | 5 |
| GB 🇬🇧 | 4 |
| DE 🇩🇪 | 3 |
| AU 🇦🇺 | 2 |
| SG 🇸🇬 | 2 |
| CA 🇨🇦 | 1 |
| CH 🇨🇭 | 1 |
| FI 🇫🇮 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 27 |
| anytls | 10 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 206 | 173 | 15 | 6 |
| 2 | miladtahanian/sub.txt | 111 | 91 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 168 | 98 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 8 | 5 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 128 | 46 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 303 | 77 | 10 | 4 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 136 | 11 | 2 |
| 9 | 0xRadikal/configs.txt | 1747 | 361 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2499 | 432 | 15 | 9 |
| 11 | ermaozi/v2ray.txt | 210 | 139 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1073 | 214 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 101 | 26 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 44 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1357 | 606 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 235 | 19 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 230 | 11 | 0 | 0 |
| 18 | shabane/merged.txt | 780 | 94 | 0 | 0 |
| 19 | lanzm/list.b64 | 132 | 37 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 325 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 66 | 14 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 190 | 2 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 206 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 481 | 148 | 1 | 0 |
| 26 | cbusifabcap/Z.txt | 735 | 103 | 15 | 4 |
| 27 | wuqb2i4f/mix | 70 | 51 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1915 | 769 | 1 | 0 |
| 29 | peasoft/list_raw.txt | 172 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2233 | 812 | 3 | 1 |
| 31 | MustafaBaqer/mix-base64.txt | 1713 | 843 | 1 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 5224 | 1345 | 0 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 308 | 58 | 1 | 1 |
| 34 | SoliSpirit/sub2.txt | 7 | 0 | 0 | 0 |
| 35 | iboxz/mix.txt | 245 | 37 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7288 | 529 | 4 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 34 | 4 | 3 |
| 39 | itsyebekhe/mix | 255 | 71 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 3084 | 154 | 0 | 0 |
| 41 | ssrsub/v2ray | 11 | 1 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 38 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 131 | 50 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 5034 | 5 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 314 | 76 | 1 | 0 |
| 46 | lm705/all_alive.txt | 19 | 18 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2252 | 5 | 0 |
| 48 | sakha1370/all_valid_proxies.txt | 6476 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 104 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 26 | 6 | 0 | 0 |
| 51 | mheidari98/all | 11426 | 2469 | 19 | 6 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 22 | 16 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 17 | 1 | 0 | 0 |
| 54 | NiREvil/SSTime | 32 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 35 | 32 | 2 | 1 |
| 56 | wiki/hy2.txt | 1966 | 1443 | 14 | 3 |
| 57 | wiki/tuic.txt | 187 | 144 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 137 | 10 | 0 | 0 |
| 59 | anytls.txt | 7 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 0 | 0 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 441 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 263 | 198 | 0 | 0 |
| 66 | MustafaBaqer/tuic.txt | 38 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **68762** | **14839** | **122** | **40** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
