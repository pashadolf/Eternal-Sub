# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46519562682
- **Date (UTC):** 2026-11-30 21:52
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12662 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12695 configs — **alive:** 737 (485 in allowed countries, 252 in other countries skipped)
- **Gemini-OK:** 322 of 485 (163 Gemini-blocked)
- **Quality rejects:** 172 (jitter=74, ka=47, dl=32, up=19) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **226** configs = **226** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 87 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 58 |
| DE 🇩🇪 | 57 |
| US 🇺🇸 | 37 |
| FI 🇫🇮 | 20 |
| FR 🇫🇷 | 14 |
| SG 🇸🇬 | 13 |
| CH 🇨🇭 | 9 |
| SE 🇸🇪 | 6 |
| GB 🇬🇧 | 5 |
| AU 🇦🇺 | 4 |
| TR 🇹🇷 | 3 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 112 |
| vless (raw/reality) | 38 |
| hysteria2 | 36 |
| vless (grpc/reality) | 26 |
| ss-2022 | 8 |
| vless (xhttp/reality) | 5 |
| anytls | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 329 | 194 | 74 | 40 |
| 2 | miladtahanian/sub.txt | 374 | 313 | 8 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 126 | 57 | 10 | 5 |
| 4 | roosterkid/V2RAY_RAW.txt | 56 | 19 | 3 | 1 |
| 5 | MahanKenway/vless.txt | 134 | 65 | 1 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 0 | 0 |
| 7 | iampedii/base64.txt | 99 | 34 | 15 | 8 |
| 8 | Au1rxx/v2ray-base64.txt | 1673 | 580 | 133 | 44 |
| 9 | 0xRadikal/configs.txt | 924 | 160 | 54 | 25 |
| 10 | configs_base64.txt | 5926 | 588 | 18 | 5 |
| 11 | ermaozi/v2ray.txt | 309 | 194 | 4 | 3 |
| 12 | ninjastrikers/all.txt | 2309 | 366 | 13 | 5 |
| 13 | Farid-Karimi/mixed_iran.txt | 469 | 123 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 110 | 30 | 2 | 2 |
| 15 | MhdiTaheri/mix.txt | 344 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1477 | 512 | 3 | 1 |
| 17 | HakurouKen/public | 1 | 0 | 0 | 0 |
| 18 | sinavm/mix | 219 | 9 | 0 | 0 |
| 19 | mfuu/sub | 0 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 27 | 13 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 274 | 2 | 1 | 1 |
| 22 | Danialsamadi/AllConfigsSub.txt | 332 | 27 | 8 | 3 |
| 23 | Pawdroid/sub | 9 | 2 | 0 | 0 |
| 24 | Twiddllo/result.txt | 809 | 21 | 2 | 0 |
| 25 | shabane/merged.txt | 1570 | 55 | 1 | 1 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 0 | 0 | 0 |
| 28 | lanzm/list.b64 | 85 | 4 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 50 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 109 | 6 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 3 | 1 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 1 | 0 | 0 |
| 33 | acymz/V2.txt | 278 | 36 | 1 | 0 |
| 34 | pourih/pfs_servers.txt | 329 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 557 | 139 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 221 | 48 | 10 | 8 |
| 37 | wuqb2i4f/mix | 228 | 40 | 28 | 11 |
| 38 | whoahaow/bypass-all.txt | 1032 | 578 | 118 | 65 |
| 39 | peasoft/list_raw.txt | 236 | 0 | 0 | 0 |
| 40 | chengaopan/list.txt | 233 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2056 | 1151 | 65 | 26 |
| 42 | MustafaBaqer/mix-base64.txt | 7362 | 1348 | 6 | 0 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7023 | 1459 | 1 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 815 | 28 | 0 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 46 | iboxz/mix.txt | 328 | 47 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5344 | 1045 | 48 | 29 |
| 48 | awesome-vpn/all | 18 | 2 | 0 | 0 |
| 49 | free18/v.txt | 318 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 79 | 0 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 3 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 34 | 0 | 0 |
| 53 | itsyebekhe/mix | 270 | 65 | 0 | 0 |
| 54 | ripaojiedian/sub | 17 | 11 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12712 | 2 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5487 | 32 | 0 | 0 |
| 61 | ssrsub/v2ray | 70 | 23 | 8 | 2 |
| 62 | snakem982/v2ray-2.txt | 56 | 21 | 1 | 1 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 3 | 1 |
| 64 | Surfboardv2ray/mixed | 6826 | 12 | 0 | 0 |
| 65 | MhdiTaheri/mixbase64 | 855 | 178 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 314 | 141 | 53 | 16 |
| 67 | crackbest/config.txt | 396 | 41 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 20 | 1 | 1 |
| 69 | Kolandone/vless.txt | 158 | 7 | 0 | 0 |
| 70 | nikita29a/1.txt | 4484 | 1236 | 7 | 1 |
| 71 | sakha1370/all_valid_proxies.txt | 4248 | 76 | 5 | 2 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 119 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 145 | 28 | 0 | 0 |
| 75 | mheidari98/all | 13300 | 2765 | 17 | 9 |
| 76 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5602 | 118 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5176 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3186 | 10 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2485 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 273 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 511 | 124 | 5 | 1 |
| 83 | shaoyouvip/base64.txt | 34 | 6 | 2 | 0 |
| 84 | zhuhaiuk/nodes.txt | 7 | 1 | 0 | 0 |
| 85 | NiREvil/SSTime | 84 | 12 | 5 | 0 |
| | **TOTAL** | **117255** | **14866** | **737** | **322** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
