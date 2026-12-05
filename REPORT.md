# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47530150795
- **Date (UTC):** 2026-12-05 14:27
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 10549 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11311 configs — **alive:** 502 (350 in allowed countries, 152 in other countries skipped)
- **Gemini-OK:** 158 of 350 (192 Gemini-blocked)
- **Quality rejects:** 126 (jitter=70, dl=24, ka=16, up=16) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 1 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **109** configs = **109** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 114 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 25 |
| US 🇺🇸 | 19 |
| NL 🇳🇱 | 16 |
| FR 🇫🇷 | 12 |
| SG 🇸🇬 | 10 |
| FI 🇫🇮 | 9 |
| SE 🇸🇪 | 6 |
| GB 🇬🇧 | 4 |
| AU 🇦🇺 | 3 |
| CH 🇨🇭 | 2 |
| TR 🇹🇷 | 2 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 60 |
| hysteria2 | 28 |
| vless (grpc/reality) | 9 |
| ss-2022 | 8 |
| vless (xhttp/reality) | 2 |
| vmess (tcp/none) | 1 |
| vless (raw/reality) | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 191 | 104 | 37 | 20 |
| 2 | miladtahanian/sub.txt | 219 | 156 | 16 | 9 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 130 | 59 | 6 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 42 | 12 | 2 | 1 |
| 5 | MahanKenway/vless.txt | 129 | 74 | 4 | 0 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 0 | 0 |
| 7 | iampedii/base64.txt | 90 | 35 | 7 | 4 |
| 8 | Au1rxx/v2ray-base64.txt | 1670 | 412 | 64 | 21 |
| 9 | 0xRadikal/configs.txt | 813 | 155 | 41 | 21 |
| 10 | configs_base64.txt | 5955 | 621 | 17 | 5 |
| 11 | ermaozi/v2ray.txt | 284 | 163 | 7 | 1 |
| 12 | ninjastrikers/all.txt | 2291 | 375 | 8 | 2 |
| 13 | Farid-Karimi/mixed_iran.txt | 508 | 104 | 5 | 2 |
| 14 | liketolivefree/sub.txt | 222 | 110 | 2 | 1 |
| 15 | MhdiTaheri/mix.txt | 316 | 60 | 1 | 1 |
| 16 | 10ium/merged_base64 | 1297 | 496 | 15 | 1 |
| 17 | sinavm/mix | 162 | 0 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 288 | 4 | 1 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 341 | 4 | 0 | 0 |
| 20 | Pawdroid/sub | 7 | 2 | 0 | 0 |
| 21 | Twiddllo/result.txt | 810 | 37 | 5 | 2 |
| 22 | shabane/merged.txt | 1501 | 50 | 0 | 0 |
| 23 | lanzm/list.b64 | 108 | 7 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 73 | 4 | 2 |
| 25 | lagzian/subscription-all.b64 | 102 | 11 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 0 | 0 |
| 27 | Mahdi0024/proxies.txt | 91 | 3 | 0 | 0 |
| 28 | acymz/V2.txt | 265 | 9 | 0 | 0 |
| 29 | pourih/pfs_servers.txt | 191 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 561 | 147 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 44 | 22 | 4 | 1 |
| 32 | wuqb2i4f/mix | 316 | 77 | 1 | 0 |
| 33 | whoahaow/bypass-all.txt | 445 | 249 | 29 | 10 |
| 34 | peasoft/list_raw.txt | 226 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 562 | 289 | 17 | 4 |
| 36 | MustafaBaqer/mix-base64.txt | 6799 | 1234 | 7 | 2 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7025 | 1512 | 3 | 2 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 679 | 121 | 1 | 0 |
| 39 | SoliSpirit/sub2.txt | 39 | 6 | 0 | 0 |
| 40 | iboxz/mix.txt | 300 | 47 | 1 | 1 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5412 | 1208 | 47 | 10 |
| 42 | awesome-vpn/all | 12 | 1 | 0 | 0 |
| 43 | free18/v.txt | 205 | 8 | 0 | 0 |
| 44 | hamedcode/top100.txt | 80 | 1 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 3 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 106 | 40 | 0 | 0 |
| 47 | itsyebekhe/mix | 272 | 60 | 0 | 0 |
| 48 | ripaojiedian/sub | 21 | 12 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 4114 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 44 | 13 | 4 | 0 |
| 52 | snakem982/v2ray-2.txt | 58 | 5 | 1 | 0 |
| 53 | luxxuria/ping_tested.txt | 141 | 106 | 8 | 4 |
| 54 | Surfboardv2ray/mixed | 6738 | 9 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 288 | 122 | 18 | 6 |
| 56 | lm705/all_alive.txt | 55 | 41 | 1 | 0 |
| 57 | Kolandone/vless.txt | 0 | 0 | 0 | 0 |
| 58 | nikita29a/1.txt | 4393 | 1618 | 33 | 4 |
| 59 | sakha1370/all_valid_proxies.txt | 4393 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 135 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 91 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 107 | 30 | 3 | 1 |
| 63 | mheidari98/all | 14487 | 3364 | 81 | 17 |
| 64 | Firmfox/subscription-1.txt | 79 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 260 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 288 | 76 | 0 | 0 |
| 67 | shaoyouvip/base64.txt | 0 | 0 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 9 | 2 | 0 | 0 |
| 69 | NiREvil/SSTime | 106 | 0 | 0 | 0 |
| | **TOTAL** | **77630** | **13880** | **502** | **158** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
