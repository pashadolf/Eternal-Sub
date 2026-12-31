# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/53042370948
- **Date (UTC):** 2026-12-31 21:43
- **Duration:** 5 min
- **Xray core:** v26.12.31
- **Sing-box core:** v1.14.13

## Funnel

- **No-fingerprint excluded:** 5330 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 14281 configs — **alive:** 154 (102 in allowed countries, 52 in other countries skipped)
- **Gemini-OK:** 54 of 102 (48 Gemini-blocked)
- **Quality rejects:** 12 (jitter=7, dl=4, up=1) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 3 configs excluded (checked 38 unique IPs, 28 cached — 36 clean, 0 API/rate-limit errors)
- **In sub:** **46** configs = **46** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 41 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Sing-box core | Xray core |
|---|---|---|
| US 🇺🇸 | 27 | 0 |
| NL 🇳🇱 | 5 | 0 |
| FR 🇫🇷 | 4 | 0 |
| DE 🇩🇪 | 2 | 0 |
| GB 🇬🇧 | 2 | 0 |
| SG 🇸🇬 | 2 | 0 |
| CH 🇨🇭 | 2 | 0 |
| FI 🇫🇮 | 1 | 0 |
| AU 🇦🇺 | 1 | 0 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 31 |
| anytls | 8 |
| tuic | 7 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 242 | 205 | 14 | 6 |
| 2 | miladtahanian/sub.txt | 117 | 91 | 0 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 156 | 86 | 0 | 0 |
| 4 | roosterkid/V2RAY_RAW.txt | 11 | 5 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 104 | 50 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 118 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 112 | 36 | 4 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 915 | 144 | 12 | 2 |
| 9 | 0xRadikal/configs.txt | 1606 | 302 | 0 | 0 |
| 10 | 0xRadikal/configs_base64.txt | 2751 | 728 | 15 | 10 |
| 11 | ermaozi/v2ray.txt | 212 | 143 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 1061 | 194 | 0 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 130 | 37 | 0 | 0 |
| 14 | liketolivefree/sub.txt | 88 | 42 | 0 | 0 |
| 15 | 10ium/merged_base64 | 1342 | 557 | 0 | 0 |
| 16 | 4n0nymou3/proxy_configs_tested.txt | 219 | 29 | 2 | 1 |
| 17 | Danialsamadi/AllConfigsSub.txt | 209 | 6 | 0 | 0 |
| 18 | shabane/merged.txt | 774 | 37 | 0 | 0 |
| 19 | lanzm/list.b64 | 106 | 21 | 0 | 0 |
| 20 | BlueKnightNet/BlueKnight.txt | 661 | 324 | 0 | 0 |
| 21 | lagzian/subscription-all.b64 | 57 | 10 | 0 | 0 |
| 22 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 23 | acymz/V2.txt | 179 | 2 | 0 | 0 |
| 24 | pourih/pfs_servers.txt | 242 | 0 | 0 | 0 |
| 25 | ShatakVPN/all.txt | 510 | 156 | 1 | 0 |
| 26 | cbusifabcap/Z.txt | 755 | 128 | 19 | 8 |
| 27 | wuqb2i4f/mix | 70 | 50 | 0 | 0 |
| 28 | whoahaow/bypass-all.txt | 1346 | 207 | 16 | 8 |
| 29 | peasoft/list_raw.txt | 168 | 7 | 0 | 0 |
| 30 | Barabama/merged.txt | 2256 | 952 | 2 | 1 |
| 31 | MustafaBaqer/mix-base64.txt | 1713 | 857 | 5 | 0 |
| 32 | barry-far/All_Configs_base64_Sub.txt | 5036 | 1307 | 0 | 0 |
| 33 | VPN-Subcription-Links/v2ray.config.txt | 278 | 6 | 0 | 0 |
| 34 | SoliSpirit/sub2.txt | 20 | 1 | 0 | 0 |
| 35 | iboxz/mix.txt | 228 | 44 | 0 | 0 |
| 36 | DukeMehdi/All-DukeMehdi-Configs.txt | 6992 | 437 | 2 | 0 |
| 37 | free18/v.txt | 4 | 0 | 0 | 0 |
| 38 | Q3dlaXpoaQ/cg1.txt | 135 | 45 | 4 | 3 |
| 39 | itsyebekhe/mix | 252 | 73 | 0 | 0 |
| 40 | Surfboardv2ray/converted.txt | 3002 | 0 | 0 | 0 |
| 41 | ssrsub/v2ray | 21 | 0 | 0 | 0 |
| 42 | snakem982/v2ray-2.txt | 38 | 0 | 0 | 0 |
| 43 | luxxuria/ping_tested.txt | 35 | 21 | 0 | 0 |
| 44 | Surfboardv2ray/mixed | 4847 | 4 | 0 | 0 |
| 45 | bobrinaw/working_configs.txt | 205 | 38 | 14 | 0 |
| 46 | lm705/all_alive.txt | 19 | 19 | 0 | 0 |
| 47 | nikita29a/1.txt | 6476 | 2401 | 4 | 0 |
| 48 | sakha1370/all_valid_proxies.txt | 6553 | 1000 | 8 | 2 |
| 49 | Hidashimora/3.1.txt | 227 | 102 | 0 | 0 |
| 50 | zieng2/vless_lite.txt | 21 | 6 | 0 | 0 |
| 51 | mheidari98/all | 13416 | 3721 | 20 | 9 |
| 52 | igareck/WHITE-CIDR-RU-all.txt | 48 | 22 | 0 | 0 |
| 53 | shaoyouvip/base64.txt | 9 | 5 | 0 | 0 |
| 54 | NiREvil/SSTime | 27 | 0 | 0 | 0 |
| 55 | wiki/anytls.txt | 34 | 31 | 2 | 1 |
| 56 | wiki/hy2.txt | 1978 | 1438 | 5 | 0 |
| 57 | wiki/tuic.txt | 187 | 144 | 0 | 0 |
| 58 | DaBao-Lee/base64 | 163 | 22 | 0 | 0 |
| 59 | anytls.txt | 6 | 0 | 0 | 0 |
| 60 | 10ium/anytls.txt | 24 | 21 | 0 | 0 |
| 61 | 10ium/anytls.txt | 2 | 2 | 0 | 0 |
| 62 | Mr-Meshky/anytls.txt | 3 | 3 | 0 | 0 |
| 63 | jagger235711/anytls.txt | 0 | 0 | 0 | 0 |
| 64 | MustafaBaqer/hy2.txt | 441 | 0 | 0 | 0 |
| 65 | morpheusadam/tuic.txt | 261 | 197 | 5 | 1 |
| 66 | MustafaBaqer/tuic.txt | 38 | 0 | 0 | 0 |
| 67 | kort0881/tuic.txt | 5 | 1 | 0 | 0 |
| | **TOTAL** | **69265** | **16600** | **154** | **54** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
