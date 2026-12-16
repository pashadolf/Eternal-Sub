# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/49839689875
- **Date (UTC):** 2026-12-16 16:04
- **Duration:** 6 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 12184 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11968 configs — **alive:** 488 (323 in allowed countries, 165 in other countries skipped)
- **Gemini-OK:** 181 of 323 (142 Gemini-blocked)
- **Quality rejects:** 127 (jitter=56, dl=36, ka=29, up=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise check:** 1 config excluded (checked 140 unique IPs — 24 clean, 115 API/rate-limit errors)
- **In sub:** **119** configs = **119** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 76 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 37 |
| DE 🇩🇪 | 25 |
| US 🇺🇸 | 20 |
| SG 🇸🇬 | 10 |
| FR 🇫🇷 | 9 |
| FI 🇫🇮 | 7 |
| SE 🇸🇪 | 4 |
| GB 🇬🇧 | 3 |
| CH 🇨🇭 | 3 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 73 |
| hysteria2 | 24 |
| vless (grpc/reality) | 11 |
| anytls | 6 |
| vless (xhttp/reality) | 3 |
| vmess (ws/none) | 1 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 155 | 75 | 20 | 9 |
| 2 | miladtahanian/sub.txt | 190 | 114 | 16 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 125 | 43 | 15 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 37 | 8 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 135 | 73 | 5 | 3 |
| 6 | luckylukam/configs_tested.txt | 127 | 80 | 1 | 0 |
| 7 | iampedii/base64.txt | 203 | 33 | 5 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1756 | 367 | 55 | 26 |
| 9 | 0xRadikal/configs.txt | 738 | 85 | 47 | 18 |
| 10 | 0xRadikal/configs_base64.txt | 6538 | 648 | 22 | 6 |
| 11 | ermaozi/v2ray.txt | 268 | 111 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2224 | 319 | 8 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 584 | 147 | 2 | 1 |
| 14 | liketolivefree/sub.txt | 270 | 143 | 5 | 3 |
| 15 | MhdiTaheri/mix.txt | 302 | 64 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1545 | 630 | 1 | 1 |
| 17 | 4n0nymou3/proxy_configs_tested.txt | 492 | 6 | 0 | 0 |
| 18 | Danialsamadi/AllConfigsSub.txt | 490 | 5 | 0 | 0 |
| 19 | Pawdroid/sub | 4 | 0 | 0 | 0 |
| 20 | Twiddllo/result.txt | 350 | 7 | 1 | 1 |
| 21 | shabane/merged.txt | 1366 | 39 | 4 | 2 |
| 22 | lanzm/list.b64 | 123 | 5 | 0 | 0 |
| 23 | BlueKnightNet/BlueKnight.txt | 242 | 91 | 1 | 1 |
| 24 | lagzian/subscription-all.b64 | 110 | 34 | 0 | 0 |
| 25 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 26 | Mahdi0024/proxies.txt | 182 | 2 | 0 | 0 |
| 27 | acymz/V2.txt | 269 | 7 | 0 | 0 |
| 28 | pourih/pfs_servers.txt | 155 | 0 | 0 | 0 |
| 29 | ShatakVPN/all.txt | 716 | 148 | 1 | 1 |
| 30 | cbusifabcap/Z.txt | 162 | 4 | 0 | 0 |
| 31 | wuqb2i4f/mix | 381 | 82 | 1 | 0 |
| 32 | whoahaow/bypass-all.txt | 320 | 137 | 23 | 6 |
| 33 | peasoft/list_raw.txt | 234 | 0 | 0 | 0 |
| 34 | Barabama/merged.txt | 2130 | 1144 | 52 | 15 |
| 35 | MustafaBaqer/mix-base64.txt | 7133 | 1325 | 5 | 2 |
| 36 | barry-far/All_Configs_base64_Sub.txt | 6663 | 1393 | 4 | 0 |
| 37 | VPN-Subcription-Links/v2ray.config.txt | 701 | 110 | 0 | 0 |
| 38 | SoliSpirit/sub2.txt | 25 | 1 | 0 | 0 |
| 39 | iboxz/mix.txt | 297 | 43 | 0 | 0 |
| 40 | DukeMehdi/All-DukeMehdi-Configs.txt | 7028 | 1898 | 48 | 9 |
| 41 | awesome-vpn/all | 11 | 0 | 0 | 0 |
| 42 | free18/v.txt | 188 | 20 | 0 | 0 |
| 43 | hamedcode/top100.txt | 72 | 1 | 0 | 0 |
| 44 | mahsanet/sub_1.txt | 18 | 1 | 0 | 0 |
| 45 | Q3dlaXpoaQ/cg1.txt | 126 | 48 | 1 | 0 |
| 46 | itsyebekhe/mix | 264 | 66 | 0 | 0 |
| 47 | ripaojiedian/sub | 18 | 11 | 0 | 0 |
| 48 | bin1site1/config.txt | 33 | 13 | 0 | 0 |
| 49 | Surfboardv2ray/converted.txt | 3835 | 0 | 0 | 0 |
| 50 | ssrsub/v2ray | 70 | 33 | 4 | 0 |
| 51 | snakem982/v2ray-2.txt | 43 | 0 | 0 | 0 |
| 52 | luxxuria/ping_tested.txt | 82 | 39 | 7 | 4 |
| 53 | Surfboardv2ray/mixed | 6375 | 9 | 0 | 0 |
| 54 | bobrinaw/working_configs.txt | 430 | 150 | 84 | 37 |
| 55 | lm705/all_alive.txt | 67 | 35 | 3 | 2 |
| 56 | Kolandone/vless.txt | 120 | 15 | 0 | 0 |
| 57 | nikita29a/1.txt | 4803 | 1313 | 10 | 2 |
| 58 | sakha1370/all_valid_proxies.txt | 4969 | 104 | 4 | 2 |
| 59 | youfoundamin/mixed_iran.txt | 253 | 125 | 0 | 0 |
| 60 | Hidashimora/3.1.txt | 254 | 97 | 0 | 0 |
| 61 | zieng2/vless_lite.txt | 81 | 9 | 0 | 0 |
| 62 | mheidari98/all | 14609 | 2816 | 33 | 18 |
| 63 | Firmfox/subscription-1.txt | 79 | 1 | 0 | 0 |
| 64 | mohamadfg-dev/vless.txt | 254 | 0 | 0 | 0 |
| 65 | igareck/WHITE-CIDR-RU-all.txt | 152 | 32 | 0 | 0 |
| 66 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 67 | zhuhaiuk/nodes.txt | 5 | 1 | 0 | 0 |
| 68 | NiREvil/SSTime | 31 | 0 | 0 | 0 |
| | **TOTAL** | **82022** | **14366** | **488** | **181** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
