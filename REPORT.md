# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46316901618
- **Date (UTC):** 2026-11-29 22:23
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.6

## Funnel

- **No-fingerprint excluded:** 12811 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 12780 configs — **alive:** 838 (481 in allowed countries, 357 in other countries skipped)
- **Gemini-OK:** 337 of 481 (144 Gemini-blocked)
- **Quality rejects:** 141 (jitter=66, dl=34, up=22, ka=19) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **257** configs = **257** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 83 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 93 |
| NL 🇳🇱 | 50 |
| US 🇺🇸 | 49 |
| SG 🇸🇬 | 18 |
| FR 🇫🇷 | 16 |
| FI 🇫🇮 | 13 |
| AU 🇦🇺 | 6 |
| GB 🇬🇧 | 4 |
| CH 🇨🇭 | 3 |
| TR 🇹🇷 | 3 |
| NO 🇳🇴 | 1 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 96 |
| hysteria2 | 89 |
| vless (raw/reality) | 43 |
| ss-2022 | 18 |
| vless (grpc/reality) | 6 |
| vless (xhttp/reality) | 5 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 228 | 114 | 65 | 38 |
| 2 | miladtahanian/sub.txt | 384 | 329 | 8 | 5 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 142 | 53 | 10 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 39 | 20 | 3 | 3 |
| 5 | MahanKenway/vless.txt | 144 | 66 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 119 | 38 | 14 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1619 | 589 | 139 | 30 |
| 9 | 0xRadikal/configs.txt | 815 | 204 | 71 | 32 |
| 10 | configs_base64.txt | 5944 | 546 | 18 | 9 |
| 11 | ermaozi/v2ray.txt | 320 | 195 | 16 | 6 |
| 12 | ninjastrikers/all.txt | 2311 | 384 | 13 | 5 |
| 13 | Farid-Karimi/mixed_iran.txt | 475 | 137 | 2 | 1 |
| 14 | liketolivefree/sub.txt | 156 | 84 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 350 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1491 | 583 | 5 | 4 |
| 17 | HakurouKen/public | 4 | 0 | 0 | 0 |
| 18 | sinavm/mix | 176 | 1 | 0 | 0 |
| 19 | mfuu/sub | 24 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 14 | 11 | 1 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 278 | 3 | 2 | 2 |
| 22 | Danialsamadi/AllConfigsSub.txt | 272 | 8 | 2 | 0 |
| 23 | Pawdroid/sub | 16 | 6 | 4 | 3 |
| 24 | Twiddllo/result.txt | 648 | 24 | 1 | 0 |
| 25 | shabane/merged.txt | 1570 | 47 | 3 | 2 |
| 26 | hans-thomas/servers.txt | 33 | 8 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 109 | 26 | 3 | 2 |
| 29 | BlueKnightNet/BlueKnight.txt | 147 | 49 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 122 | 14 | 1 | 0 |
| 31 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 11 | 0 | 0 |
| 33 | acymz/V2.txt | 292 | 9 | 3 | 3 |
| 34 | pourih/pfs_servers.txt | 228 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 517 | 134 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 160 | 5 | 1 | 0 |
| 37 | wuqb2i4f/mix | 224 | 48 | 27 | 12 |
| 38 | whoahaow/bypass-all.txt | 817 | 499 | 34 | 17 |
| 39 | peasoft/list_raw.txt | 236 | 34 | 11 | 9 |
| 40 | chengaopan/list.txt | 236 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 2003 | 1163 | 128 | 42 |
| 42 | MustafaBaqer/mix-base64.txt | 7120 | 1273 | 9 | 5 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 7026 | 1446 | 3 | 2 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 829 | 63 | 1 | 1 |
| 45 | SoliSpirit/sub2.txt | 39 | 7 | 0 | 0 |
| 46 | iboxz/mix.txt | 317 | 50 | 1 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 5296 | 948 | 84 | 40 |
| 48 | awesome-vpn/all | 17 | 1 | 0 | 0 |
| 49 | free18/v.txt | 312 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 79 | 0 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 3 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 106 | 34 | 1 | 1 |
| 53 | itsyebekhe/mix | 277 | 63 | 0 | 0 |
| 54 | ripaojiedian/sub | 17 | 12 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 35 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12629 | 3 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5386 | 61 | 0 | 0 |
| 61 | ssrsub/v2ray | 52 | 17 | 6 | 1 |
| 62 | snakem982/v2ray-2.txt | 52 | 10 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 5 | 3 |
| 64 | Surfboardv2ray/mixed | 6826 | 11 | 2 | 2 |
| 65 | MhdiTaheri/mixbase64 | 856 | 171 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 252 | 116 | 52 | 19 |
| 67 | crackbest/config.txt | 396 | 45 | 0 | 0 |
| 68 | lm705/all_alive.txt | 42 | 16 | 4 | 3 |
| 69 | Kolandone/vless.txt | 59 | 5 | 0 | 0 |
| 70 | nikita29a/1.txt | 4359 | 1206 | 44 | 9 |
| 71 | sakha1370/all_valid_proxies.txt | 4425 | 26 | 2 | 2 |
| 72 | youfoundamin/mixed_iran.txt | 254 | 115 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 255 | 82 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 146 | 29 | 2 | 0 |
| 75 | mheidari98/all | 13566 | 2611 | 30 | 15 |
| 76 | Firmfox/subscription-1.txt | 84 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5435 | 137 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5045 | 0 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3174 | 6 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2466 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 274 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 117 | 93 | 3 | 0 |
| 83 | shaoyouvip/base64.txt | 10 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 6 | 2 | 0 | 0 |
| | **TOTAL** | **115311** | **14443** | **838** | **337** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
