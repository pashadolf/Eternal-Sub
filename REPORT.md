# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49036411540
- **Date (UTC):** 2026-12-12 22:53
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11136 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11572 configs — **alive:** 428 (282 in allowed countries, 146 in other countries skipped)
- **Gemini-OK:** 183 of 282 (99 Gemini-blocked)
- **Quality rejects:** 62 (jitter=29, dl=21, ka=7, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 151 unique IPs — 24 clean, 126 API/rate-limit errors)
- **In sub:** **149** configs = **149** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 71 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 39 |
| DE 🇩🇪 | 37 |
| NL 🇳🇱 | 30 |
| FI 🇫🇮 | 10 |
| GB 🇬🇧 | 7 |
| SE 🇸🇪 | 7 |
| SG 🇸🇬 | 7 |
| FR 🇫🇷 | 4 |
| CH 🇨🇭 | 4 |
| CA 🇨🇦 | 2 |
| TR 🇹🇷 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 82 |
| hysteria2 | 29 |
| anytls | 13 |
| vless (grpc/reality) | 11 |
| tuic | 8 |
| vless (raw/reality) | 3 |
| vless (xhttp/reality) | 2 |
| vmess (tcp/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 162 | 91 | 49 | 22 |
| 2 | miladtahanian/sub.txt | 625 | 578 | 5 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 139 | 66 | 8 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 37 | 8 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 122 | 71 | 6 | 3 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 83 | 39 | 8 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1520 | 429 | 60 | 22 |
| 9 | 0xRadikal/configs.txt | 826 | 118 | 30 | 12 |
| 10 | 0xRadikal/configs_base64.txt | 6170 | 651 | 13 | 5 |
| 11 | ermaozi/v2ray.txt | 36 | 20 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2298 | 440 | 6 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 720 | 147 | 1 | 0 |
| 14 | liketolivefree/sub.txt | 65 | 50 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 312 | 62 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1653 | 666 | 1 | 0 |
| 17 | sinavm/mix | 123 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 271 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 367 | 5 | 0 | 0 |
| 20 | Pawdroid/sub | 4 | 0 | 0 | 0 |
| 21 | Twiddllo/result.txt | 696 | 46 | 1 | 0 |
| 22 | shabane/merged.txt | 1487 | 65 | 1 | 1 |
| 23 | lanzm/list.b64 | 77 | 9 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 242 | 92 | 4 | 1 |
| 25 | lagzian/subscription-all.b64 | 73 | 9 | 1 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 27 | Mahdi0024/proxies.txt | 60 | 0 | 0 | 0 |
| 28 | acymz/V2.txt | 265 | 151 | 2 | 2 |
| 29 | pourih/pfs_servers.txt | 162 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 528 | 144 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 78 | 18 | 4 | 3 |
| 32 | wuqb2i4f/mix | 289 | 54 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 235 | 124 | 12 | 8 |
| 34 | peasoft/list_raw.txt | 202 | 42 | 4 | 1 |
| 35 | Barabama/merged.txt | 994 | 546 | 25 | 9 |
| 36 | MustafaBaqer/mix-base64.txt | 6656 | 1178 | 11 | 5 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 6687 | 1419 | 1 | 1 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 488 | 78 | 0 | 0 |
| 39 | SoliSpirit/sub2.txt | 35 | 2 | 0 | 0 |
| 40 | iboxz/mix.txt | 291 | 47 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 4739 | 1029 | 44 | 20 |
| 42 | awesome-vpn/all | 9 | 2 | 0 | 0 |
| 43 | free18/v.txt | 296 | 151 | 5 | 2 |
| 44 | hamedcode/top100.txt | 79 | 0 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 21 | 7 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 126 | 33 | 0 | 0 |
| 47 | itsyebekhe/mix | 272 | 68 | 0 | 0 |
| 48 | ripaojiedian/sub | 18 | 10 | 0 | 0 |
| 49 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3770 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 70 | 29 | 10 | 6 |
| 52 | snakem982/v2ray-2.txt | 41 | 11 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 125 | 89 | 16 | 8 |
| 54 | Surfboardv2ray/mixed | 6547 | 184 | 9 | 6 |
| 55 | bobrinaw/working_configs.txt | 269 | 115 | 40 | 16 |
| 56 | lm705/all_alive.txt | 20 | 14 | 2 | 0 |
| 57 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 58 | nikita29a/1.txt | 4812 | 1649 | 19 | 6 |
| 59 | sakha1370/all_valid_proxies.txt | 4812 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 253 | 119 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 254 | 92 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 77 | 15 | 1 | 1 |
| 63 | mheidari98/all | 14299 | 2656 | 25 | 17 |
| 64 | Firmfox/subscription-1.txt | 83 | 1 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 241 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 93 | 58 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 6 | 1 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 6 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 50 | 17 | 1 | 0 |
| | **TOTAL** | **76630** | **13916** | **428** | **183** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
