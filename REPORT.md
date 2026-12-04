# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47277629523
- **Date (UTC):** 2026-12-04 06:03
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 12745 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12419 configs — **alive:** 678 (456 in allowed countries, 222 in other countries skipped)
- **Gemini-OK:** 202 of 456 (254 Gemini-blocked)
- **Quality rejects:** 99 (jitter=58, dl=22, ka=12, up=7) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **164** configs = **164** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 193 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 45 |
| SG 🇸🇬 | 35 |
| NL 🇳🇱 | 29 |
| US 🇺🇸 | 21 |
| FI 🇫🇮 | 15 |
| FR 🇫🇷 | 11 |
| GB 🇬🇧 | 3 |
| AU 🇦🇺 | 2 |
| CH 🇨🇭 | 1 |
| TR 🇹🇷 | 1 |
| SE 🇸🇪 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 76 |
| hysteria2 | 53 |
| ss-2022 | 14 |
| vless (grpc/reality) | 13 |
| vless (xhttp/reality) | 5 |
| tuic | 1 |
| vless (raw/reality) | 1 |
| vless (splithttp/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 191 | 130 | 33 | 12 |
| 2 | miladtahanian/sub.txt | 198 | 151 | 8 | 5 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 124 | 72 | 2 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 45 | 11 | 2 | 0 |
| 5 | MahanKenway/vless.txt | 143 | 72 | 4 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 76 | 0 | 0 |
| 7 | iampedii/base64.txt | 164 | 77 | 12 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1563 | 489 | 89 | 18 |
| 9 | 0xRadikal/configs.txt | 870 | 123 | 37 | 12 |
| 10 | configs_base64.txt | 6165 | 980 | 78 | 19 |
| 11 | ermaozi/v2ray.txt | 320 | 239 | 4 | 2 |
| 12 | ninjastrikers/all.txt | 2378 | 359 | 11 | 3 |
| 13 | Farid-Karimi/mixed_iran.txt | 475 | 114 | 1 | 0 |
| 14 | liketolivefree/sub.txt | 222 | 109 | 4 | 0 |
| 15 | MhdiTaheri/mix.txt | 338 | 57 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1336 | 477 | 22 | 2 |
| 17 | HakurouKen/public | 5 | 0 | 0 | 0 |
| 18 | sinavm/mix | 129 | 2 | 0 | 0 |
| 19 | mfuu/sub | 28 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 13 | 11 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 567 | 3 | 0 | 0 |
| 22 | Danialsamadi/AllConfigsSub.txt | 263 | 8 | 0 | 0 |
| 23 | Pawdroid/sub | 6 | 0 | 0 | 0 |
| 24 | Twiddllo/result.txt | 751 | 36 | 1 | 0 |
| 25 | shabane/merged.txt | 1742 | 112 | 6 | 5 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 77 | 5 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 246 | 73 | 9 | 4 |
| 30 | lagzian/subscription-all.b64 | 105 | 13 | 1 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 3 | 1 | 0 |
| 32 | Mahdi0024/proxies.txt | 581 | 164 | 2 | 2 |
| 33 | acymz/V2.txt | 286 | 8 | 1 | 0 |
| 34 | pourih/pfs_servers.txt | 191 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 820 | 324 | 26 | 1 |
| 36 | cbusifabcap/Z.txt | 76 | 43 | 2 | 2 |
| 37 | wuqb2i4f/mix | 272 | 59 | 0 | 0 |
| 38 | whoahaow/bypass-all.txt | 679 | 406 | 31 | 19 |
| 39 | peasoft/list_raw.txt | 248 | 47 | 1 | 1 |
| 40 | chengaopan/list.txt | 228 | 26 | 0 | 0 |
| 41 | Barabama/merged.txt | 515 | 182 | 7 | 1 |
| 42 | MustafaBaqer/mix-base64.txt | 7009 | 1201 | 3 | 1 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6899 | 1492 | 1 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 853 | 74 | 3 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 4 | 0 | 0 |
| 46 | iboxz/mix.txt | 316 | 44 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 6811 | 1822 | 68 | 13 |
| 48 | awesome-vpn/all | 16 | 0 | 0 | 0 |
| 49 | free18/v.txt | 383 | 151 | 11 | 6 |
| 50 | hamedcode/top100.txt | 76 | 2 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 20 | 2 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 40 | 1 | 0 |
| 53 | itsyebekhe/mix | 273 | 61 | 0 | 0 |
| 54 | ripaojiedian/sub | 18 | 12 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 14 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4092 | 87 | 9 | 6 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12623 | 3 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5561 | 78 | 0 | 0 |
| 61 | ssrsub/v2ray | 77 | 30 | 7 | 0 |
| 62 | snakem982/v2ray-2.txt | 49 | 17 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 258 | 187 | 0 | 0 |
| 64 | Surfboardv2ray/mixed | 6660 | 135 | 5 | 5 |
| 65 | MhdiTaheri/mixbase64 | 871 | 196 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 301 | 135 | 30 | 15 |
| 67 | crackbest/config.txt | 396 | 61 | 0 | 0 |
| 68 | lm705/all_alive.txt | 160 | 98 | 2 | 0 |
| 69 | Kolandone/vless.txt | 23 | 4 | 0 | 0 |
| 70 | nikita29a/1.txt | 4323 | 1394 | 29 | 6 |
| 71 | sakha1370/all_valid_proxies.txt | 4323 | 0 | 0 | 0 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 130 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 81 | 17 | 0 | 0 |
| 75 | mheidari98/all | 14080 | 2987 | 111 | 35 |
| 76 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5140 | 113 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5213 | 1 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3157 | 8 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2477 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 264 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 669 | 120 | 2 | 1 |
| 83 | shaoyouvip/base64.txt | 8 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 12 | 2 | 1 | 0 |
| 85 | NiREvil/SSTime | 34 | 0 | 0 | 0 |
| | **TOTAL** | **117402** | **16019** | **678** | **202** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
