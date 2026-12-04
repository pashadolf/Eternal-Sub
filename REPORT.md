# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/47331286830
- **Date (UTC):** 2026-12-04 12:13
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.7

## Funnel

- **No-fingerprint excluded:** 10746 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11825 configs — **alive:** 554 (381 in allowed countries, 173 in other countries skipped)
- **Gemini-OK:** 168 of 381 (213 Gemini-blocked)
- **Quality rejects:** 79 (jitter=34, up=22, dl=17, ka=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **137** configs = **137** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 165 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| DE 🇩🇪 | 37 |
| SG 🇸🇬 | 24 |
| US 🇺🇸 | 23 |
| NL 🇳🇱 | 17 |
| FI 🇫🇮 | 13 |
| FR 🇫🇷 | 9 |
| SE 🇸🇪 | 6 |
| GB 🇬🇧 | 3 |
| TR 🇹🇷 | 3 |
| AU 🇦🇺 | 2 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 56 |
| hysteria2 | 48 |
| ss-2022 | 15 |
| vless (grpc/reality) | 10 |
| vless (xhttp/reality) | 4 |
| vmess (tcp/none) | 1 |
| tuic | 1 |
| vless (raw/reality) | 1 |
| anytls | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 177 | 108 | 31 | 11 |
| 2 | miladtahanian/sub.txt | 203 | 144 | 10 | 8 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 158 | 77 | 10 | 6 |
| 4 | roosterkid/V2RAY_RAW.txt | 35 | 15 | 5 | 2 |
| 5 | MahanKenway/vless.txt | 137 | 66 | 3 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 77 | 1 | 0 |
| 7 | iampedii/base64.txt | 75 | 37 | 8 | 3 |
| 8 | Au1rxx/v2ray-base64.txt | 1633 | 446 | 59 | 21 |
| 9 | 0xRadikal/configs.txt | 762 | 120 | 32 | 16 |
| 10 | configs_base64.txt | 6120 | 842 | 27 | 8 |
| 11 | ermaozi/v2ray.txt | 320 | 241 | 7 | 3 |
| 12 | ninjastrikers/all.txt | 2336 | 384 | 9 | 0 |
| 13 | Farid-Karimi/mixed_iran.txt | 555 | 129 | 2 | 1 |
| 14 | liketolivefree/sub.txt | 222 | 113 | 2 | 0 |
| 15 | MhdiTaheri/mix.txt | 313 | 57 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1336 | 496 | 17 | 1 |
| 17 | sinavm/mix | 129 | 0 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 569 | 3 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 263 | 8 | 1 | 1 |
| 20 | Pawdroid/sub | 5 | 1 | 0 | 0 |
| 21 | Twiddllo/result.txt | 738 | 42 | 3 | 3 |
| 22 | shabane/merged.txt | 1742 | 127 | 5 | 3 |
| 23 | lanzm/list.b64 | 89 | 11 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 74 | 5 | 1 |
| 25 | lagzian/subscription-all.b64 | 97 | 9 | 0 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 4 | 2 | 0 |
| 27 | Mahdi0024/proxies.txt | 581 | 168 | 1 | 1 |
| 28 | acymz/V2.txt | 276 | 53 | 2 | 2 |
| 29 | pourih/pfs_servers.txt | 177 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 858 | 331 | 21 | 1 |
| 31 | cbusifabcap/Z.txt | 36 | 16 | 1 | 0 |
| 32 | wuqb2i4f/mix | 272 | 60 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 521 | 326 | 27 | 9 |
| 34 | peasoft/list_raw.txt | 248 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 515 | 237 | 15 | 4 |
| 36 | MustafaBaqer/mix-base64.txt | 7154 | 1321 | 6 | 0 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 6946 | 1418 | 1 | 0 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 853 | 88 | 2 | 0 |
| 39 | SoliSpirit/sub2.txt | 39 | 7 | 0 | 0 |
| 40 | iboxz/mix.txt | 316 | 46 | 0 | 0 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 6836 | 1949 | 61 | 12 |
| 42 | awesome-vpn/all | 16 | 0 | 0 | 0 |
| 43 | free18/v.txt | 383 | 143 | 5 | 2 |
| 44 | hamedcode/top100.txt | 81 | 3 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 5 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 106 | 42 | 0 | 0 |
| 47 | itsyebekhe/mix | 275 | 61 | 0 | 0 |
| 48 | ripaojiedian/sub | 18 | 12 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 13 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 4092 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 77 | 31 | 7 | 1 |
| 52 | snakem982/v2ray-2.txt | 36 | 7 | 0 | 0 |
| 53 | luxxuria/ping_tested.txt | 71 | 48 | 1 | 0 |
| 54 | Surfboardv2ray/mixed | 6660 | 8 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 199 | 86 | 25 | 13 |
| 56 | lm705/all_alive.txt | 55 | 32 | 7 | 3 |
| 57 | Kolandone/vless.txt | 77 | 16 | 0 | 0 |
| 58 | nikita29a/1.txt | 4312 | 1371 | 42 | 6 |
| 59 | sakha1370/all_valid_proxies.txt | 4312 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 123 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 85 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 82 | 17 | 0 | 0 |
| 63 | mheidari98/all | 14322 | 3274 | 90 | 23 |
| 64 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 266 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 580 | 127 | 1 | 1 |
| 67 | shaoyouvip/base64.txt | 8 | 0 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 5 | 1 | 0 | 0 |
| 69 | NiREvil/SSTime | 34 | 0 | 0 | 0 |
| | **TOTAL** | **80735** | **15156** | **554** | **168** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
