# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/48645048293
- **Date (UTC):** 2026-12-10 20:59
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.8

## Funnel

- **No-fingerprint excluded:** 11035 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11995 configs — **alive:** 449 (323 in allowed countries, 126 in other countries skipped)
- **Gemini-OK:** 190 of 323 (133 Gemini-blocked)
- **Quality rejects:** 86 (dl=31, jitter=26, ka=21, up=8) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **154** configs = **154** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 83 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 48 |
| US 🇺🇸 | 36 |
| NL 🇳🇱 | 22 |
| FI 🇫🇮 | 13 |
| SG 🇸🇬 | 11 |
| GB 🇬🇧 | 8 |
| TR 🇹🇷 | 6 |
| FR 🇫🇷 | 5 |
| SE 🇸🇪 | 3 |
| AU 🇦🇺 | 1 |
| CH 🇨🇭 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 63 |
| hysteria2 | 43 |
| anytls | 18 |
| ss-2022 | 15 |
| vless (grpc/reality) | 9 |
| vless (xhttp/reality) | 6 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 126 | 83 | 41 | 20 |
| 2 | miladtahanian/sub.txt | 800 | 759 | 5 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 146 | 67 | 8 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 4 | 1 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 142 | 68 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 1 | 0 |
| 7 | iampedii/base64.txt | 70 | 31 | 4 | 1 |
| 8 | Au1rxx/v2ray-base64.txt | 1594 | 438 | 60 | 32 |
| 9 | 0xRadikal/configs.txt | 695 | 93 | 22 | 10 |
| 10 | configs_base64.txt | 6046 | 591 | 10 | 5 |
| 11 | ermaozi/v2ray.txt | 59 | 59 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2363 | 366 | 21 | 4 |
| 13 | Farid-Karimi/mixed_iran.txt | 923 | 223 | 6 | 3 |
| 14 | liketolivefree/sub.txt | 65 | 43 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 308 | 59 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1642 | 671 | 3 | 1 |
| 17 | sinavm/mix | 119 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 219 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 272 | 2 | 0 | 0 |
| 20 | Pawdroid/sub | 3 | 0 | 0 | 0 |
| 21 | Twiddllo/result.txt | 860 | 52 | 4 | 4 |
| 22 | shabane/merged.txt | 1711 | 33 | 1 | 0 |
| 23 | lanzm/list.b64 | 100 | 6 | 2 | 1 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 92 | 4 | 1 |
| 25 | lagzian/subscription-all.b64 | 93 | 15 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 1 | 0 |
| 27 | Mahdi0024/proxies.txt | 25 | 2 | 0 | 0 |
| 28 | acymz/V2.txt | 317 | 192 | 7 | 6 |
| 29 | pourih/pfs_servers.txt | 126 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 520 | 146 | 2 | 0 |
| 31 | cbusifabcap/Z.txt | 37 | 0 | 0 | 0 |
| 32 | wuqb2i4f/mix | 276 | 39 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 230 | 130 | 15 | 6 |
| 34 | peasoft/list_raw.txt | 239 | 65 | 0 | 0 |
| 35 | Barabama/merged.txt | 1140 | 550 | 34 | 15 |
| 36 | MustafaBaqer/mix-base64.txt | 6899 | 1250 | 7 | 1 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7053 | 1446 | 1 | 0 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 601 | 136 | 2 | 1 |
| 39 | SoliSpirit/sub2.txt | 43 | 1 | 0 | 0 |
| 40 | iboxz/mix.txt | 315 | 46 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5571 | 1146 | 60 | 18 |
| 42 | awesome-vpn/all | 11 | 2 | 0 | 0 |
| 43 | free18/v.txt | 291 | 3 | 2 | 1 |
| 44 | hamedcode/top100.txt | 78 | 2 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 18 | 1 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 33 | 0 | 0 |
| 47 | itsyebekhe/mix | 273 | 63 | 0 | 0 |
| 48 | ripaojiedian/sub | 19 | 10 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3741 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 74 | 22 | 10 | 6 |
| 52 | snakem982/v2ray-2.txt | 60 | 4 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 57 | 51 | 8 | 4 |
| 54 | Surfboardv2ray/mixed | 6761 | 17 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 217 | 94 | 32 | 14 |
| 56 | lm705/all_alive.txt | 37 | 28 | 1 | 1 |
| 57 | Kolandone/vless.txt | 154 | 15 | 0 | 0 |
| 58 | nikita29a/1.txt | 5270 | 1983 | 26 | 8 |
| 59 | sakha1370/all_valid_proxies.txt | 5166 | 47 | 7 | 4 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 118 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 94 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 94 | 25 | 0 | 0 |
| 63 | mheidari98/all | 14760 | 2641 | 41 | 17 |
| 64 | Firmfox/subscription-1.txt | 87 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 248 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 65 | 46 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 5 | 1 | 0 | 0 |
| 69 | NiREvil/SSTime | 124 | 0 | 0 | 0 |
| | **TOTAL** | **80419** | **14305** | **449** | **190** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
