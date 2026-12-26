# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/51942538014
- **Date (UTC):** 2026-12-26 11:47
- **Duration:** 5 min
- **Xray core:** v26.12.22
- **Sing-box core:** v1.14.11

## Funnel

- **No-fingerprint excluded:** 5012 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 3045 configs — **alive:** 126 (87 in allowed countries, 39 in other countries skipped)
- **Gemini-OK:** 46 of 87 (41 Gemini-blocked)
- **Quality rejects:** 10 (jitter=6, dl=3, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 2 configs excluded (checked 32 unique IPs, 24 cached — 29 clean, 0 API/rate-limit errors)
- **In sub:** **39** configs = **39** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 36 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 20 |
| NL 🇳🇱 | 5 |
| GB 🇬🇧 | 4 |
| SG 🇸🇬 | 4 |
| FR 🇫🇷 | 2 |
| CH 🇨🇭 | 2 |
| DE 🇩🇪 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 25 |
| anytls | 14 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 201 | 155 | 19 | 9 |
| 2 | miladtahanian/sub.txt | 91 | 67 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 157 | 99 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 11 | 4 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 113 | 50 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 686 | 94 | 10 | 6 |
| 8 | Au1rxx/v2ray-base64.txt | 781 | 137 | 9 | 1 |
| 9 | 0xRadikal/configs.txt | 1520 | 238 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2318 | 429 | 2 | 0 |
| 11 | ermaozi/v2ray.txt | 156 | 103 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1218 | 236 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 94 | 14 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 37 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1151 | 557 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 168 | 16 | 0 | 0 |
| 17 | Danialsamadi/AllConfigsSub.txt | 162 | 10 | 0 | 0 |
| 18 | Twiddllo/result.txt | 174 | 15 | 0 | 0 |
| 19 | shabane/merged.txt | 1629 | 80 | 0 | 0 |
| 20 | lanzm/list.b64 | 125 | 32 | 0 | 0 |
| 21 | BlueKnightNet/BlueKnight.txt | 661 | 317 | 0 | 0 |
| 22 | lagzian/subscription-all.b64 | 64 | 12 | 0 | 0 |
| 23 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 24 | acymz/V2.txt | 193 | 46 | 0 | 0 |
| 25 | pourih/pfs_servers.txt | 201 | 0 | 0 | 0 |
| 26 | ShatakVPN/all.txt | 448 | 151 | 0 | 0 |
| 27 | cbusifabcap/Z.txt | 1010 | 309 | 25 | 14 |
| 28 | wuqb2i4f/mix | 70 | 43 | 0 | 0 |
| 29 | whoahaow/bypass-all.txt | 1495 | 194 | 1 | 1 |
| 30 | peasoft/list_raw.txt | 171 | 0 | 0 | 0 |
| 31 | Barabama/merged.txt | 1907 | 640 | 7 | 3 |
| 32 | MustafaBaqer/mix-base64.txt | 1609 | 865 | 1 | 0 |
| 33 | barry-far/All_Configs_base64_Sub.txt | 5001 | 1233 | 0 | 0 |
| 34 | VPN-Subcription-Links/v2ray.config.txt | 251 | 37 | 0 | 0 |
| 35 | SoliSpirit/sub2.txt | 29 | 0 | 0 | 0 |
| 36 | iboxz/mix.txt | 240 | 46 | 0 | 0 |
| 37 | DukeMehdi/All-DukeMehdi-Configs.txt | 7221 | 607 | 2 | 0 |
| 38 | free18/v.txt | 4 | 0 | 0 | 0 |
| 39 | Q3dlaXpoaQ/cg1.txt | 84 | 27 | 0 | 0 |
| 40 | itsyebekhe/mix | 253 | 69 | 0 | 0 |
| 41 | Surfboardv2ray/converted.txt | 2915 | 0 | 0 | 0 |
| 42 | ssrsub/v2ray | 17 | 2 | 0 | 0 |
| 43 | snakem982/v2ray-2.txt | 20 | 0 | 0 | 0 |
| 44 | luxxuria/ping_tested.txt | 25 | 7 | 0 | 0 |
| 45 | Surfboardv2ray/mixed | 4798 | 8 | 1 | 1 |
| 46 | bobrinaw/working_configs.txt | 160 | 22 | 0 | 0 |
| 47 | lm705/all_alive.txt | 1 | 0 | 0 | 0 |
| 48 | nikita29a/1.txt | 5300 | 1651 | 8 | 1 |
| 49 | sakha1370/all_valid_proxies.txt | 5300 | 0 | 0 | 0 |
| 50 | Hidashimora/3.1.txt | 227 | 105 | 0 | 0 |
| 51 | zieng2/vless_lite.txt | 21 | 6 | 0 | 0 |
| 52 | mheidari98/all | 11615 | 2733 | 22 | 7 |
| 53 | igareck/WHITE-CIDR-RU-all.txt | 5 | 0 | 0 | 0 |
| 54 | shaoyouvip/base64.txt | 3 | 0 | 0 | 0 |
| 55 | NiREvil/SSTime | 25 | 0 | 0 | 0 |
| 56 | wiki/anytls.txt | 30 | 27 | 3 | 1 |
| 57 | wiki/hy2.txt | 2067 | 1720 | 12 | 1 |
| 58 | wiki/tuic.txt | 176 | 166 | 1 | 0 |
| 59 | DaBao-Lee/base64 | 357 | 12 | 0 | 0 |
| 60 | anytls.txt | 15 | 2 | 2 | 1 |
| 61 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 62 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 63 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 64 | jagger235711/anytls.txt | 2 | 2 | 0 | 0 |
| 65 | MustafaBaqer/hy2.txt | 525 | 0 | 0 | 0 |
| 66 | morpheusadam/tuic.txt | 264 | 193 | 0 | 0 |
| 67 | MustafaBaqer/tuic.txt | 42 | 0 | 0 | 0 |
| 68 | kort0881/tuic.txt | 5 | 2 | 1 | 0 |
| | **TOTAL** | **65821** | **13736** | **126** | **46** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
