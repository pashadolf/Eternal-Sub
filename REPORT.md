# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46306638053
- **Date (UTC):** 2026-11-29 20:33
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 12843 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11049 configs — **alive:** 366 (263 in allowed countries, 103 in other countries skipped)
- **Gemini-OK:** 160 of 263 (103 Gemini-blocked)
- **Quality rejects:** 115 (jitter=39, dl=36, ka=24, up=16) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 3 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **99** configs = **99** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 46 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 29 |
| DE 🇩🇪 | 23 |
| US 🇺🇸 | 17 |
| SG 🇸🇬 | 14 |
| FI 🇫🇮 | 8 |
| FR 🇫🇷 | 3 |
| GB 🇬🇧 | 2 |
| AU 🇦🇺 | 1 |
| CH 🇨🇭 | 1 |
| TR 🇹🇷 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 107 | 45 | 26 | 17 |
| 2 | miladtahanian/sub.txt | 282 | 237 | 3 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 66 | 11 | 6 |
| 4 | roosterkid/V2RAY_RAW.txt | 24 | 16 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 144 | 65 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 74 | 0 | 0 |
| 7 | iampedii/base64.txt | 70 | 27 | 6 | 5 |
| 8 | Au1rxx/v2ray-base64.txt | 1446 | 427 | 19 | 13 |
| 9 | 0xRadikal/configs.txt | 636 | 177 | 57 | 22 |
| 10 | configs_base64.txt | 5688 | 488 | 11 | 3 |
| 11 | ermaozi/v2ray.txt | 236 | 126 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2298 | 370 | 8 | 3 |
| 13 | Farid-Karimi/mixed_iran.txt | 454 | 133 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 156 | 83 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 348 | 69 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1467 | 560 | 6 | 4 |
| 17 | HakurouKen/public | 4 | 0 | 0 | 0 |
| 18 | sinavm/mix | 176 | 4 | 2 | 1 |
| 19 | mfuu/sub | 24 | 0 | 0 | 0 |
| 20 | free-nodes/sub | 11 | 11 | 1 | 0 |
| 21 | 4n0nymou3/proxy_configs_tested.txt | 169 | 2 | 1 | 1 |
| 22 | Danialsamadi/AllConfigsSub.txt | 243 | 4 | 1 | 0 |
| 23 | Pawdroid/sub | 10 | 5 | 1 | 0 |
| 24 | Twiddllo/result.txt | 621 | 26 | 1 | 0 |
| 25 | shabane/merged.txt | 1503 | 44 | 3 | 1 |
| 26 | hans-thomas/servers.txt | 27 | 2 | 0 | 0 |
| 27 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 28 | lanzm/list.b64 | 134 | 27 | 1 | 0 |
| 29 | BlueKnightNet/BlueKnight.txt | 145 | 49 | 0 | 0 |
| 30 | lagzian/subscription-all.b64 | 119 | 11 | 0 | 0 |
| 31 | hello-world-1989/end-gfw-free | 2 | 2 | 2 | 1 |
| 32 | Mahdi0024/proxies.txt | 75 | 12 | 1 | 1 |
| 33 | acymz/V2.txt | 214 | 5 | 0 | 0 |
| 34 | pourih/pfs_servers.txt | 107 | 0 | 0 | 0 |
| 35 | ShatakVPN/all.txt | 380 | 66 | 0 | 0 |
| 36 | cbusifabcap/Z.txt | 136 | 37 | 8 | 4 |
| 37 | wuqb2i4f/mix | 224 | 47 | 25 | 6 |
| 38 | whoahaow/bypass-all.txt | 803 | 488 | 23 | 8 |
| 39 | peasoft/list_raw.txt | 165 | 21 | 0 | 0 |
| 40 | chengaopan/list.txt | 165 | 0 | 0 | 0 |
| 41 | Barabama/merged.txt | 1725 | 1031 | 30 | 11 |
| 42 | MustafaBaqer/mix-base64.txt | 6698 | 925 | 4 | 2 |
| 43 | barry-far/All_Configs_base64_Sub.txt | 6716 | 1365 | 3 | 2 |
| 44 | VPN-Subcription-Links/v2ray.config.txt | 718 | 60 | 2 | 1 |
| 45 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 46 | iboxz/mix.txt | 313 | 43 | 0 | 0 |
| 47 | DukeMehdi/All-DukeMehdi-Configs.txt | 4964 | 915 | 65 | 33 |
| 48 | awesome-vpn/all | 14 | 0 | 0 | 0 |
| 49 | free18/v.txt | 276 | 0 | 0 | 0 |
| 50 | hamedcode/top100.txt | 78 | 0 | 0 | 0 |
| 51 | mahsanet/sub_1.txt | 2 | 0 | 0 | 0 |
| 52 | Q3dlaXpoaQ/cg1.txt | 102 | 33 | 0 | 0 |
| 53 | itsyebekhe/mix | 274 | 63 | 0 | 0 |
| 54 | ripaojiedian/sub | 13 | 12 | 0 | 0 |
| 55 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 56 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 57 | bin1site1/config.txt | 33 | 11 | 0 | 0 |
| 58 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 59 | longlon/All_Configs_base64_Sub.txt | 12364 | 82 | 0 | 0 |
| 60 | nyeinkokoaung404/All_Configs_Sub.txt | 5386 | 31 | 0 | 0 |
| 61 | ssrsub/v2ray | 39 | 10 | 0 | 0 |
| 62 | snakem982/v2ray-2.txt | 47 | 8 | 0 | 0 |
| 63 | luxxuria/ping_tested.txt | 75 | 37 | 5 | 2 |
| 64 | Surfboardv2ray/mixed | 6489 | 0 | 0 | 0 |
| 65 | MhdiTaheri/mixbase64 | 871 | 172 | 0 | 0 |
| 66 | bobrinaw/working_configs.txt | 92 | 29 | 5 | 0 |
| 67 | crackbest/config.txt | 392 | 44 | 0 | 0 |
| 68 | lm705/all_alive.txt | 38 | 11 | 0 | 0 |
| 69 | Kolandone/vless.txt | 59 | 5 | 0 | 0 |
| 70 | nikita29a/1.txt | 4077 | 1087 | 5 | 0 |
| 71 | sakha1370/all_valid_proxies.txt | 4077 | 0 | 0 | 0 |
| 72 | youfoundamin/mixed_iran.txt | 253 | 115 | 0 | 0 |
| 73 | Hidashimora/3.1.txt | 253 | 82 | 0 | 0 |
| 74 | zieng2/vless_lite.txt | 145 | 27 | 1 | 0 |
| 75 | mheidari98/all | 12814 | 2328 | 25 | 11 |
| 76 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 77 | miladtahanian/Vless.txt | 5435 | 110 | 0 | 0 |
| 78 | ALIILAPRO/sub.txt | 5044 | 9 | 0 | 0 |
| 79 | MatinGhanbari/all_sub.txt | 3174 | 7 | 0 | 0 |
| 80 | mahdibland/sub_merge.txt | 2437 | 0 | 0 | 0 |
| 81 | mohamadfg-dev/vless.txt | 271 | 0 | 0 | 0 |
| 82 | igareck/WHITE-CIDR-RU-all.txt | 110 | 97 | 1 | 0 |
| 83 | shaoyouvip/base64.txt | 6 | 0 | 0 | 0 |
| 84 | zhuhaiuk/nodes.txt | 5 | 0 | 0 | 0 |
| | **TOTAL** | **109810** | **12724** | **366** | **160** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
