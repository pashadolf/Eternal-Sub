# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49156338577
- **Date (UTC):** 2026-12-13 20:01
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11472 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11925 configs — **alive:** 363 (240 in allowed countries, 123 in other countries skipped)
- **Gemini-OK:** 146 of 240 (94 Gemini-blocked)
- **Quality rejects:** 71 (jitter=35, dl=21, ka=10, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 100 unique IPs — 24 clean, 75 API/rate-limit errors)
- **In sub:** **108** configs = **108** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 61 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 43 |
| DE 🇩🇪 | 20 |
| NL 🇳🇱 | 19 |
| SG 🇸🇬 | 12 |
| GB 🇬🇧 | 4 |
| FI 🇫🇮 | 3 |
| CA 🇨🇦 | 2 |
| SE 🇸🇪 | 2 |
| CH 🇨🇭 | 1 |
| AU 🇦🇺 | 1 |
| TR 🇹🇷 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 45 |
| hysteria2 | 28 |
| anytls | 13 |
| tuic | 8 |
| vless (grpc/reality) | 7 |
| vless (raw/reality) | 3 |
| vless (xhttp/reality) | 3 |
| vmess (tcp/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 169 | 99 | 43 | 24 |
| 2 | miladtahanian/sub.txt | 787 | 740 | 4 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 145 | 72 | 8 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 40 | 16 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 129 | 68 | 1 | 1 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 0 | 0 |
| 7 | iampedii/base64.txt | 83 | 40 | 8 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1528 | 427 | 53 | 20 |
| 9 | 0xRadikal/configs.txt | 668 | 91 | 29 | 11 |
| 10 | 0xRadikal/configs_base64.txt | 6209 | 712 | 12 | 3 |
| 11 | ermaozi/v2ray.txt | 257 | 169 | 5 | 4 |
| 12 | ninjastrikers/all.txt | 2337 | 378 | 5 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 730 | 189 | 7 | 3 |
| 14 | liketolivefree/sub.txt | 65 | 51 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 320 | 60 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1502 | 565 | 1 | 0 |
| 17 | sinavm/mix | 115 | 6 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 316 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 247 | 6 | 0 | 0 |
| 20 | Pawdroid/sub | 8 | 2 | 0 | 0 |
| 21 | Twiddllo/result.txt | 651 | 8 | 0 | 0 |
| 22 | shabane/merged.txt | 1416 | 21 | 0 | 0 |
| 23 | lanzm/list.b64 | 89 | 7 | 1 | 1 |
| 24 | BlueKnightNet/BlueKnight.txt | 242 | 95 | 2 | 1 |
| 25 | lagzian/subscription-all.b64 | 79 | 11 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 3 | 0 | 0 |
| 27 | Mahdi0024/proxies.txt | 325 | 186 | 0 | 0 |
| 28 | acymz/V2.txt | 263 | 15 | 0 | 0 |
| 29 | pourih/pfs_servers.txt | 169 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 571 | 150 | 0 | 0 |
| 31 | cbusifabcap/Z.txt | 919 | 243 | 44 | 20 |
| 32 | wuqb2i4f/mix | 307 | 55 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 191 | 91 | 6 | 0 |
| 34 | peasoft/list_raw.txt | 209 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 1136 | 557 | 20 | 3 |
| 36 | MustafaBaqer/mix-base64.txt | 7141 | 1282 | 4 | 1 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 6825 | 1457 | 2 | 2 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 674 | 60 | 0 | 0 |
| 39 | SoliSpirit/sub2.txt | 45 | 1 | 0 | 0 |
| 40 | iboxz/mix.txt | 297 | 40 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5081 | 1031 | 36 | 11 |
| 42 | awesome-vpn/all | 7 | 2 | 0 | 0 |
| 43 | free18/v.txt | 153 | 0 | 0 | 0 |
| 44 | hamedcode/top100.txt | 78 | 3 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 21 | 5 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 126 | 36 | 0 | 0 |
| 47 | itsyebekhe/mix | 271 | 71 | 0 | 0 |
| 48 | ripaojiedian/sub | 18 | 10 | 0 | 0 |
| 49 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3803 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 70 | 29 | 4 | 4 |
| 52 | snakem982/v2ray-2.txt | 46 | 10 | 1 | 0 |
| 53 | luxxuria/ping_tested.txt | 57 | 45 | 6 | 3 |
| 54 | Surfboardv2ray/mixed | 6547 | 11 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 202 | 102 | 21 | 9 |
| 56 | lm705/all_alive.txt | 57 | 36 | 0 | 0 |
| 57 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 58 | nikita29a/1.txt | 4672 | 1568 | 9 | 3 |
| 59 | sakha1370/all_valid_proxies.txt | 4672 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 253 | 117 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 254 | 96 | 2 | 0 |
| 62 | zieng2/vless_lite.txt | 86 | 16 | 4 | 4 |
| 63 | mheidari98/all | 14893 | 3147 | 24 | 10 |
| 64 | Firmfox/subscription-1.txt | 87 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 253 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 85 | 59 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 6 | 1 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 9 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 50 | 0 | 0 | 0 |
| | **TOTAL** | **79225** | **14465** | **363** | **146** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
