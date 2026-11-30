# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46467395705
- **Date (UTC):** 2026-11-30 17:02
- **Duration:** 7 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12695 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13169 configs — **alive:** 832 (488 in allowed countries, 344 in other countries skipped)
- **Gemini-OK:** 328 of 488 (160 Gemini-blocked)
- **Quality rejects:** 183 (ka=69, jitter=55, dl=45, up=14) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 3 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **226** configs = **226** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 76 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 56 |
| DE 🇩🇪 | 53 |
| US 🇺🇸 | 48 |
| FR 🇫🇷 | 22 |
| SG 🇸🇬 | 14 |
| CH 🇨🇭 | 10 |
| FI 🇫🇮 | 10 |
| AU 🇦🇺 | 7 |
| SE 🇸🇪 | 3 |
| TR 🇹🇷 | 2 |
| GB 🇬🇧 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 96 |
| hysteria2 | 71 |
| vless (raw/reality) | 31 |
| ss-2022 | 11 |
| vless (grpc/reality) | 10 |
| vless (xhttp/reality) | 5 |
| anytls | 2 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 329 | 194 | 71 | 39 |
| 2 | miladtahanian/sub.txt | 374 | 313 | 7 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 126 | 57 | 11 | 6 |
| 4 | roosterkid/V2RAY_RAW.txt | 40 | 14 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 153 | 71 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 0 | 0 |
| 7 | iampedii/base64.txt | 106 | 32 | 13 | 8 |
| 8 | Au1rxx/v2ray-base64.txt | 1728 | 741 | 173 | 54 |
| 9 | 0xRadikal/configs.txt | 778 | 81 | 26 | 14 |
| 10 | configs_base64.txt | 6027 | 781 | 115 | 51 |
| 11 | ermaozi/v2ray.txt | 309 | 182 | 6 | 1 |
| 12 | ninjastrikers/all.txt | 2282 | 386 | 10 | 6 |
| 13 | Farid-Karimi/mixed_iran.txt | 470 | 128 | 2 | 1 |
| 14 | liketolivefree/sub.txt | 110 | 35 | 4 | 4 |
| 15 | MhdiTaheri/mix.txt | 344 | 75 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1491 | 592 | 4 | 3 |
| 17 | HakurouKen/public | 1 | 0 | 0 | 0 |
| 18 | sinavm/mix | 219 | 9 | 0 | 0 |
| 19 | mfuu/sub | 0 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 14 | 10 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 284 | 0 | 0 | 0 |
| 22 | Danialsamadi/AllConfigsSub.txt | 347 | 6 | 1 | 0 |
| 23 | Pawdroid/sub | 5 | 3 | 0 | 0 |
| 24 | Twiddllo/result.txt | 764 | 46 | 5 | 1 |
| 25 | shabane/merged.txt | 1570 | 58 | 3 | 1 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 69 | 3 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 50 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 112 | 7 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 1 | 0 | 0 |
| 33 | acymz/V2.txt | 290 | 7 | 1 | 1 |
| 34 | pourih/pfs_servers.txt | 329 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 557 | 137 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 201 | 46 | 16 | 8 |
| 37 | wuqb2i4f/mix | 228 | 39 | 22 | 10 |
| 38 | whoahaow/bypass-all.txt | 870 | 461 | 43 | 16 |
| 39 | peasoft/list_raw.txt | 236 | 26 | 0 | 0 |
| 40 | chengaopan/list.txt | 233 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2056 | 1120 | 98 | 15 |
| 42 | MustafaBaqer/mix-base64.txt | 7207 | 1431 | 8 | 2 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7022 | 1454 | 2 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 822 | 66 | 0 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 46 | iboxz/mix.txt | 328 | 54 | 1 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5344 | 1034 | 47 | 26 |
| 48 | awesome-vpn/all | 18 | 2 | 0 | 0 |
| 49 | free18/v.txt | 318 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 74 | 1 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 2 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 35 | 1 | 1 |
| 53 | itsyebekhe/mix | 281 | 68 | 0 | 0 |
| 54 | ripaojiedian/sub | 17 | 11 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12712 | 2 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5487 | 31 | 0 | 0 |
| 61 | ssrsub/v2ray | 70 | 21 | 8 | 2 |
| 62 | snakem982/v2ray-2.txt | 56 | 16 | 1 | 1 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 4 | 2 |
| 64 | Surfboardv2ray/mixed | 6826 | 12 | 1 | 1 |
| 65 | MhdiTaheri/mixbase64 | 855 | 182 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 202 | 95 | 33 | 19 |
| 67 | crackbest/config.txt | 396 | 45 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 19 | 2 | 1 |
| 69 | Kolandone/vless.txt | 94 | 0 | 0 | 0 |
| 70 | nikita29a/1.txt | 4484 | 1214 | 33 | 6 |
| 71 | sakha1370/all_valid_proxies.txt | 4248 | 58 | 5 | 3 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 121 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 127 | 22 | 1 | 1 |
| 75 | mheidari98/all | 13300 | 2640 | 47 | 21 |
| 76 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5602 | 121 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5142 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3201 | 9 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2485 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 273 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 905 | 350 | 3 | 0 |
| 83 | shaoyouvip/base64.txt | 0 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 7 | 1 | 0 | 0 |
| 85 | NiREvil/SSTime | 77 | 0 | 0 | 0 |
| | **TOTAL** | **117039** | **15197** | **832** | **328** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
