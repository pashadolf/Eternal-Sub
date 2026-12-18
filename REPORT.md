# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/50284350062
- **Date (UTC):** 2026-12-18 11:24
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.10

## Funnel

- **No-fingerprint excluded:** 12920 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 10792 configs — **alive:** 351 (229 in allowed countries, 122 in other countries skipped)
- **Gemini-OK:** 114 of 229 (115 Gemini-blocked)
- **Quality rejects:** 60 (jitter=27, dl=22, ka=8, up=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 0 configs excluded (checked 99 unique IPs — 24 clean, 74 API/rate-limit errors)
- **In sub:** **89** configs = **89** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 80 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 24 |
| DE 🇩🇪 | 19 |
| NL 🇳🇱 | 13 |
| SG 🇸🇬 | 10 |
| FR 🇫🇷 | 6 |
| FI 🇫🇮 | 4 |
| CH 🇨🇭 | 3 |
| SE 🇸🇪 | 3 |
| GB 🇬🇧 | 3 |
| TR 🇹🇷 | 2 |
| CA 🇨🇦 | 1 |
| AU 🇦🇺 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 44 |
| hysteria2 | 35 |
| vless (grpc/reality) | 6 |
| anytls | 3 |
| vmess (tcp/none) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 1270 | 406 | 119 | 55 |
| 2 | miladtahanian/sub.txt | 184 | 93 | 5 | 0 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 128 | 41 | 6 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 40 | 3 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 130 | 66 | 3 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 79 | 1 | 0 |
| 7 | iampedii/base64.txt | 376 | 37 | 6 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1581 | 106 | 14 | 7 |
| 9 | 0xRadikal/configs.txt | 1326 | 97 | 30 | 9 |
| 10 | 0xRadikal/configs_base64.txt | 7109 | 699 | 6 | 0 |
| 11 | ermaozi/v2ray.txt | 270 | 97 | 1 | 0 |
| 12 | ninjastrikers/all.txt | 2170 | 260 | 3 | 1 |
| 13 | Farid-Karimi/mixed_iran.txt | 624 | 122 | 3 | 2 |
| 14 | liketolivefree/sub.txt | 270 | 153 | 1 | 0 |
| 15 | MhdiTaheri/mix.txt | 328 | 66 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1572 | 642 | 0 | 0 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 773 | 8 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 667 | 3 | 0 | 0 |
| 19 | Pawdroid/sub | 10 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 534 | 4 | 1 | 1 |
| 21 | shabane/merged.txt | 1366 | 66 | 0 | 0 |
| 22 | lanzm/list.b64 | 157 | 5 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 1336 | 291 | 6 | 3 |
| 24 | lagzian/subscription-all.b64 | 55 | 13 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 26 | Mahdi0024/proxies.txt | 592 | 201 | 0 | 0 |
| 27 | acymz/V2.txt | 302 | 33 | 1 | 0 |
| 28 | pourih/pfs_servers.txt | 1270 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 1076 | 149 | 1 | 1 |
| 30 | cbusifabcap/Z.txt | 2159 | 247 | 5 | 4 |
| 31 | wuqb2i4f/mix | 353 | 64 | 0 | 0 |
| 32 | whoahaow/bypass-all.txt | 499 | 99 | 4 | 2 |
| 33 | peasoft/list_raw.txt | 217 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2284 | 933 | 30 | 6 |
| 35 | MustafaBaqer/mix-base64.txt | 6908 | 1110 | 5 | 1 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6698 | 1357 | 2 | 0 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 952 | 70 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 31 | 2 | 0 | 0 |
| 39 | iboxz/mix.txt | 297 | 45 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 6934 | 1038 | 26 | 6 |
| 41 | awesome-vpn/all | 12 | 2 | 0 | 0 |
| 42 | free18/v.txt | 372 | 19 | 2 | 0 |
| 43 | hamedcode/top100.txt | 75 | 0 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 16 | 2 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 60 | 0 | 0 |
| 46 | itsyebekhe/mix | 267 | 67 | 0 | 0 |
| 47 | ripaojiedian/sub | 20 | 9 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 14 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3880 | 74 | 7 | 1 |
| 50 | ssrsub/v2ray | 70 | 35 | 4 | 0 |
| 51 | snakem982/v2ray-2.txt | 51 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 59 | 19 | 1 | 0 |
| 53 | Surfboardv2ray/mixed | 6365 | 9 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 449 | 52 | 13 | 0 |
| 55 | lm705/all_alive.txt | 56 | 1 | 0 | 0 |
| 56 | Kolandone/vless.txt | 47 | 6 | 0 | 0 |
| 57 | nikita29a/1.txt | 5037 | 1477 | 12 | 4 |
| 58 | sakha1370/all_valid_proxies.txt | 5037 | 0 | 0 | 0 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 130 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 95 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 78 | 25 | 0 | 0 |
| 62 | mheidari98/all | 14408 | 2454 | 30 | 7 |
| 63 | Firmfox/subscription-1.txt | 89 | 1 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 230 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 61 | 39 | 1 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 9 | 3 | 0 | 0 |
| 68 | NiREvil/SSTime | 26 | 0 | 0 | 0 |
| | **TOTAL** | **90365** | **13304** | **351** | **114** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
