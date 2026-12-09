# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/48380143081
- **Date (UTC):** 2026-12-09 19:03
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.8

## Funnel

- **No-fingerprint excluded:** 10971 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11490 configs — **alive:** 505 (347 in allowed countries, 158 in other countries skipped)
- **Gemini-OK:** 206 of 347 (141 Gemini-blocked)
- **Quality rejects:** 80 (jitter=33, dl=29, ka=12, up=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **172** configs = **172** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 95 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 48 |
| NL 🇳🇱 | 40 |
| US 🇺🇸 | 32 |
| SG 🇸🇬 | 11 |
| FI 🇫🇮 | 8 |
| SE 🇸🇪 | 7 |
| GB 🇬🇧 | 7 |
| CH 🇨🇭 | 5 |
| FR 🇫🇷 | 4 |
| TR 🇹🇷 | 4 |
| CA 🇨🇦 | 3 |
| AU 🇦🇺 | 2 |
| NO 🇳🇴 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 76 |
| hysteria2 | 54 |
| ss-2022 | 17 |
| anytls | 12 |
| vless (grpc/reality) | 9 |
| vless (xhttp/reality) | 2 |
| vmess (tcp/none) | 1 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 156 | 87 | 48 | 15 |
| 2 | miladtahanian/sub.txt | 276 | 224 | 9 | 6 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 147 | 63 | 12 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 28 | 13 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 133 | 69 | 3 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 1 | 0 |
| 7 | iampedii/base64.txt | 104 | 40 | 7 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1663 | 481 | 70 | 30 |
| 9 | 0xRadikal/configs.txt | 851 | 134 | 37 | 18 |
| 10 | configs_base64.txt | 6252 | 677 | 17 | 7 |
| 11 | ermaozi/v2ray.txt | 286 | 167 | 3 | 3 |
| 12 | ninjastrikers/all.txt | 2326 | 384 | 11 | 4 |
| 13 | Farid-Karimi/mixed_iran.txt | 795 | 181 | 2 | 0 |
| 14 | liketolivefree/sub.txt | 119 | 64 | 2 | 1 |
| 15 | MhdiTaheri/mix.txt | 325 | 59 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1448 | 575 | 2 | 2 |
| 17 | sinavm/mix | 174 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 364 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 471 | 3 | 0 | 0 |
| 20 | Pawdroid/sub | 2 | 0 | 0 | 0 |
| 21 | Twiddllo/result.txt | 822 | 24 | 2 | 1 |
| 22 | shabane/merged.txt | 2030 | 110 | 1 | 1 |
| 23 | lanzm/list.b64 | 80 | 4 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 95 | 1 | 1 |
| 25 | lagzian/subscription-all.b64 | 97 | 17 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 1 | 0 |
| 27 | Mahdi0024/proxies.txt | 410 | 189 | 1 | 0 |
| 28 | acymz/V2.txt | 278 | 63 | 1 | 0 |
| 29 | pourih/pfs_servers.txt | 156 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 640 | 158 | 2 | 1 |
| 31 | cbusifabcap/Z.txt | 59 | 19 | 7 | 6 |
| 32 | wuqb2i4f/mix | 300 | 64 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 270 | 159 | 44 | 23 |
| 34 | peasoft/list_raw.txt | 234 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 676 | 317 | 21 | 6 |
| 36 | MustafaBaqer/mix-base64.txt | 7211 | 1237 | 7 | 3 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7103 | 1461 | 2 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 762 | 98 | 2 | 2 |
| 39 | SoliSpirit/sub2.txt | 40 | 1 | 0 | 0 |
| 40 | iboxz/mix.txt | 314 | 43 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5150 | 903 | 48 | 14 |
| 42 | awesome-vpn/all | 25 | 5 | 0 | 0 |
| 43 | free18/v.txt | 221 | 2 | 0 | 0 |
| 44 | hamedcode/top100.txt | 71 | 3 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 3 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 29 | 0 | 0 |
| 47 | itsyebekhe/mix | 274 | 64 | 0 | 0 |
| 48 | ripaojiedian/sub | 17 | 8 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3689 | 71 | 2 | 1 |
| 51 | ssrsub/v2ray | 74 | 27 | 9 | 6 |
| 52 | snakem982/v2ray-2.txt | 54 | 17 | 2 | 0 |
| 53 | luxxuria/ping_tested.txt | 163 | 108 | 9 | 2 |
| 54 | Surfboardv2ray/mixed | 6738 | 18 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 304 | 116 | 32 | 10 |
| 56 | lm705/all_alive.txt | 69 | 40 | 5 | 4 |
| 57 | Kolandone/vless.txt | 88 | 6 | 0 | 0 |
| 58 | nikita29a/1.txt | 5378 | 1976 | 37 | 12 |
| 59 | sakha1370/all_valid_proxies.txt | 5378 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 112 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 94 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 104 | 33 | 0 | 0 |
| 63 | mheidari98/all | 14858 | 2903 | 45 | 19 |
| 64 | Firmfox/subscription-1.txt | 86 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 262 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 36 | 34 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 16 | 6 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 3 | 1 | 0 | 0 |
| 69 | NiREvil/SSTime | 89 | 0 | 0 | 0 |
| | **TOTAL** | **81622** | **13960** | **505** | **206** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
