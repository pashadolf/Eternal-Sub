# Github-Gemini — Build Report

- **Run:** https://github.com/pashadolf/Eternal-Sub/actions/runs/46271842902
- **Date (UTC):** 2026-11-29 14:18
- **Duration:** 2 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 7646 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 4851 configs — **alive:** 158 (113 in allowed countries, 45 in other countries skipped)
- **Gemini-OK:** 64 of 113 (49 Gemini-blocked)
- **Quality rejects:** 55 (jitter=30, dl=11, ka=9, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **31** configs = **31** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 25 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| US 🇺🇸 | 8 |
| NL 🇳🇱 | 7 |
| SG 🇸🇬 | 7 |
| DE 🇩🇪 | 6 |
| FI 🇫🇮 | 2 |
| GB 🇬🇧 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 147 | 65 | 33 | 20 |
| 2 | miladtahanian/sub.txt | 263 | 226 | 3 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 63 | 10 | 5 |
| 4 | roosterkid/V2RAY_RAW.txt | 35 | 16 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 148 | 71 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 40 | 13 | 6 | 1 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 425 | 26 | 17 |
| 11 | 0xRadikal/configs.txt | 606 | 135 | 45 | 13 |
| 12 | configs_base64.txt | 5692 | 510 | 12 | 1 |
| 13 | F0rc3Run/proxies.txt | 96 | 4 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 236 | 125 | 1 | 0 |
| 15 | ninjastrikers/all.txt | 2298 | 348 | 13 | 1 |
| 16 | Farid-Karimi/mixed_iran.txt | 458 | 141 | 4 | 0 |
| 17 | liketolivefree/sub.txt | 156 | 84 | 1 | 1 |
| 18 | roosterkid/V2RAY_BASE64.txt | 35 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 274 | 33 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1495 | 581 | 4 | 3 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| | **TOTAL** | **19890** | **5215** | **158** | **64** |

**Subscription:** https://raw.githubusercontent.com/pashadolf/Eternal-Sub/main/Github-Gemini.txt
