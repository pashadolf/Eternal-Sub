# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/48109445962
- **Date (UTC):** 2026-12-08 16:49
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.8

## Funnel

- **No-fingerprint excluded:** 10972 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11240 configs — **alive:** 439 (311 in allowed countries, 128 in other countries skipped)
- **Gemini-OK:** 191 of 311 (120 Gemini-blocked)
- **Quality rejects:** 116 (jitter=44, dl=33, ka=20, up=19) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **130** configs = **130** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 65 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 56 |
| US 🇺🇸 | 20 |
| NL 🇳🇱 | 12 |
| SG 🇸🇬 | 10 |
| FI 🇫🇮 | 7 |
| FR 🇫🇷 | 6 |
| TR 🇹🇷 | 6 |
| AU 🇦🇺 | 3 |
| CH 🇨🇭 | 3 |
| SE 🇸🇪 | 3 |
| NO 🇳🇴 | 2 |
| GB 🇬🇧 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 61 |
| hysteria2 | 26 |
| ss-2022 | 24 |
| vless (grpc/reality) | 8 |
| anytls | 5 |
| vless (xhttp/reality) | 4 |
| vless (raw/reality) | 2 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 116 | 51 | 22 | 11 |
| 2 | miladtahanian/sub.txt | 267 | 195 | 16 | 14 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 141 | 68 | 10 | 5 |
| 4 | roosterkid/V2RAY_RAW.txt | 28 | 11 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 125 | 61 | 6 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 78 | 36 | 7 | 4 |
| 8 | Au1rxx/v2ray-base64.txt | 1627 | 382 | 57 | 19 |
| 9 | 0xRadikal/configs.txt | 689 | 119 | 37 | 14 |
| 10 | configs_base64.txt | 6005 | 613 | 32 | 23 |
| 11 | ermaozi/v2ray.txt | 294 | 148 | 3 | 1 |
| 12 | ninjastrikers/all.txt | 2248 | 386 | 12 | 6 |
| 13 | Farid-Karimi/mixed_iran.txt | 838 | 256 | 4 | 3 |
| 14 | liketolivefree/sub.txt | 119 | 74 | 8 | 2 |
| 15 | MhdiTaheri/mix.txt | 329 | 63 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1462 | 573 | 4 | 2 |
| 17 | sinavm/mix | 126 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 293 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 304 | 3 | 0 | 0 |
| 20 | Pawdroid/sub | 7 | 2 | 2 | 1 |
| 21 | Twiddllo/result.txt | 908 | 50 | 5 | 4 |
| 22 | shabane/merged.txt | 2030 | 57 | 1 | 1 |
| 23 | lanzm/list.b64 | 81 | 9 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 91 | 0 | 0 |
| 25 | lagzian/subscription-all.b64 | 87 | 8 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 27 | Mahdi0024/proxies.txt | 114 | 2 | 0 | 0 |
| 28 | acymz/V2.txt | 280 | 54 | 3 | 0 |
| 29 | pourih/pfs_servers.txt | 116 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 573 | 149 | 3 | 1 |
| 31 | cbusifabcap/Z.txt | 38 | 13 | 1 | 1 |
| 32 | wuqb2i4f/mix | 301 | 64 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 231 | 130 | 24 | 12 |
| 34 | peasoft/list_raw.txt | 235 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 617 | 280 | 17 | 1 |
| 36 | MustafaBaqer/mix-base64.txt | 7068 | 1203 | 8 | 3 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7120 | 1476 | 4 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 761 | 87 | 1 | 0 |
| 39 | SoliSpirit/sub2.txt | 38 | 0 | 0 | 0 |
| 40 | iboxz/mix.txt | 308 | 44 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5365 | 1003 | 39 | 16 |
| 42 | awesome-vpn/all | 30 | 4 | 0 | 0 |
| 43 | free18/v.txt | 223 | 16 | 7 | 7 |
| 44 | hamedcode/top100.txt | 80 | 5 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 24 | 9 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 29 | 0 | 0 |
| 47 | itsyebekhe/mix | 272 | 62 | 0 | 0 |
| 48 | ripaojiedian/sub | 17 | 8 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 14 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3730 | 98 | 1 | 0 |
| 51 | ssrsub/v2ray | 74 | 19 | 6 | 0 |
| 52 | snakem982/v2ray-2.txt | 54 | 39 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 184 | 163 | 3 | 1 |
| 54 | Surfboardv2ray/mixed | 6826 | 14 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 194 | 66 | 14 | 4 |
| 56 | lm705/all_alive.txt | 114 | 70 | 3 | 0 |
| 57 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 58 | nikita29a/1.txt | 5264 | 2002 | 40 | 16 |
| 59 | sakha1370/all_valid_proxies.txt | 5264 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 132 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 91 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 114 | 35 | 0 | 0 |
| 63 | mheidari98/all | 14520 | 2734 | 37 | 16 |
| 64 | Firmfox/subscription-1.txt | 88 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 240 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 7 | 7 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 3 | 1 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 11 | 1 | 0 | 0 |
| 69 | NiREvil/SSTime | 88 | 0 | 0 | 0 |
| | **TOTAL** | **79839** | **13468** | **439** | **191** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
