# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47039598005
- **Date (UTC):** 2026-12-03 05:08
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 13087 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13392 configs — **alive:** 884 (557 in allowed countries, 327 in other countries skipped)
- **Gemini-OK:** 231 of 557 (326 Gemini-blocked)
- **Quality rejects:** 110 (jitter=54, dl=30, up=13, ka=13) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **194** configs = **194** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 253 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 42 |
| SG 🇸🇬 | 41 |
| DE 🇩🇪 | 36 |
| US 🇺🇸 | 33 |
| FI 🇫🇮 | 17 |
| FR 🇫🇷 | 8 |
| GB 🇬🇧 | 4 |
| SE 🇸🇪 | 4 |
| AU 🇦🇺 | 3 |
| CH 🇨🇭 | 3 |
| TR 🇹🇷 | 2 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 92 |
| hysteria2 | 61 |
| vless (grpc/reality) | 20 |
| ss-2022 | 7 |
| vless (xhttp/reality) | 5 |
| vless (raw/reality) | 5 |
| anytls | 2 |
| vmess (ws/none) | 1 |
| vless (splithttp/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 191 | 104 | 34 | 17 |
| 2 | miladtahanian/sub.txt | 196 | 138 | 8 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 73 | 8 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 52 | 14 | 2 | 0 |
| 5 | MahanKenway/vless.txt | 150 | 74 | 2 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 1 | 0 |
| 7 | iampedii/base64.txt | 151 | 73 | 11 | 6 |
| 8 | Au1rxx/v2ray-base64.txt | 1588 | 521 | 102 | 39 |
| 9 | 0xRadikal/configs.txt | 943 | 163 | 40 | 18 |
| 10 | configs_base64.txt | 5950 | 669 | 44 | 21 |
| 11 | ermaozi/v2ray.txt | 358 | 232 | 7 | 1 |
| 12 | ninjastrikers/all.txt | 2361 | 453 | 20 | 4 |
| 13 | Farid-Karimi/mixed_iran.txt | 517 | 134 | 3 | 1 |
| 14 | liketolivefree/sub.txt | 222 | 105 | 16 | 5 |
| 15 | MhdiTaheri/mix.txt | 321 | 56 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1350 | 467 | 39 | 0 |
| 17 | HakurouKen/public | 2 | 0 | 0 | 0 |
| 18 | sinavm/mix | 145 | 3 | 1 | 0 |
| 19 | mfuu/sub | 27 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 6 | 5 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 250 | 1 | 0 | 0 |
| 22 | Danialsamadi/AllConfigsSub.txt | 342 | 6 | 1 | 1 |
| 23 | Pawdroid/sub | 13 | 0 | 0 | 0 |
| 24 | Twiddllo/result.txt | 919 | 83 | 5 | 3 |
| 25 | shabane/merged.txt | 1742 | 60 | 0 | 0 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 96 | 12 | 1 | 1 |
| 29 | BlueKnightNet/BlueKnight.txt | 246 | 69 | 11 | 6 |
| 30 | lagzian/subscription-all.b64 | 104 | 18 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 32 | Mahdi0024/proxies.txt | 47 | 1 | 1 | 1 |
| 33 | acymz/V2.txt | 317 | 10 | 0 | 0 |
| 34 | pourih/pfs_servers.txt | 191 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 539 | 138 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 46 | 12 | 4 | 1 |
| 37 | wuqb2i4f/mix | 278 | 67 | 1 | 0 |
| 38 | whoahaow/bypass-all.txt | 1807 | 1152 | 77 | 18 |
| 39 | peasoft/list_raw.txt | 249 | 100 | 0 | 0 |
| 40 | chengaopan/list.txt | 271 | 19 | 0 | 0 |
| 41 | Barabama/merged.txt | 808 | 312 | 23 | 9 |
| 42 | MustafaBaqer/mix-base64.txt | 7574 | 1370 | 5 | 2 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6971 | 1471 | 0 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 787 | 82 | 0 | 0 |
| 45 | SoliSpirit/sub2.txt | 39 | 5 | 0 | 0 |
| 46 | iboxz/mix.txt | 335 | 47 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 9225 | 3043 | 169 | 18 |
| 48 | awesome-vpn/all | 20 | 4 | 0 | 0 |
| 49 | free18/v.txt | 354 | 50 | 1 | 1 |
| 50 | hamedcode/top100.txt | 80 | 1 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 4 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 41 | 1 | 0 |
| 53 | itsyebekhe/mix | 276 | 65 | 0 | 0 |
| 54 | ripaojiedian/sub | 18 | 6 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 12 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4258 | 90 | 8 | 1 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12715 | 1 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5545 | 34 | 0 | 0 |
| 61 | ssrsub/v2ray | 72 | 22 | 4 | 2 |
| 62 | snakem982/v2ray-2.txt | 59 | 31 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 371 | 227 | 14 | 10 |
| 64 | Surfboardv2ray/mixed | 6686 | 100 | 3 | 2 |
| 65 | MhdiTaheri/mixbase64 | 888 | 174 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 604 | 235 | 46 | 16 |
| 67 | crackbest/config.txt | 396 | 51 | 0 | 0 |
| 68 | lm705/all_alive.txt | 160 | 91 | 3 | 0 |
| 69 | Kolandone/vless.txt | 154 | 9 | 0 | 0 |
| 70 | nikita29a/1.txt | 4272 | 1204 | 37 | 5 |
| 71 | sakha1370/all_valid_proxies.txt | 4272 | 0 | 0 | 0 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 116 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 84 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 72 | 12 | 0 | 0 |
| 75 | mheidari98/all | 14247 | 2936 | 130 | 15 |
| 76 | Firmfox/subscription-1.txt | 82 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5574 | 210 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5191 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3196 | 10 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2482 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 281 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 127 | 114 | 0 | 0 |
| 83 | shaoyouvip/base64.txt | 23 | 7 | 1 | 0 |
| 84 | zhuhaiuk/nodes.txt | 9 | 4 | 0 | 0 |
| 85 | NiREvil/SSTime | 404 | 0 | 0 | 0 |
| | **TOTAL** | **122153** | **17535** | **884** | **231** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
