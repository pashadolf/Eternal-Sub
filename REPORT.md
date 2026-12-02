# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46886568067
- **Date (UTC):** 2026-12-02 13:04
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 13175 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13303 configs — **alive:** 1072 (634 in allowed countries, 438 in other countries skipped)
- **Gemini-OK:** 207 of 634 (427 Gemini-blocked)
- **Quality rejects:** 185 (jitter=89, dl=47, ka=32, up=17) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **169** configs = **169** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 280 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 41 |
| NL 🇳🇱 | 35 |
| SG 🇸🇬 | 33 |
| US 🇺🇸 | 23 |
| FI 🇫🇮 | 15 |
| FR 🇫🇷 | 11 |
| CH 🇨🇭 | 7 |
| AU 🇦🇺 | 2 |
| GB 🇬🇧 | 1 |
| SE 🇸🇪 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 76 |
| hysteria2 | 53 |
| vless (grpc/reality) | 18 |
| ss-2022 | 12 |
| vless (xhttp/reality) | 7 |
| vmess (ws/none) | 1 |
| vless (raw/reality) | 1 |
| vless (splithttp/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 191 | 104 | 37 | 18 |
| 2 | miladtahanian/sub.txt | 210 | 148 | 6 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 71 | 10 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 31 | 11 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 150 | 71 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 1 | 0 |
| 7 | iampedii/base64.txt | 112 | 50 | 11 | 4 |
| 8 | Au1rxx/v2ray-base64.txt | 1771 | 671 | 148 | 30 |
| 9 | 0xRadikal/configs.txt | 969 | 154 | 51 | 23 |
| 10 | configs_base64.txt | 6313 | 831 | 44 | 14 |
| 11 | ermaozi/v2ray.txt | 357 | 244 | 5 | 1 |
| 12 | ninjastrikers/all.txt | 2377 | 455 | 20 | 6 |
| 13 | Farid-Karimi/mixed_iran.txt | 517 | 129 | 1 | 1 |
| 14 | liketolivefree/sub.txt | 272 | 153 | 7 | 1 |
| 15 | MhdiTaheri/mix.txt | 358 | 71 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1350 | 465 | 62 | 0 |
| 17 | HakurouKen/public | 2 | 0 | 0 | 0 |
| 18 | sinavm/mix | 220 | 1 | 0 | 0 |
| 19 | mfuu/sub | 27 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 10 | 6 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 269 | 0 | 0 | 0 |
| 22 | Danialsamadi/AllConfigsSub.txt | 513 | 10 | 0 | 0 |
| 23 | Pawdroid/sub | 8 | 2 | 0 | 0 |
| 24 | Twiddllo/result.txt | 919 | 60 | 12 | 7 |
| 25 | shabane/merged.txt | 1742 | 58 | 3 | 3 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 80 | 5 | 1 | 1 |
| 29 | BlueKnightNet/BlueKnight.txt | 169 | 38 | 3 | 2 |
| 30 | lagzian/subscription-all.b64 | 104 | 16 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 32 | Mahdi0024/proxies.txt | 47 | 0 | 0 | 0 |
| 33 | acymz/V2.txt | 317 | 5 | 0 | 0 |
| 34 | pourih/pfs_servers.txt | 191 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 603 | 167 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 42 | 2 | 0 | 0 |
| 37 | wuqb2i4f/mix | 342 | 103 | 3 | 0 |
| 38 | whoahaow/bypass-all.txt | 909 | 462 | 61 | 13 |
| 39 | peasoft/list_raw.txt | 280 | 0 | 0 | 0 |
| 40 | chengaopan/list.txt | 273 | 19 | 0 | 0 |
| 41 | Barabama/merged.txt | 1075 | 504 | 32 | 8 |
| 42 | MustafaBaqer/mix-base64.txt | 7878 | 1394 | 4 | 3 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6971 | 1513 | 2 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 830 | 105 | 2 | 1 |
| 45 | SoliSpirit/sub2.txt | 39 | 4 | 0 | 0 |
| 46 | iboxz/mix.txt | 335 | 46 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 9225 | 2943 | 225 | 21 |
| 48 | awesome-vpn/all | 24 | 2 | 0 | 0 |
| 49 | free18/v.txt | 239 | 35 | 0 | 0 |
| 50 | hamedcode/top100.txt | 81 | 3 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 4 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 38 | 0 | 0 |
| 53 | itsyebekhe/mix | 276 | 62 | 0 | 0 |
| 54 | ripaojiedian/sub | 18 | 13 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 12 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4209 | 102 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12703 | 118 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5545 | 35 | 0 | 0 |
| 61 | ssrsub/v2ray | 72 | 22 | 6 | 1 |
| 62 | snakem982/v2ray-2.txt | 59 | 0 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 216 | 118 | 9 | 6 |
| 64 | Surfboardv2ray/mixed | 6785 | 25 | 0 | 0 |
| 65 | MhdiTaheri/mixbase64 | 961 | 199 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 440 | 167 | 62 | 14 |
| 67 | crackbest/config.txt | 396 | 45 | 0 | 0 |
| 68 | lm705/all_alive.txt | 160 | 75 | 16 | 6 |
| 69 | Kolandone/vless.txt | 128 | 10 | 0 | 0 |
| 70 | nikita29a/1.txt | 4272 | 1149 | 71 | 2 |
| 71 | sakha1370/all_valid_proxies.txt | 4272 | 0 | 0 | 0 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 124 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 126 | 4 | 0 | 0 |
| 75 | mheidari98/all | 14518 | 3115 | 153 | 13 |
| 76 | Firmfox/subscription-1.txt | 84 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5574 | 128 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5179 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3196 | 10 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2482 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 281 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 532 | 129 | 1 | 0 |
| 83 | shaoyouvip/base64.txt | 8 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 4 | 0 | 0 | 0 |
| 85 | NiREvil/SSTime | 404 | 0 | 0 | 0 |
| | **TOTAL** | **123181** | **17149** | **1072** | **207** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
