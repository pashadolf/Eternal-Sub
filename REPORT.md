# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46531050254
- **Date (UTC):** 2026-11-30 22:55
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12761 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12474 configs — **alive:** 575 (367 in allowed countries, 208 in other countries skipped)
- **Gemini-OK:** 244 of 367 (123 Gemini-blocked)
- **Quality rejects:** 102 (jitter=44, dl=25, up=19, ka=14) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **185** configs = **185** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 80 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 52 |
| NL 🇳🇱 | 37 |
| US 🇺🇸 | 26 |
| FI 🇫🇮 | 17 |
| SG 🇸🇬 | 14 |
| FR 🇫🇷 | 13 |
| GB 🇬🇧 | 7 |
| SE 🇸🇪 | 7 |
| CH 🇨🇭 | 7 |
| AU 🇦🇺 | 3 |
| TR 🇹🇷 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 105 |
| hysteria2 | 38 |
| vless (grpc/reality) | 23 |
| ss-2022 | 11 |
| vless (xhttp/reality) | 5 |
| anytls | 3 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 329 | 194 | 66 | 36 |
| 2 | miladtahanian/sub.txt | 374 | 313 | 8 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 126 | 57 | 8 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 51 | 15 | 2 | 0 |
| 5 | MahanKenway/vless.txt | 134 | 65 | 1 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 0 | 0 |
| 7 | iampedii/base64.txt | 99 | 35 | 11 | 6 |
| 8 | Au1rxx/v2ray-base64.txt | 1652 | 597 | 120 | 31 |
| 9 | 0xRadikal/configs.txt | 1062 | 196 | 68 | 31 |
| 10 | configs_base64.txt | 5926 | 593 | 18 | 5 |
| 11 | ermaozi/v2ray.txt | 309 | 193 | 3 | 1 |
| 12 | ninjastrikers/all.txt | 2309 | 360 | 9 | 4 |
| 13 | Farid-Karimi/mixed_iran.txt | 469 | 118 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 110 | 30 | 1 | 1 |
| 15 | MhdiTaheri/mix.txt | 344 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1477 | 511 | 1 | 1 |
| 17 | HakurouKen/public | 1 | 0 | 0 | 0 |
| 18 | sinavm/mix | 219 | 9 | 0 | 0 |
| 19 | mfuu/sub | 0 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 27 | 13 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 314 | 10 | 1 | 1 |
| 22 | Danialsamadi/AllConfigsSub.txt | 332 | 15 | 2 | 0 |
| 23 | Pawdroid/sub | 9 | 0 | 0 | 0 |
| 24 | Twiddllo/result.txt | 809 | 18 | 1 | 0 |
| 25 | shabane/merged.txt | 1570 | 57 | 1 | 1 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 0 | 0 | 0 |
| 28 | lanzm/list.b64 | 118 | 12 | 2 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 50 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 109 | 7 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 3 | 0 | 0 |
| 32 | Mahdi0024/proxies.txt | 75 | 0 | 0 | 0 |
| 33 | acymz/V2.txt | 278 | 37 | 0 | 0 |
| 34 | pourih/pfs_servers.txt | 329 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 557 | 139 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 167 | 30 | 7 | 3 |
| 37 | wuqb2i4f/mix | 228 | 41 | 0 | 0 |
| 38 | whoahaow/bypass-all.txt | 1032 | 574 | 83 | 46 |
| 39 | peasoft/list_raw.txt | 236 | 0 | 0 | 0 |
| 40 | chengaopan/list.txt | 233 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2056 | 1153 | 51 | 24 |
| 42 | MustafaBaqer/mix-base64.txt | 8210 | 1521 | 3 | 0 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7023 | 1465 | 2 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 815 | 28 | 0 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 5 | 0 | 0 |
| 46 | iboxz/mix.txt | 328 | 47 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5344 | 1046 | 17 | 7 |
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
| 61 | ssrsub/v2ray | 70 | 24 | 4 | 3 |
| 62 | snakem982/v2ray-2.txt | 56 | 20 | 1 | 1 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 1 | 0 |
| 64 | Surfboardv2ray/mixed | 6826 | 12 | 0 | 0 |
| 65 | MhdiTaheri/mixbase64 | 855 | 178 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 376 | 177 | 41 | 20 |
| 67 | crackbest/config.txt | 396 | 42 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 20 | 1 | 1 |
| 69 | Kolandone/vless.txt | 158 | 7 | 0 | 0 |
| 70 | nikita29a/1.txt | 4484 | 1243 | 3 | 1 |
| 71 | sakha1370/all_valid_proxies.txt | 4248 | 74 | 5 | 2 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 120 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 146 | 32 | 0 | 0 |
| 75 | mheidari98/all | 13300 | 2771 | 21 | 10 |
| 76 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5602 | 118 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5180 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3186 | 10 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2485 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 273 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 511 | 120 | 4 | 0 |
| 83 | shaoyouvip/base64.txt | 34 | 6 | 2 | 0 |
| 84 | zhuhaiuk/nodes.txt | 7 | 1 | 0 | 0 |
| 85 | NiREvil/SSTime | 84 | 11 | 5 | 0 |
| | **TOTAL** | **118301** | **15119** | **575** | **244** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
