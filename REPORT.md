# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46305992390
- **Date (UTC):** 2026-11-29 20:27
- **Duration:** 6 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 26433 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 17966 configs — **alive:** 382 (275 in allowed countries, 107 in other countries skipped)
- **Gemini-OK:** 177 of 275 (98 Gemini-blocked)
- **Quality rejects:** 102 (jitter=50, dl=25, ka=18, up=9) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 5 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **117** configs = **117** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 51 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 40 |
| US 🇺🇸 | 26 |
| DE 🇩🇪 | 24 |
| SG 🇸🇬 | 15 |
| FI 🇫🇮 | 6 |
| FR 🇫🇷 | 3 |
| GB 🇬🇧 | 2 |
| TR 🇹🇷 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 107 | 45 | 27 | 17 |
| 2 | miladtahanian/sub.txt | 282 | 237 | 3 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 66 | 11 | 5 |
| 4 | roosterkid/V2RAY_RAW.txt | 24 | 16 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 144 | 65 | 2 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 74 | 0 | 0 |
| 7 | iampedii/base64.txt | 70 | 27 | 6 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1446 | 427 | 24 | 16 |
| 9 | 0xRadikal/configs.txt | 636 | 177 | 56 | 24 |
| 10 | configs_base64.txt | 5688 | 488 | 13 | 4 |
| 11 | ermaozi/v2ray.txt | 236 | 126 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2298 | 370 | 10 | 4 |
| 13 | Farid-Karimi/mixed_iran.txt | 454 | 133 | 1 | 0 |
| 14 | liketolivefree/sub.txt | 156 | 83 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 348 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1467 | 560 | 6 | 4 |
| 17 | HakurouKen/public | 4 | 0 | 0 | 0 |
| 18 | sinavm/mix | 176 | 4 | 1 | 1 |
| 19 | mfuu/sub | 24 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 11 | 11 | 1 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 169 | 2 | 1 | 1 |
| 22 | Danialsamadi/AllConfigsSub.txt | 243 | 4 | 1 | 0 |
| 23 | Pawdroid/sub | 10 | 5 | 1 | 0 |
| 24 | Twiddllo/result.txt | 621 | 26 | 1 | 1 |
| 25 | shabane/merged.txt | 1503 | 44 | 3 | 1 |
| 26 | hans-thomas/servers.txt | 27 | 2 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 134 | 27 | 0 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 145 | 49 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 119 | 11 | 1 | 0 |
| 31 | hello-world-1989/end-gfw-free | 2 | 2 | 2 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 12 | 1 | 1 |
| 33 | acymz/V2.txt | 214 | 5 | 0 | 0 |
| 34 | pourih/pfs_servers.txt | 107 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 380 | 66 | 1 | 0 |
| 36 | cbusifabcap/Z.txt | 136 | 37 | 9 | 4 |
| 37 | wuqb2i4f/mix | 224 | 47 | 24 | 9 |
| 38 | whoahaow/bypass-all.txt | 803 | 488 | 24 | 5 |
| 39 | peasoft/list_raw.txt | 165 | 21 | 0 | 0 |
| 40 | chengaopan/list.txt | 165 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 1725 | 1031 | 29 | 12 |
| 42 | MustafaBaqer/mix-base64.txt | 6698 | 925 | 4 | 2 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6716 | 1365 | 3 | 2 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 718 | 60 | 1 | 1 |
| 45 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 46 | iboxz/mix.txt | 313 | 43 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 4964 | 915 | 69 | 38 |
| 48 | awesome-vpn/all | 14 | 0 | 0 | 0 |
| 49 | AzadNetCH/AzadNet.txt | 1094 | 159 | 1 | 0 |
| 50 | free18/v.txt | 276 | 0 | 0 | 0 |
| 51 | hamedcode/top100.txt | 78 | 0 | 0 | 0 |
| 52 | mahsanet/sub_1.txt | 2 | 0 | 0 | 0 |
| 53 | aviamastersgh/all_configs.txt | 7469 | 173 | 1 | 0 |
| 54 | Argh94/All_Config.txt | 1814 | 131 | 0 | 0 |
| 55 | Q3dlaXpoaQ/cg1.txt | 102 | 33 | 0 | 0 |
| 56 | SoliSpirit/all_configs.txt | 10766 | 348 | 3 | 1 |
| 57 | itsyebekhe/mix | 274 | 63 | 0 | 0 |
| 58 | ripaojiedian/sub | 13 | 12 | 0 | 0 |
| 59 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 60 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 61 | bin1site1/config.txt | 33 | 11 | 0 | 0 |
| 62 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 63 | hezhanleiok/v2ray.txt | 393 | 152 | 0 | 0 |
| 64 | longlon/All_Configs_base64_Sub.txt | 12364 | 1 | 0 | 0 |
| 65 | nyeinkokoaung404/All_Configs_Sub.txt | 5386 | 0 | 0 | 0 |
| 66 | ssrsub/v2ray | 39 | 10 | 0 | 0 |
| 67 | snakem982/v2ray-2.txt | 47 | 8 | 0 | 0 |
| 68 | luxxuria/ping_tested.txt | 75 | 36 | 5 | 2 |
| 69 | Surfboardv2ray/mixed | 6489 | 0 | 0 | 0 |
| 70 | liMilCo/all_configs.txt | 14794 | 127 | 0 | 0 |
| 71 | MohammadBahemmat/all_servers.txt | 595 | 114 | 0 | 0 |
| 72 | MhdiTaheri/mixbase64 | 871 | 0 | 0 | 0 |
| 73 | bobrinaw/working_configs.txt | 92 | 29 | 5 | 1 |
| 74 | crackbest/config.txt | 392 | 42 | 0 | 0 |
| 75 | lm705/all_alive.txt | 38 | 9 | 0 | 0 |
| 76 | Kolandone/vless.txt | 59 | 5 | 0 | 0 |
| 77 | nikita29a/1.txt | 4077 | 1071 | 6 | 0 |
| 78 | sakha1370/all_valid_proxies.txt | 4077 | 0 | 0 | 0 |
| 79 | youfoundamin/mixed_iran.txt | 253 | 0 | 0 | 0 |
| 80 | Hidashimora/3.1.txt | 253 | 82 | 0 | 0 |
| 81 | zieng2/vless_lite.txt | 145 | 27 | 1 | 0 |
| 82 | mheidari98/all | 12814 | 2256 | 23 | 12 |
| 83 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 84 | dalazhi/base64-59.txt | 172 | 130 | 0 | 0 |
| 85 | miladtahanian/Vless.txt | 5435 | 94 | 0 | 0 |
| 86 | LalatinaHub/nodes | 17188 | 3658 | 0 | 0 |
| 87 | ALIILAPRO/sub.txt | 5044 | 0 | 0 | 0 |
| 88 | MatinGhanbari/all_sub.txt | 3174 | 7 | 0 | 0 |
| 89 | mahdibland/sub_merge.txt | 2437 | 0 | 0 | 0 |
| 90 | mohamadfg-dev/vless.txt | 271 | 0 | 0 | 0 |
| 91 | penhandev/allConfigs.txt | 5573 | 2172 | 0 | 0 |
| 92 | FLAT447/BLACK_FULL.txt | 1990 | 664 | 0 | 0 |
| 93 | igareck/WHITE-CIDR-RU-all.txt | 110 | 97 | 1 | 0 |
| 94 | shaoyouvip/base64.txt | 6 | 0 | 0 | 0 |
| 95 | zhuhaiuk/nodes.txt | 5 | 0 | 0 | 0 |
| | **TOTAL** | **171658** | **20035** | **382** | **177** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
