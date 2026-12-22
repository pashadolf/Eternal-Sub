# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/51060177213
- **Date (UTC):** 2026-12-22 12:46
- **Duration:** 4 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.10

## Funnel

- **No-fingerprint excluded:** 15264 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 10780 configs — **alive:** 360 (236 in allowed countries, 124 in other countries skipped)
- **Gemini-OK:** 102 of 236 (134 Gemini-blocked)
- **Quality rejects:** 81 (jitter=34, dl=29, ka=13, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 78 unique IPs — 21 clean, 53 API/rate-limit errors)
- **In sub:** **68** configs = **68** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 86 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 19 |
| NL 🇳🇱 | 14 |
| DE 🇩🇪 | 13 |
| SG 🇸🇬 | 6 |
| FR 🇫🇷 | 5 |
| CH 🇨🇭 | 5 |
| FI 🇫🇮 | 5 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 42 |
| hysteria2 | 18 |
| vless (grpc/reality) | 5 |
| vmess (tcp/none) | 1 |
| naive | 1 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 971 | 138 | 38 | 18 |
| 2 | miladtahanian/sub.txt | 142 | 57 | 8 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 108 | 39 | 9 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 42 | 2 | 1 | 1 |
| 5 | MahanKenway/vless.txt | 103 | 43 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 80 | 1 | 0 |
| 7 | iampedii/base64.txt | 972 | 55 | 14 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 1668 | 102 | 10 | 3 |
| 9 | 0xRadikal/configs.txt | 2120 | 100 | 37 | 17 |
| 10 | 0xRadikal/configs_base64.txt | 8743 | 601 | 20 | 6 |
| 11 | ermaozi/v2ray.txt | 285 | 134 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 2212 | 127 | 4 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 182 | 26 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 181 | 87 | 10 | 3 |
| 15 | MhdiTaheri/mix.txt | 291 | 65 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1538 | 655 | 6 | 2 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 1102 | 7 | 2 | 1 |
| 18 | Danialsamadi/AllConfigsSub.txt | 728 | 4 | 0 | 0 |
| 19 | Pawdroid/sub | 10 | 1 | 0 | 0 |
| 20 | Twiddllo/result.txt | 1177 | 17 | 3 | 1 |
| 21 | shabane/merged.txt | 2036 | 31 | 4 | 1 |
| 22 | lanzm/list.b64 | 223 | 28 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 319 | 7 | 1 |
| 24 | lagzian/subscription-all.b64 | 53 | 9 | 1 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 734 | 208 | 0 | 0 |
| 27 | acymz/V2.txt | 248 | 1 | 0 | 0 |
| 28 | pourih/pfs_servers.txt | 971 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1773 | 156 | 1 | 1 |
| 30 | cbusifabcap/Z.txt | 1779 | 157 | 5 | 3 |
| 31 | wuqb2i4f/mix | 355 | 51 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 1168 | 255 | 28 | 9 |
| 33 | peasoft/list_raw.txt | 228 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 3745 | 1100 | 35 | 6 |
| 35 | MustafaBaqer/mix-base64.txt | 6801 | 1149 | 5 | 1 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6461 | 1299 | 6 | 3 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 615 | 69 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 34 | 2 | 0 | 0 |
| 39 | iboxz/mix.txt | 282 | 49 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 10882 | 643 | 29 | 5 |
| 41 | awesome-vpn/all | 21 | 1 | 0 | 0 |
| 42 | free18/v.txt | 4 | 0 | 0 | 0 |
| 43 | hamedcode/top100.txt | 72 | 0 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 16 | 6 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 163 | 17 | 0 | 0 |
| 46 | itsyebekhe/mix | 268 | 67 | 0 | 0 |
| 47 | ripaojiedian/sub | 26 | 10 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3851 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 62 | 11 | 5 | 0 |
| 51 | snakem982/v2ray-2.txt | 57 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 23 | 20 | 5 | 2 |
| 53 | Surfboardv2ray/mixed | 6231 | 5 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 153 | 61 | 20 | 1 |
| 55 | lm705/all_alive.txt | 89 | 13 | 0 | 0 |
| 56 | Kolandone/vless.txt | 58 | 3 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 1911 | 11 | 4 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 142 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 100 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 56 | 21 | 0 | 0 |
| 62 | mheidari98/all | 16161 | 2767 | 29 | 5 |
| 63 | Firmfox/subscription-1.txt | 79 | 0 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 220 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 55 | 45 | 0 | 0 |
| 66 | shaoyouvip/base64.txt | 42 | 5 | 2 | 0 |
| 67 | zhuhaiuk/nodes.txt | 6 | 2 | 0 | 0 |
| 68 | NiREvil/SSTime | 30 | 0 | 0 | 0 |
| | **TOTAL** | **100787** | **13090** | **360** | **102** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
