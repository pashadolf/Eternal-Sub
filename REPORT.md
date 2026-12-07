# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47873252355
- **Date (UTC):** 2026-12-07 17:05
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.8

## Funnel

- **No-fingerprint excluded:** 11340 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11738 configs — **alive:** 397 (270 in allowed countries, 127 in other countries skipped)
- **Gemini-OK:** 159 of 270 (111 Gemini-blocked)
- **Quality rejects:** 73 (dl=27, jitter=21, ka=18, up=7) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **123** configs = **123** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 74 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 46 |
| NL 🇳🇱 | 22 |
| US 🇺🇸 | 20 |
| SG 🇸🇬 | 11 |
| FR 🇫🇷 | 8 |
| CH 🇨🇭 | 4 |
| AU 🇦🇺 | 3 |
| FI 🇫🇮 | 3 |
| GB 🇬🇧 | 2 |
| SE 🇸🇪 | 2 |
| CA 🇨🇦 | 1 |
| TR 🇹🇷 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 55 |
| hysteria2 | 31 |
| ss-2022 | 25 |
| vless (grpc/reality) | 10 |
| anytls | 2 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 261 | 181 | 43 | 24 |
| 2 | miladtahanian/sub.txt | 244 | 168 | 2 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 147 | 71 | 11 | 4 |
| 4 | roosterkid/V2RAY_RAW.txt | 21 | 10 | 2 | 2 |
| 5 | MahanKenway/vless.txt | 119 | 60 | 1 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 82 | 47 | 6 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1612 | 462 | 54 | 21 |
| 9 | 0xRadikal/configs.txt | 700 | 123 | 44 | 22 |
| 10 | configs_base64.txt | 6125 | 639 | 18 | 9 |
| 11 | ermaozi/v2ray.txt | 298 | 185 | 6 | 1 |
| 12 | ninjastrikers/all.txt | 2359 | 411 | 10 | 3 |
| 13 | Farid-Karimi/mixed_iran.txt | 611 | 150 | 6 | 1 |
| 14 | liketolivefree/sub.txt | 222 | 132 | 1 | 1 |
| 15 | MhdiTaheri/mix.txt | 335 | 60 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1432 | 523 | 3 | 1 |
| 17 | sinavm/mix | 97 | 2 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 283 | 2 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 375 | 7 | 0 | 0 |
| 20 | Pawdroid/sub | 8 | 1 | 0 | 0 |
| 21 | Twiddllo/result.txt | 786 | 37 | 2 | 1 |
| 22 | shabane/merged.txt | 2030 | 44 | 0 | 0 |
| 23 | lanzm/list.b64 | 103 | 9 | 2 | 2 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 81 | 1 | 1 |
| 25 | lagzian/subscription-all.b64 | 94 | 11 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 1 | 0 |
| 27 | Mahdi0024/proxies.txt | 84 | 0 | 0 | 0 |
| 28 | acymz/V2.txt | 271 | 9 | 0 | 0 |
| 29 | pourih/pfs_servers.txt | 261 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 572 | 143 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 49 | 11 | 1 | 1 |
| 32 | wuqb2i4f/mix | 280 | 38 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 380 | 204 | 15 | 4 |
| 34 | peasoft/list_raw.txt | 229 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 659 | 281 | 16 | 2 |
| 36 | MustafaBaqer/mix-base64.txt | 7809 | 1400 | 2 | 1 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7335 | 1523 | 0 | 0 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 971 | 226 | 1 | 1 |
| 39 | SoliSpirit/sub2.txt | 33 | 1 | 0 | 0 |
| 40 | iboxz/mix.txt | 312 | 51 | 2 | 2 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5790 | 1199 | 42 | 15 |
| 42 | awesome-vpn/all | 10 | 2 | 0 | 0 |
| 43 | free18/v.txt | 359 | 4 | 0 | 0 |
| 44 | hamedcode/top100.txt | 78 | 2 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 21 | 3 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 29 | 0 | 0 |
| 47 | itsyebekhe/mix | 271 | 62 | 0 | 0 |
| 48 | ripaojiedian/sub | 16 | 1 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3845 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 72 | 14 | 5 | 0 |
| 52 | snakem982/v2ray-2.txt | 44 | 22 | 2 | 2 |
| 53 | luxxuria/ping_tested.txt | 130 | 112 | 10 | 2 |
| 54 | Surfboardv2ray/mixed | 6960 | 118 | 5 | 1 |
| 55 | bobrinaw/working_configs.txt | 197 | 98 | 14 | 4 |
| 56 | lm705/all_alive.txt | 135 | 58 | 3 | 1 |
| 57 | Kolandone/vless.txt | 90 | 17 | 0 | 0 |
| 58 | nikita29a/1.txt | 4997 | 1836 | 33 | 10 |
| 59 | sakha1370/all_valid_proxies.txt | 4997 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 130 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 94 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 93 | 18 | 1 | 1 |
| 63 | mheidari98/all | 14819 | 2905 | 29 | 13 |
| 64 | Firmfox/subscription-1.txt | 85 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 244 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 86 | 76 | 2 | 0 |
| 67 | shaoyouvip/base64.txt | 7 | 1 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 11 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 115 | 0 | 0 | 0 |
| | **TOTAL** | **82112** | **14199** | **397** | **159** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
