# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/53146354775
- **Date (UTC):** 2027-01-01 13:46
- **Duration:** 6 min
- **Xray core:** v26.12.31
- **Sing-box core:** v1.14.13

## Funnel

- **No-fingerprint excluded:** 5944 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 14765 configs — **alive:** 136 (94 in allowed countries, 42 in other countries skipped)
- **Gemini-OK:** 54 of 94 (40 Gemini-blocked)
- **Quality rejects:** 30 (jitter=13, ka=9, dl=7, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 28 unique IPs, 23 cached — 27 clean, 0 API/rate-limit errors)
- **In sub:** **36** configs = **36** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 28 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Sing-box core | Xray core |
|---|---|---|
| US 🇺🇸 | 13 | 0 |
| FR 🇫🇷 | 5 | 0 |
| GB 🇬🇧 | 4 | 0 |
| DE 🇩🇪 | 4 | 0 |
| CA 🇨🇦 | 2 | 0 |
| AU 🇦🇺 | 2 | 0 |
| SG 🇸🇬 | 2 | 0 |
| FI 🇫🇮 | 2 | 0 |
| NL 🇳🇱 | 1 | 0 |
| CH 🇨🇭 | 1 | 0 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 22 |
| anytls | 12 |
| tuic | 2 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 385 | 351 | 14 | 7 |
| 2 | miladtahanian/sub.txt | 88 | 74 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 92 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 11 | 6 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 126 | 66 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 273 | 65 | 4 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 136 | 10 | 2 |
| 9 | 0xRadikal/configs.txt | 1679 | 352 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 3364 | 1105 | 10 | 4 |
| 11 | ermaozi/v2ray.txt | 230 | 148 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 1203 | 97 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 89 | 24 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 53 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1342 | 578 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 310 | 27 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 461 | 10 | 0 | 0 |
| 18 | shabane/merged.txt | 521 | 31 | 0 | 0 |
| 19 | lanzm/list.b64 | 845 | 36 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 325 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 60 | 11 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 205 | 4 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 385 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 501 | 152 | 1 | 1 |
| 26 | cbusifabcap/Z.txt | 943 | 178 | 21 | 14 |
| 27 | wuqb2i4f/mix | 70 | 47 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1278 | 231 | 3 | 1 |
| 29 | peasoft/list_raw.txt | 189 | 0 | 0 | 0 |
| 30 | Barabama/merged.txt | 2210 | 874 | 4 | 1 |
| 31 | MustafaBaqer/mix-base64.txt | 1713 | 865 | 1 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 4444 | 1275 | 1 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 273 | 58 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 39 | 13 | 0 | 0 |
| 35 | iboxz/mix.txt | 227 | 43 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 7224 | 545 | 2 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 53 | 3 | 3 |
| 39 | itsyebekhe/mix | 256 | 64 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 2752 | 131 | 0 | 0 |
| 41 | ssrsub/v2ray | 0 | 0 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 41 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 71 | 52 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4249 | 4 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 178 | 18 | 2 | 1 |
| 46 | lm705/all_alive.txt | 19 | 19 | 0 | 0 |
| 47 | nikita29a/1.txt | 6615 | 1965 | 15 | 3 |
| 48 | sakha1370/all_valid_proxies.txt | 6615 | 0 | 0 | 0 |
| 49 | Hidashimora/3.1.txt | 227 | 101 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 30 | 9 | 0 | 0 |
| 51 | mheidari98/all | 15075 | 4576 | 23 | 9 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 54 | 26 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 4 | 2 | 0 | 0 |
| 54 | NiREvil/SSTime | 27 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 34 | 30 | 0 | 0 |
| 56 | wiki/hy2.txt | 2137 | 1487 | 13 | 1 |
| 57 | wiki/tuic.txt | 188 | 144 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 172 | 32 | 1 | 1 |
| 59 | anytls.txt | 10 | 3 | 3 | 3 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 1 | 1 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 441 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 258 | 192 | 4 | 0 |
| 66 | MustafaBaqer/tuic.txt | 38 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **72277** | **16891** | **136** | **54** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
