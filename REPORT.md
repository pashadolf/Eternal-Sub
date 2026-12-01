# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46763984470
- **Date (UTC):** 2026-12-01 22:56
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 13191 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12856 configs — **alive:** 1078 (756 in allowed countries, 322 in other countries skipped)
- **Gemini-OK:** 366 of 756 (390 Gemini-blocked)
- **Quality rejects:** 136 (dl=90, jitter=29, up=11, ka=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **288** configs = **288** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 332 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| SG 🇸🇬 | 115 |
| NL 🇳🇱 | 43 |
| US 🇺🇸 | 42 |
| DE 🇩🇪 | 40 |
| FI 🇫🇮 | 15 |
| FR 🇫🇷 | 14 |
| CH 🇨🇭 | 6 |
| GB 🇬🇧 | 4 |
| AU 🇦🇺 | 4 |
| SE 🇸🇪 | 3 |
| TR 🇹🇷 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| hysteria2 | 127 |
| vless (tcp/reality) | 110 |
| vless (grpc/reality) | 25 |
| vless (xhttp/reality) | 15 |
| ss-2022 | 8 |
| vmess (ws/none) | 1 |
| vless (splithttp/reality) | 1 |
| anytls | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 175 | 93 | 43 | 19 |
| 2 | miladtahanian/sub.txt | 177 | 137 | 5 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 147 | 74 | 12 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 23 | 14 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 146 | 66 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 0 | 0 |
| 7 | iampedii/base64.txt | 118 | 33 | 8 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1727 | 700 | 194 | 80 |
| 9 | 0xRadikal/configs.txt | 1261 | 311 | 90 | 31 |
| 10 | configs_base64.txt | 6281 | 730 | 57 | 30 |
| 11 | ermaozi/v2ray.txt | 338 | 196 | 11 | 6 |
| 12 | ninjastrikers/all.txt | 2377 | 343 | 17 | 5 |
| 13 | Farid-Karimi/mixed_iran.txt | 588 | 167 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 272 | 158 | 13 | 9 |
| 15 | MhdiTaheri/mix.txt | 358 | 70 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1477 | 547 | 80 | 3 |
| 17 | HakurouKen/public | 5 | 0 | 0 | 0 |
| 18 | sinavm/mix | 187 | 1 | 0 | 0 |
| 19 | mfuu/sub | 29 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 10 | 5 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 322 | 4 | 0 | 0 |
| 22 | Danialsamadi/AllConfigsSub.txt | 513 | 13 | 1 | 0 |
| 23 | Pawdroid/sub | 8 | 1 | 0 | 0 |
| 24 | Twiddllo/result.txt | 924 | 77 | 6 | 1 |
| 25 | shabane/merged.txt | 1742 | 32 | 2 | 2 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 114 | 27 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 169 | 40 | 6 | 3 |
| 30 | lagzian/subscription-all.b64 | 99 | 17 | 1 | 1 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 1 | 0 |
| 32 | Mahdi0024/proxies.txt | 22 | 3 | 1 | 0 |
| 33 | acymz/V2.txt | 307 | 9 | 1 | 1 |
| 34 | pourih/pfs_servers.txt | 175 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 542 | 140 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 120 | 36 | 10 | 3 |
| 37 | wuqb2i4f/mix | 386 | 148 | 10 | 7 |
| 38 | whoahaow/bypass-all.txt | 1192 | 624 | 106 | 53 |
| 39 | peasoft/list_raw.txt | 269 | 0 | 0 | 0 |
| 40 | chengaopan/list.txt | 269 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 1075 | 454 | 25 | 7 |
| 42 | MustafaBaqer/mix-base64.txt | 8138 | 1520 | 4 | 1 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6928 | 1452 | 1 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 830 | 49 | 1 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 5 | 0 | 0 |
| 46 | iboxz/mix.txt | 321 | 47 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 8184 | 2112 | 134 | 17 |
| 48 | awesome-vpn/all | 24 | 2 | 0 | 0 |
| 49 | free18/v.txt | 295 | 1 | 1 | 0 |
| 50 | hamedcode/top100.txt | 81 | 1 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 2 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 38 | 0 | 0 |
| 53 | itsyebekhe/mix | 277 | 63 | 0 | 0 |
| 54 | ripaojiedian/sub | 18 | 12 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4287 | 80 | 1 | 1 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12703 | 1 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5573 | 35 | 0 | 0 |
| 61 | ssrsub/v2ray | 71 | 21 | 8 | 1 |
| 62 | snakem982/v2ray-2.txt | 56 | 20 | 1 | 0 |
| 63 | luxxuria/ping_tested.txt | 75 | 52 | 0 | 0 |
| 64 | Surfboardv2ray/mixed | 6730 | 20 | 2 | 0 |
| 65 | MhdiTaheri/mixbase64 | 872 | 176 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 288 | 127 | 34 | 14 |
| 67 | crackbest/config.txt | 396 | 43 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 22 | 0 | 0 |
| 69 | Kolandone/vless.txt | 83 | 18 | 0 | 0 |
| 70 | nikita29a/1.txt | 4230 | 1142 | 56 | 36 |
| 71 | sakha1370/all_valid_proxies.txt | 4230 | 0 | 0 | 0 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 123 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 81 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 140 | 14 | 0 | 0 |
| 75 | mheidari98/all | 14518 | 2949 | 125 | 24 |
| 76 | Firmfox/subscription-1.txt | 84 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5269 | 141 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5214 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3201 | 7 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2482 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 275 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 532 | 180 | 3 | 0 |
| 83 | shaoyouvip/base64.txt | 49 | 30 | 1 | 0 |
| 84 | zhuhaiuk/nodes.txt | 8 | 0 | 0 | 0 |
| 85 | NiREvil/SSTime | 44 | 0 | 0 | 0 |
| | **TOTAL** | **121925** | **16097** | **1078** | **366** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
