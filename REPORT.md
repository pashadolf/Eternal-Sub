# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/48884346367
- **Date (UTC):** 2026-12-11 22:03
- **Duration:** 5 min
- **Xray core:** v26.11.9
- **Sing-box core:** v1.14.9

## Funnel

- **No-fingerprint excluded:** 11071 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 11952 configs — **alive:** 373 (261 in allowed countries, 112 in other countries skipped)
- **Gemini-OK:** 139 of 261 (122 Gemini-blocked)
- **Quality rejects:** 51 (jitter=26, dl=19, up=3, ka=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 1 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **118** configs = **118** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 91 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 31 |
| DE 🇩🇪 | 27 |
| NL 🇳🇱 | 18 |
| GB 🇬🇧 | 8 |
| SE 🇸🇪 | 7 |
| SG 🇸🇬 | 7 |
| FI 🇫🇮 | 6 |
| FR 🇫🇷 | 5 |
| TR 🇹🇷 | 4 |
| CH 🇨🇭 | 2 |
| AU 🇦🇺 | 2 |
| CA 🇨🇦 | 1 |

## Protocols in sub

| Protocol / Transport | Count |
|---|---|
| vless (tcp/reality) | 49 |
| hysteria2 | 36 |
| anytls | 16 |
| ss-2022 | 7 |
| vless (grpc/reality) | 6 |
| vless (xhttp/reality) | 4 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 133 | 81 | 40 | 16 |
| 2 | miladtahanian/sub.txt | 685 | 618 | 10 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 131 | 63 | 4 | 1 |
| 4 | roosterkid/V2RAY_RAW.txt | 30 | 13 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 123 | 70 | 5 | 2 |
| 6 | luckylukam/configs_tested.txt | 127 | 78 | 1 | 0 |
| 7 | iampedii/base64.txt | 99 | 42 | 3 | 2 |
| 8 | Au1rxx/v2ray-base64.txt | 211 | 86 | 13 | 3 |
| 9 | 0xRadikal/configs.txt | 639 | 108 | 32 | 12 |
| 10 | configs_base64.txt | 5815 | 589 | 13 | 4 |
| 11 | ermaozi/v2ray.txt | 47 | 36 | 0 | 0 |
| 12 | ninjastrikers/all.txt | 2310 | 404 | 18 | 5 |
| 13 | Farid-Karimi/mixed_iran.txt | 620 | 128 | 4 | 1 |
| 14 | liketolivefree/sub.txt | 65 | 48 | 0 | 0 |
| 15 | MhdiTaheri/mix.txt | 316 | 65 | 0 | 0 |
| 16 | 10ium/merged_base64 | 1581 | 619 | 2 | 1 |
| 17 | sinavm/mix | 147 | 1 | 0 | 0 |
| 18 | 4n0nymou3/proxy_configs_tested.txt | 267 | 5 | 0 | 0 |
| 19 | Danialsamadi/AllConfigsSub.txt | 271 | 4 | 1 | 0 |
| 20 | Pawdroid/sub | 4 | 1 | 0 | 0 |
| 21 | Twiddllo/result.txt | 567 | 12 | 0 | 0 |
| 22 | shabane/merged.txt | 1711 | 92 | 1 | 0 |
| 23 | lanzm/list.b64 | 112 | 7 | 0 | 0 |
| 24 | BlueKnightNet/BlueKnight.txt | 246 | 100 | 1 | 0 |
| 25 | lagzian/subscription-all.b64 | 89 | 15 | 1 | 0 |
| 26 | hello-world-1989/end-gfw-free | 4 | 3 | 1 | 0 |
| 27 | Mahdi0024/proxies.txt | 87 | 4 | 0 | 0 |
| 28 | acymz/V2.txt | 261 | 153 | 4 | 3 |
| 29 | pourih/pfs_servers.txt | 133 | 0 | 0 | 0 |
| 30 | ShatakVPN/all.txt | 513 | 150 | 1 | 1 |
| 31 | cbusifabcap/Z.txt | 114 | 43 | 22 | 10 |
| 32 | wuqb2i4f/mix | 268 | 56 | 0 | 0 |
| 33 | whoahaow/bypass-all.txt | 117 | 51 | 6 | 0 |
| 34 | peasoft/list_raw.txt | 235 | 0 | 0 | 0 |
| 35 | Barabama/merged.txt | 922 | 500 | 26 | 8 |
| 36 | MustafaBaqer/mix-base64.txt | 7923 | 1377 | 3 | 2 |
| 37 | barry-far/All_Configs_base64_Sub.txt | 7052 | 1540 | 0 | 0 |
| 38 | VPN-Subcription-Links/v2ray.config.txt | 485 | 103 | 3 | 2 |
| 39 | SoliSpirit/sub2.txt | 29 | 2 | 0 | 0 |
| 40 | iboxz/mix.txt | 303 | 61 | 7 | 1 |
| 41 | DukeMehdi/All-DukeMehdi-Configs.txt | 5630 | 1251 | 56 | 20 |
| 42 | awesome-vpn/all | 8 | 1 | 0 | 0 |
| 43 | free18/v.txt | 197 | 11 | 0 | 0 |
| 44 | hamedcode/top100.txt | 70 | 0 | 0 | 0 |
| 45 | mahsanet/sub_1.txt | 22 | 7 | 0 | 0 |
| 46 | Q3dlaXpoaQ/cg1.txt | 130 | 36 | 0 | 0 |
| 47 | itsyebekhe/mix | 275 | 63 | 0 | 0 |
| 48 | ripaojiedian/sub | 18 | 11 | 0 | 0 |
| 49 | bin1site1/config.txt | 35 | 14 | 0 | 0 |
| 50 | Surfboardv2ray/converted.txt | 3721 | 0 | 0 | 0 |
| 51 | ssrsub/v2ray | 74 | 28 | 8 | 5 |
| 52 | snakem982/v2ray-2.txt | 42 | 14 | 2 | 0 |
| 53 | luxxuria/ping_tested.txt | 57 | 45 | 14 | 1 |
| 54 | Surfboardv2ray/mixed | 6761 | 13 | 0 | 0 |
| 55 | bobrinaw/working_configs.txt | 145 | 59 | 14 | 7 |
| 56 | lm705/all_alive.txt | 41 | 28 | 1 | 1 |
| 57 | Kolandone/vless.txt | 76 | 15 | 0 | 0 |
| 58 | nikita29a/1.txt | 5153 | 1918 | 26 | 8 |
| 59 | sakha1370/all_valid_proxies.txt | 5153 | 0 | 0 | 0 |
| 60 | youfoundamin/mixed_iran.txt | 254 | 118 | 0 | 0 |
| 61 | Hidashimora/3.1.txt | 255 | 95 | 0 | 0 |
| 62 | zieng2/vless_lite.txt | 75 | 16 | 0 | 0 |
| 63 | mheidari98/all | 14428 | 2817 | 28 | 17 |
| 64 | Firmfox/subscription-1.txt | 83 | 0 | 0 | 0 |
| 65 | mohamadfg-dev/vless.txt | 242 | 0 | 0 | 0 |
| 66 | igareck/WHITE-CIDR-RU-all.txt | 50 | 31 | 2 | 2 |
| 67 | shaoyouvip/base64.txt | 6 | 2 | 0 | 0 |
| 68 | zhuhaiuk/nodes.txt | 6 | 0 | 0 | 0 |
| 69 | NiREvil/SSTime | 97 | 0 | 0 | 0 |
| | **TOTAL** | **77896** | **13921** | **373** | **139** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
