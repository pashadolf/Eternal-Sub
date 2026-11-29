# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46303967050
- **Date (UTC):** 2026-11-29 20:07
- **Duration:** 7 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 29196 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 20228 configs — **alive:** 368 (260 in allowed countries, 108 in other countries skipped)
- **Gemini-OK:** 163 of 260 (97 Gemini-blocked)
- **Quality rejects:** 101 (jitter=43, ka=27, dl=24, up=7) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 4 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **112** configs = **112** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 43 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 31 |
| DE 🇩🇪 | 23 |
| US 🇺🇸 | 22 |
| FI 🇫🇮 | 13 |
| SG 🇸🇬 | 13 |
| GB 🇬🇧 | 2 |
| FR 🇫🇷 | 2 |
| TR 🇹🇷 | 2 |
| CH 🇨🇭 | 1 |
| AU 🇦🇺 | 1 |
| SE 🇸🇪 | 1 |
| CA 🇨🇦 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 107 | 45 | 27 | 17 |
| 2 | miladtahanian/sub.txt | 282 | 237 | 3 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 66 | 10 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 18 | 9 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 144 | 65 | 2 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 74 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 70 | 27 | 6 | 5 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 427 | 21 | 14 |
| 11 | 0xRadikal/configs.txt | 619 | 158 | 46 | 16 |
| 12 | configs_base64.txt | 5688 | 499 | 15 | 1 |
| 13 | F0rc3Run/proxies.txt | 85 | 2 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 236 | 129 | 0 | 0 |
| 15 | ninjastrikers/all.txt | 2298 | 375 | 13 | 4 |
| 16 | Farid-Karimi/mixed_iran.txt | 454 | 133 | 2 | 2 |
| 17 | liketolivefree/sub.txt | 156 | 84 | 0 | 0 |
| 18 | roosterkid/V2RAY_BASE64.txt | 18 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 234 | 33 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 557 | 6 | 5 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | HakurouKen/public | 4 | 0 | 0 | 0 |
| 24 | sinavm/mix | 157 | 4 | 0 | 0 |
| 25 | mfuu/sub | 24 | 0 | 0 | 0 |
| 26 | free-nodes/sub | 11 | 11 | 1 | 0 |
| 27 | 4n0nymou3/proxy_configs_tested.txt | 169 | 3 | 1 | 1 |
| 28 | Danialsamadi/AllConfigsSub.txt | 243 | 3 | 1 | 0 |
| 29 | Pawdroid/sub | 12 | 4 | 0 | 0 |
| 30 | Twiddllo/result.txt | 621 | 29 | 2 | 0 |
| 31 | shabane/merged.txt | 1503 | 43 | 1 | 0 |
| 32 | hans-thomas/servers.txt | 27 | 2 | 0 | 0 |
| 33 | zhangkaiitugithub/speednodes.txt | 1 | 1 | 0 | 0 |
| 34 | lanzm/list.b64 | 104 | 19 | 0 | 0 |
| 35 | BlueKnightNet/BlueKnight.txt | 145 | 49 | 0 | 0 |
| 36 | lagzian/subscription-all.b64 | 119 | 11 | 0 | 0 |
| 37 | hello-world-1989/end-gfw-free | 2 | 2 | 2 | 1 |
| 38 | Mahdi0024/proxies.txt | 75 | 12 | 1 | 1 |
| 39 | acymz/V2.txt | 214 | 6 | 0 | 0 |
| 40 | pourih/pfs_servers.txt | 107 | 0 | 0 | 0 |
| 41 | ShatakVPN/all.txt | 380 | 66 | 0 | 0 |
| 42 | cbusifabcap/Z.txt | 170 | 56 | 15 | 4 |
| 43 | wuqb2i4f/mix | 224 | 45 | 22 | 6 |
| 44 | whoahaow/bypass-all.txt | 803 | 487 | 24 | 8 |
| 45 | peasoft/list_raw.txt | 165 | 21 | 0 | 0 |
| 46 | chengaopan/list.txt | 165 | 0 | 0 | 0 |
| 47 | Barabama/merged.txt | 1725 | 1014 | 29 | 13 |
| 48 | MustafaBaqer/mix-base64.txt | 6949 | 884 | 5 | 3 |
| 49 | barry-far/All_Configs_base64_Sub.txt | 6716 | 1346 | 3 | 3 |
| 50 | VPN-Subcription-Links/v2ray.config.txt | 718 | 61 | 2 | 1 |
| 51 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 52 | iboxz/mix.txt | 313 | 44 | 0 | 0 |
| 53 | DukeMehdi/All-DukeMehdi-Configs.txt | 4964 | 909 | 59 | 31 |
| 54 | awesome-vpn/all | 14 | 0 | 0 | 0 |
| 55 | AzadNetCH/AzadNet.txt | 1094 | 160 | 0 | 0 |
| 56 | free18/v.txt | 276 | 0 | 0 | 0 |
| 57 | hamedcode/top100.txt | 78 | 0 | 0 | 0 |
| 58 | mahsanet/sub_1.txt | 2 | 0 | 0 | 0 |
| 59 | aviamastersgh/all_configs.txt | 7469 | 174 | 1 | 0 |
| 60 | Argh94/All_Config.txt | 1814 | 140 | 0 | 0 |
| 61 | Q3dlaXpoaQ/cg1.txt | 102 | 33 | 0 | 0 |
| 62 | SoliSpirit/all_configs.txt | 10602 | 317 | 0 | 0 |
| 63 | itsyebekhe/mix | 274 | 63 | 0 | 0 |
| 64 | ripaojiedian/sub | 13 | 12 | 0 | 0 |
| 65 | mlmvpn/config.txt | 405 | 83 | 0 | 0 |
| 66 | Shayanthn/subscription.txt | 172 | 59 | 0 | 0 |
| 67 | bin1site1/config.txt | 33 | 11 | 0 | 0 |
| 68 | Surfboardv2ray/converted.txt | 4150 | 0 | 0 | 0 |
| 69 | hezhanleiok/v2ray.txt | 393 | 141 | 0 | 0 |
| 70 | longlon/All_Configs_base64_Sub.txt | 12364 | 1 | 0 | 0 |
| 71 | nyeinkokoaung404/All_Configs_Sub.txt | 5386 | 0 | 0 | 0 |
| 72 | ssrsub/v2ray | 38 | 10 | 0 | 0 |
| 73 | snakem982/v2ray-2.txt | 47 | 8 | 0 | 0 |
| 74 | luxxuria/ping_tested.txt | 75 | 36 | 5 | 1 |
| 75 | Surfboardv2ray/mixed | 6489 | 0 | 0 | 0 |
| 76 | liMilCo/all_configs.txt | 14794 | 126 | 0 | 0 |
| 77 | MohammadBahemmat/all_servers.txt | 936 | 197 | 0 | 0 |
| 78 | MhdiTaheri/mixbase64 | 871 | 0 | 0 | 0 |
| 79 | bobrinaw/working_configs.txt | 92 | 29 | 5 | 1 |
| 80 | crackbest/config.txt | 392 | 43 | 0 | 0 |
| 81 | lm705/all_alive.txt | 38 | 9 | 0 | 0 |
| 82 | Kolandone/vless.txt | 76 | 14 | 0 | 0 |
| 83 | nikita29a/1.txt | 4077 | 1069 | 5 | 1 |
| 84 | sakha1370/all_valid_proxies.txt | 4077 | 0 | 0 | 0 |
| 85 | youfoundamin/mixed_iran.txt | 253 | 0 | 0 | 0 |
| 86 | Hidashimora/3.1.txt | 253 | 82 | 0 | 0 |
| 87 | zieng2/vless_lite.txt | 145 | 27 | 1 | 0 |
| 88 | mheidari98/all | 12814 | 2273 | 31 | 16 |
| 89 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 90 | dalazhi/base64-59.txt | 172 | 130 | 0 | 0 |
| 91 | miladtahanian/Vless.txt | 5435 | 97 | 0 | 0 |
| 92 | LalatinaHub/nodes | 17188 | 3667 | 1 | 1 |
| 93 | ALIILAPRO/sub.txt | 5044 | 5 | 0 | 0 |
| 94 | MatinGhanbari/all_sub.txt | 3174 | 7 | 0 | 0 |
| 95 | mahdibland/sub_merge.txt | 2437 | 0 | 0 | 0 |
| 96 | mohamadfg-dev/vless.txt | 271 | 0 | 0 | 0 |
| 97 | penhandev/allConfigs.txt | 5573 | 2176 | 0 | 0 |
| 98 | FLAT447/BLACK_FULL.txt | 1990 | 662 | 0 | 0 |
| 99 | igareck/WHITE-CIDR-RU-all.txt | 110 | 97 | 0 | 0 |
| 100 | shaoyouvip/base64.txt | 6 | 0 | 0 | 0 |
| 101 | zhuhaiuk/nodes.txt | 5 | 0 | 0 | 0 |
| | **TOTAL** | **178252** | **22316** | **368** | **163** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
