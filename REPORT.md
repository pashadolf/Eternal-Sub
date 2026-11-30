# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46529167853
- **Date (UTC):** 2026-11-30 22:45
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12730 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12851 configs — **alive:** 729 (493 in allowed countries, 236 in other countries skipped)
- **Gemini-OK:** 339 of 493 (154 Gemini-blocked)
- **Quality rejects:** 146 (jitter=59, dl=37, ka=26, up=24) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **253** configs = **253** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 94 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 77 |
| DE 🇩🇪 | 64 |
| US 🇺🇸 | 37 |
| FI 🇫🇮 | 20 |
| FR 🇫🇷 | 18 |
| SG 🇸🇬 | 12 |
| SE 🇸🇪 | 8 |
| CH 🇨🇭 | 7 |
| GB 🇬🇧 | 5 |
| TR 🇹🇷 | 3 |
| AU 🇦🇺 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 130 |
| vless (raw/reality) | 44 |
| hysteria2 | 39 |
| vless (grpc/reality) | 25 |
| ss-2022 | 8 |
| vless (xhttp/reality) | 6 |
| anytls | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 329 | 194 | 75 | 42 |
| 2 | miladtahanian/sub.txt | 374 | 313 | 8 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 126 | 57 | 10 | 6 |
| 4 | roosterkid/V2RAY_RAW.txt | 51 | 15 | 4 | 1 |
| 5 | MahanKenway/vless.txt | 134 | 65 | 1 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 0 | 0 |
| 7 | iampedii/base64.txt | 99 | 35 | 16 | 10 |
| 8 | Au1rxx/v2ray-base64.txt | 1652 | 597 | 142 | 46 |
| 9 | 0xRadikal/configs.txt | 1041 | 180 | 68 | 33 |
| 10 | configs_base64.txt | 6035 | 860 | 56 | 34 |
| 11 | ermaozi/v2ray.txt | 309 | 185 | 2 | 0 |
| 12 | ninjastrikers/all.txt | 2309 | 362 | 8 | 3 |
| 13 | Farid-Karimi/mixed_iran.txt | 469 | 122 | 2 | 1 |
| 14 | liketolivefree/sub.txt | 110 | 29 | 3 | 3 |
| 15 | MhdiTaheri/mix.txt | 344 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1477 | 510 | 1 | 1 |
| 17 | HakurouKen/public | 1 | 0 | 0 | 0 |
| 18 | sinavm/mix | 219 | 9 | 0 | 0 |
| 19 | mfuu/sub | 0 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 27 | 13 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 314 | 7 | 2 | 1 |
| 22 | Danialsamadi/AllConfigsSub.txt | 332 | 18 | 3 | 2 |
| 23 | Pawdroid/sub | 9 | 0 | 0 | 0 |
| 24 | Twiddllo/result.txt | 809 | 18 | 1 | 0 |
| 25 | shabane/merged.txt | 1570 | 58 | 1 | 1 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 0 | 0 | 0 |
| 28 | lanzm/list.b64 | 118 | 8 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 50 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 109 | 7 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 3 | 1 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 0 | 0 | 0 |
| 33 | acymz/V2.txt | 278 | 37 | 1 | 0 |
| 34 | pourih/pfs_servers.txt | 329 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 557 | 139 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 167 | 26 | 8 | 3 |
| 37 | wuqb2i4f/mix | 228 | 42 | 28 | 12 |
| 38 | whoahaow/bypass-all.txt | 1032 | 567 | 95 | 57 |
| 39 | peasoft/list_raw.txt | 236 | 0 | 0 | 0 |
| 40 | chengaopan/list.txt | 233 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2056 | 1119 | 57 | 24 |
| 42 | MustafaBaqer/mix-base64.txt | 7899 | 1396 | 0 | 0 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7023 | 1458 | 1 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 815 | 27 | 0 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 5 | 0 | 0 |
| 46 | iboxz/mix.txt | 328 | 47 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5344 | 1027 | 42 | 26 |
| 48 | awesome-vpn/all | 18 | 2 | 0 | 0 |
| 49 | free18/v.txt | 318 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 79 | 0 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 3 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 35 | 0 | 0 |
| 53 | itsyebekhe/mix | 270 | 65 | 0 | 0 |
| 54 | ripaojiedian/sub | 17 | 11 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12712 | 2 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5487 | 32 | 0 | 0 |
| 61 | ssrsub/v2ray | 70 | 24 | 8 | 3 |
| 62 | snakem982/v2ray-2.txt | 56 | 18 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 3 | 1 |
| 64 | Surfboardv2ray/mixed | 6826 | 12 | 0 | 0 |
| 65 | MhdiTaheri/mixbase64 | 855 | 178 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 376 | 171 | 54 | 18 |
| 67 | crackbest/config.txt | 396 | 42 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 18 | 0 | 0 |
| 69 | Kolandone/vless.txt | 158 | 7 | 0 | 0 |
| 70 | nikita29a/1.txt | 4484 | 1233 | 6 | 1 |
| 71 | sakha1370/all_valid_proxies.txt | 4248 | 59 | 4 | 2 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 118 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 84 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 146 | 32 | 1 | 1 |
| 75 | mheidari98/all | 13300 | 2731 | 8 | 3 |
| 76 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5602 | 121 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5180 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3186 | 10 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2485 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 273 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 511 | 119 | 2 | 0 |
| 83 | shaoyouvip/base64.txt | 34 | 6 | 2 | 0 |
| 84 | zhuhaiuk/nodes.txt | 7 | 1 | 0 | 0 |
| 85 | NiREvil/SSTime | 84 | 11 | 5 | 0 |
| | **TOTAL** | **118078** | **15091** | **729** | **339** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
