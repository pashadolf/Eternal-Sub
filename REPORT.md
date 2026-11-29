# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46325145130
- **Date (UTC):** 2026-11-29 23:53
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12914 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 13022 configs — **alive:** 867 (510 in allowed countries, 357 in other countries skipped)
- **Gemini-OK:** 353 of 510 (157 Gemini-blocked)
- **Quality rejects:** 104 (jitter=51, dl=27, up=16, ka=10) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **287** configs = **287** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 119 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 89 |
| NL 🇳🇱 | 67 |
| US 🇺🇸 | 51 |
| SG 🇸🇬 | 20 |
| FR 🇫🇷 | 18 |
| FI 🇫🇮 | 18 |
| SE 🇸🇪 | 5 |
| AU 🇦🇺 | 5 |
| CH 🇨🇭 | 4 |
| CA 🇨🇦 | 3 |
| GB 🇬🇧 | 3 |
| TR 🇹🇷 | 3 |
| NO 🇳🇴 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 113 |
| hysteria2 | 92 |
| vless (raw/reality) | 46 |
| ss-2022 | 20 |
| vless (grpc/reality) | 12 |
| vless (xhttp/reality) | 4 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 228 | 114 | 63 | 36 |
| 2 | miladtahanian/sub.txt | 384 | 329 | 8 | 6 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 142 | 53 | 11 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 42 | 20 | 3 | 3 |
| 5 | MahanKenway/vless.txt | 144 | 66 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 119 | 38 | 15 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1619 | 589 | 138 | 30 |
| 9 | 0xRadikal/configs.txt | 880 | 234 | 86 | 42 |
| 10 | configs_base64.txt | 5944 | 528 | 14 | 4 |
| 11 | ermaozi/v2ray.txt | 320 | 196 | 1 | 1 |
| 12 | ninjastrikers/all.txt | 2263 | 358 | 13 | 5 |
| 13 | Farid-Karimi/mixed_iran.txt | 475 | 132 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 156 | 90 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 350 | 70 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1491 | 590 | 6 | 5 |
| 17 | HakurouKen/public | 4 | 0 | 0 | 0 |
| 18 | sinavm/mix | 176 | 3 | 0 | 0 |
| 19 | mfuu/sub | 24 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 5 | 5 | 0 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 290 | 8 | 8 | 2 |
| 22 | Danialsamadi/AllConfigsSub.txt | 272 | 8 | 3 | 0 |
| 23 | Pawdroid/sub | 16 | 4 | 2 | 2 |
| 24 | Twiddllo/result.txt | 758 | 15 | 0 | 0 |
| 25 | shabane/merged.txt | 1570 | 51 | 4 | 2 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 119 | 27 | 3 | 2 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 49 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 120 | 13 | 1 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 11 | 0 | 0 |
| 33 | acymz/V2.txt | 292 | 10 | 3 | 2 |
| 34 | pourih/pfs_servers.txt | 228 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 517 | 136 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 160 | 5 | 1 | 0 |
| 37 | wuqb2i4f/mix | 224 | 47 | 25 | 11 |
| 38 | whoahaow/bypass-all.txt | 1007 | 597 | 62 | 30 |
| 39 | peasoft/list_raw.txt | 236 | 34 | 9 | 9 |
| 40 | chengaopan/list.txt | 236 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2003 | 1155 | 126 | 43 |
| 42 | MustafaBaqer/mix-base64.txt | 7812 | 1395 | 4 | 3 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7026 | 1419 | 1 | 0 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 829 | 73 | 1 | 1 |
| 45 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 46 | iboxz/mix.txt | 317 | 50 | 1 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5344 | 984 | 84 | 40 |
| 48 | awesome-vpn/all | 17 | 1 | 0 | 0 |
| 49 | free18/v.txt | 312 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 83 | 0 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 3 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 35 | 1 | 1 |
| 53 | itsyebekhe/mix | 279 | 67 | 0 | 0 |
| 54 | ripaojiedian/sub | 17 | 12 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12629 | 2 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5386 | 60 | 0 | 0 |
| 61 | ssrsub/v2ray | 52 | 17 | 5 | 1 |
| 62 | snakem982/v2ray-2.txt | 52 | 8 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 75 | 36 | 4 | 2 |
| 64 | Surfboardv2ray/mixed | 6826 | 11 | 2 | 1 |
| 65 | MhdiTaheri/mixbase64 | 856 | 167 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 283 | 119 | 70 | 26 |
| 67 | crackbest/config.txt | 396 | 44 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 17 | 4 | 3 |
| 69 | Kolandone/vless.txt | 59 | 5 | 0 | 0 |
| 70 | nikita29a/1.txt | 4359 | 1202 | 38 | 5 |
| 71 | sakha1370/all_valid_proxies.txt | 4425 | 28 | 2 | 2 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 114 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 83 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 159 | 36 | 5 | 2 |
| 75 | mheidari98/all | 13566 | 2652 | 33 | 21 |
| 76 | Firmfox/subscription-1.txt | 84 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5435 | 137 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5045 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3191 | 11 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2466 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 274 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 451 | 166 | 1 | 0 |
| 83 | shaoyouvip/base64.txt | 10 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 9 | 3 | 0 | 0 |
| 85 | NiREvil/SSTime | 77 | 0 | 0 | 0 |
| | **TOTAL** | **116863** | **14789** | **867** | **353** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
