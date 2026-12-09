# Battle Cats parity: JP 16.0.3 versus EN 16.0.0

| | Ahead | Behind |
|---|---|---|
| Region | jp | en |
| Data version | 16.0.3 (folder `game_data/jp/16.0.3`) | 16.0.0 (folder `game_data/en/16.0.0`) |
| Upstream commit | `b3a701f` | `b3a701f` |
| Commit date (UTC) | 2026-12-08 (date of the commit read; the folder may be older) | 2026-12-08 (date of the commit read; the folder may be older) |

Rows and files listed here are in jp data 16.0.3 (folder game_data/jp/16.0.3, upstream commit b3a701f, committed 2026-12-08 or earlier) but not in en data 16.0.0 (folder game_data/en/16.0.0, upstream commit b3a701f, committed 2026-12-08 or earlier). A gap means one of two things, and this report cannot tell which: the en game has not received it yet, or the en data in the source repository is older than the en game. A date marked "or earlier" is the date of the commit read from the live source: the data was uploaded then or earlier. No date here is a release date. Rows that are exact copies of a family's placeholder row are left out, and so are stand-in units (files that repeat the Cat's values); both rules rest on one source.

IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for jp 15.7.2 (bc-dataset commit `f48d1eb`), shown for every version because IDs do not change; status: registry single-source, suite label single-source.

Full data: `jp_vs_en.json` and its detail files.

## Summary

| Count | Value |
|---|---|
| Units only in jp data | 0 |
| Forms only in jp data (units in both) | 5 |
| Enemies only in jp data | 0 |
| Files only in jp data | 10 |
| Files only in en data | 15 |
| Rows only in jp data (row-keyed files) | 0 |
| Placeholder rows left out | 0 |
| Stand-in units left out | 10 |
| Values of stand-in units left out | 737 |
| Rows only in en data (row-keyed files) | 0 |
| Same row, different value (both have the column) | 336 |
| Same row, column in one region only | 0 |
| Other files whose content differs | 116 |

## Forms only in jp data

A form is new when the unit's form count rises: cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source). A row of a unit file above that count is shown as a row, not as a form.

| unit_id | form | Name |
|---|---|---|
| 471 | 2 | ブラックライスト |
| 472 | 2 | デカネロン |
| 479 | 2 | グミネコソーダ |
| 567 | 2 | 雷電のチビクロプスネコ |
| 746 | 2 | 不殺の流浪人・緋村剣心 |

## Files only in jp data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Day1_ja.tsv` | file_only | 2 |
| `AdjustTrackEventToken_ExternalPurchase_ja.tsv` | file_only | 18 |
| `AdjustTrackEventToken_Gacha_ja.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Invite_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_LegendStageClear_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_ja.tsv` | file_only | 88 |
| `AdjustTrackEventToken_StageClear_ja.tsv` | file_only | 40 |
| `AdjustTrackEventToken_UserRank_ja.tsv` | file_only | 12 |
| `BeaconEventData.csv` | file_only | 1 |
| `BeaconSetting.csv` | file_only | 1 |

## Same row, different value or column in one region only

`(none)` means that region's row does not have the column: its file is narrower, which is a format difference, not a value.

| File | Row | Entity | Column | jp | en |
|---|---|---|---|---|---|
| `unitbuy.csv` | 1 | unit 1 (タンクネコ) | col_1 | `500` | `0` |
| `unitbuy.csv` | 2 | unit 2 (バトルネコ) | col_1 | `2000` | `0` |
| `unitbuy.csv` | 3 | unit 3 (キモネコ) | col_1 | `3000` | `0` |
| `unitbuy.csv` | 26 | unit 26 (ケリ姫) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 27 | unit 27 (ネコひめ) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 28 | unit 28 (ネコカプセル) | col_57 | `0` | `1` |
| `unitbuy.csv` | 29 | unit 29 (マスクオブネコ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 45 | unit 45 (芸者ねこ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 53 | unit 53 (エヴァンジェリスト) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 54 | unit 54 (10式戦車) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 62 | unit 62 (ネコポン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 64 | unit 64 (剣士) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 65 | unit 65 (ウシ姫) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 66 | unit 66 (KHM48) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 67 | unit 67 (チビガウ) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 68 | unit 68 (執行者) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 69 | unit 69 (眠れるケリの美女) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 77 | unit 77 (ドロイド) | col_23 | `10078` | `0` |
| `unitbuy.csv` | 77 | unit 77 (ドロイド) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 82 | unit 82 (ネコ忍者～青～) | col_12 | `0` | `2` |
| `unitbuy.csv` | 82 | unit 82 (ネコ忍者～青～) | col_17 | `0` | `3` |
| `unitbuy.csv` | 82 | unit 82 (ネコ忍者～青～) | col_19 | `0` | `10` |
| `unitbuy.csv` | 82 | unit 82 (ネコ忍者～青～) | col_51 | `0` | `10` |
| `unitbuy.csv` | 82 | unit 82 (ネコ忍者～青～) | col_57 | `0` | `120000` |
| `unitbuy.csv` | 89 | unit 89 (ニムエ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 90 | unit 90 (猿王) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 101 | unit 101 (弱酸性エル) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 102 | unit 102 (レッドマローン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 103 | unit 103 (歌謡にゃんこ) | col_57 | `0` | `110100` |
| `unitbuy.csv` | 110 | unit 110 (セレス) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 111 | unit 111 (ノノ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 112 | unit 112 (オルガ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 113 | unit 113 (ノルン) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 114 | unit 114 (よいち) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 115 | unit 115 (セラム) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 116 | unit 116 (フウ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 117 | unit 117 (アウラ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 118 | unit 118 (レイ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 119 | unit 119 (ワイバーン) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 120 | unit 120 (癒術士) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 121 | unit 121 (メルク) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 133 | unit 133 (ヒカキン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 139 | unit 139 (ネコンドー) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 140 | unit 140 (ふにゅふにゅネコ) | col_57 | `0` | `60200` |
| `unitbuy.csv` | 141 | unit 141 (神様) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 142 | unit 142 (ネコチュートリアル) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 156 | unit 156 (ドラリー剣士) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 157 | unit 157 (ヌボボ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 160 | unit 160 (ユーリンチー) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 161 | unit 161 (狂乱のケリ姫) | col_57 | `0` | `120700` |
| `unitbuy.csv` | 162 | unit 162 (綾小路 翔) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 163 | unit 163 (早乙女 光) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 164 | unit 164 (西園寺 瞳) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 165 | unit 165 (星グランマニエ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 166 | unit 166 (白鳥松竹梅) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 167 | unit 167 (ネコヤンキー) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 178 | unit 178 (極道にゃんこ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 179 | unit 179 (タクヤとユキ) | col_57 | `0` | `90500` |
| `unitbuy.csv` | 180 | unit 180 (謎の少女ユキ) | col_57 | `0` | `90500` |
| `unitbuy.csv` | 181 | unit 181 (ゆきにゃん) | col_57 | `0` | `90500` |
| `unitbuy.csv` | 185 | unit 185 (ハルシュト) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 186 | unit 186 (コーネリア) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 187 | unit 187 (ユーヴェンス) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 188 | unit 188 (ミスティカ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 189 | unit 189 (アロイス) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 190 | unit 190 (シトルイユ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 191 | unit 191 (ティティ) | col_57 | `0` | `90300` |
| `unitbuy.csv` | 192 | unit 192 (山岡実乃里) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 193 | unit 193 (中村奏絵) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 202 | unit 202 (ネコ小籠包) | col_57 | `110200` | `150100` |
| `unitbuy.csv` | 204 | unit 204 (アイルー) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 205 | unit 205 (シェリア【キリン】) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 206 | unit 206 (リオレウス) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 207 | unit 207 (リオレイア) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 208 | unit 208 (キリンネコ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 213 | unit 213 (にゃんこバーガー) | col_57 | `110000` | `0` |
| `unitbuy.csv` | 231 | unit 231 (おでん) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 232 | unit 232 (光の神徒ヴァルキリー) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 233 | unit 233 (神徒ブリュンヒルデ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 234 | unit 234 (神徒スルズ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 235 | unit 235 (豊穣の女神フレイヤ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 236 | unit 236 (軍神オーディン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 248 | unit 248 (死にたてにゃんこ) | col_57 | `0` | `110600` |
| `unitbuy.csv` | 249 | unit 249 (剣士) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 250 | unit 250 (騎馬兵) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 251 | unit 251 (アシュラ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 252 | unit 252 (バトルバルーン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 253 | unit 253 (ドラゴンライダー) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 254 | unit 254 (プリティキャット) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 255 | unit 255 (サイクロプス) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 256 | unit 256 (ゴーレム) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 262 | unit 262 (ニャームス) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 263 | unit 263 (ポチ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 264 | unit 264 (クロミ) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 265 | unit 265 (せつ子) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 266 | unit 266 (ねば～る君) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 270 | unit 270 (狂乱のユキ) | col_57 | `0` | `90500` |
| `unitbuy.csv` | 281 | unit 281 (ふてニャン) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 285 | unit 285 | col_57 | `0` | `-1` |
| `unitbuy.csv` | 288 | unit 288 (鹿目まどか) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 289 | unit 289 (暁美ほむら) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 290 | unit 290 (美樹さやか) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 291 | unit 291 (巴マミ) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 292 | unit 292 (佐倉杏子) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 293 | unit 293 (キュゥべえ) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 294 | unit 294 (ネコまどか) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 295 | unit 295 (ネコほむら) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 296 | unit 296 (ネコさやか) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 297 | unit 297 (ネコマミ) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 298 | unit 298 (ネコ杏子) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 299 | unit 299 (ちびまどか) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 300 | unit 300 (ちびほむら) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 301 | unit 301 (ネコキュゥべえ) | col_57 | `50500` | `80500` |
| `unitbuy.csv` | 309 | unit 309 (ネコ博士) | col_57 | `50600` | `-1` |
| `unitbuy.csv` | 321 | unit 321 (ナゾウサギ) | col_57 | `50800` | `-1` |
| `unitbuy.csv` | 337 | unit 337 (プリンセスケリ姫号) | col_57 | `60000` | `120700` |
| `unitbuy.csv` | 340 | unit 340 (赤髪のゆきにゃん) | col_57 | `60100` | `90500` |
| `unitbuy.csv` | 341 | unit 341 (失われし世界のユキ) | col_57 | `60100` | `90500` |
| `unitbuy.csv` | 342 | unit 342 (ネコまねき) | col_57 | `60100` | `80600` |
| `unitbuy.csv` | 344 | unit 344 (オルトス) | col_57 | `60200` | `90300` |
| `unitbuy.csv` | 345 | unit 345 (ミシェリア) | col_57 | `60200` | `90300` |
| `unitbuy.csv` | 346 | unit 346 (とどめき) | col_57 | `60200` | `90300` |
| `unitbuy.csv` | 347 | unit 347 (ぐでたまにゃんこ) | col_57 | `60200` | `-1` |
| `unitbuy.csv` | 348 | unit 348 (ぐでたまプレート) | col_57 | `60200` | `-1` |
| `unitbuy.csv` | 349 | unit 349 (ぐでぐでプリン) | col_57 | `60200` | `-1` |
| `unitbuy.csv` | 350 | unit 350 (ニセたま軍団) | col_57 | `60200` | `-1` |
| `unitbuy.csv` | 353 | unit 353 (チョコレート) | col_57 | `0` | `-1` |
| `unitbuy.csv` | 356 | unit 356 (ノラ) | col_57 | `60300` | `-1` |
| `unitbuy.csv` | 362 | unit 362 (セイバー) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 363 | unit 363 (遠坂 凛) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 364 | unit 364 (イリヤスフィール) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 365 | unit 365 (アーチャー) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 366 | unit 366 (ランサー) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 367 | unit 367 (ライダー) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 368 | unit 368 (ギルガメッシュ) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 369 | unit 369 (ネコセイバー) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 370 | unit 370 (ネコ桜) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 371 | unit 371 (ネコ凛) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 372 | unit 372 (ネコイリヤ) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 373 | unit 373 (ちび士郎) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 374 | unit 374 (ちび桜) | col_57 | `60600` | `80200` |
| `unitbuy.csv` | 398 | unit 398 (ハニトンくん) | col_57 | `60800` | `-1` |
| `unitbuy.csv` | 422 | unit 422 (太秦萌＆ネコ) | col_57 | `70000` | `-1` |
| `unitbuy.csv` | 423 | unit 423 (松賀咲＆ネコ) | col_57 | `70000` | `-1` |
| `unitbuy.csv` | 424 | unit 424 (小野ミサ＆ネコ) | col_57 | `70000` | `-1` |
| `unitbuy.csv` | 425 | unit 425 (太秦麗＆ネコ) | col_57 | `70000` | `-1` |
| `unitbuy.csv` | 428 | unit 428 (そうまにゃん) | col_57 | `70100` | `90500` |
| `unitbuy.csv` | 429 | unit 429 (オタネコギーク) | col_57 | `70100` | `90500` |
| `unitbuy.csv` | 430 | unit 430 (ぐでネコマシン) | col_57 | `70100` | `-1` |
| `unitbuy.csv` | 434 | unit 434 (白にゃんこ剣士) | col_57 | `70200` | `-1` |
| `unitbuy.csv` | 435 | unit 435 (ちびネコヴァルキリー) | col_57 | `70200` | `70300` |
| `unitbuy.csv` | 440 | unit 440 (ベベ) | col_57 | `70400` | `80500` |
| `unitbuy.csv` | 453 | unit 453 (きたろう) | col_57 | `80100` | `-1` |
| `unitbuy.csv` | 454 | unit 454 (目玉おやじ) | col_57 | `80100` | `-1` |
| `unitbuy.csv` | 466 | unit 466 (ブラックゼウス) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 467 | unit 467 (スーパーゼウス) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 468 | unit 468 (聖フェニックス) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 469 | unit 469 (スーパーデビル) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 470 | unit 470 (サタンマリア) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_23 | `15472` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_25 | `30` | `-1` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_27 | `1000000` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_28 | `37` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_29 | `6` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_30 | `38` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_31 | `6` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_32 | `42` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_33 | `1` | `0` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 471 | unit 471 (ヘラクライスト) | col_59 | `28472` | `0` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_23 | `15473` | `0` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_25 | `30` | `-1` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_27 | `1000000` | `0` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_28 | `35` | `0` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_29 | `3` | `0` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 472 | unit 472 (ネロ魔身) | col_59 | `28473` | `0` |
| `unitbuy.csv` | 473 | unit 473 (ヤマト王子) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 474 | unit 474 (十字架天使) | col_19 | `30` | `20` |
| `unitbuy.csv` | 474 | unit 474 (十字架天使) | col_51 | `30` | `20` |
| `unitbuy.csv` | 474 | unit 474 (十字架天使) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 475 | unit 475 (ネコ若神子) | col_19 | `30` | `20` |
| `unitbuy.csv` | 475 | unit 475 (ネコ若神子) | col_51 | `30` | `20` |
| `unitbuy.csv` | 475 | unit 475 (ネコ若神子) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 476 | unit 476 (ネコデビル) | col_19 | `30` | `20` |
| `unitbuy.csv` | 476 | unit 476 (ネコデビル) | col_51 | `30` | `20` |
| `unitbuy.csv` | 476 | unit 476 (ネコデビル) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 477 | unit 477 (ネコの助) | col_19 | `30` | `20` |
| `unitbuy.csv` | 477 | unit 477 (ネコの助) | col_51 | `30` | `20` |
| `unitbuy.csv` | 477 | unit 477 (ネコの助) | col_57 | `80500` | `90900` |
| `unitbuy.csv` | 479 | unit 479 (グミネコ) | col_57 | `80500` | `-1` |
| `unitbuy.csv` | 480 | unit 480 (ねこ娘) | col_57 | `80500` | `-1` |
| `unitbuy.csv` | 482 | unit 482 (幸せを願った少年ソウマ) | col_57 | `80600` | `90500` |
| `unitbuy.csv` | 483 | unit 483 (カノとソウマ) | col_57 | `80600` | `90500` |
| `unitbuy.csv` | 484 | unit 484 (黒ちびネコヴァルキリー) | col_57 | `90000` | `80900` |
| `unitbuy.csv` | 485 | unit 485 (カレット) | col_57 | `80700` | `120700` |
| `unitbuy.csv` | 486 | unit 486 (ひな) | col_57 | `80700` | `120700` |
| `unitbuy.csv` | 494 | unit 494 (潮風のセーラーカッパー) | col_57 | `80800` | `80700` |
| `unitbuy.csv` | 503 | unit 503 (ネコ２Ｄ) | col_57 | `80900` | `-1` |
| `unitbuy.csv` | 504 | unit 504 (おやじネコ(店主)) | col_57 | `80900` | `150600` |

136 more entries are in `jp_vs_en.json` and its detail files.

## Stand-in units left out

A stand-in unit file repeats the Cat's (unit 0) published values and has no name in this region, so it holds no real unit yet (bc-dataset's placeholder rule, single-source). It is not counted as a new unit. Its rows are left out here, in both regions.

| unit_id | Name (form 0) | Stand-in in jp | Stand-in in en | Values left out |
|---|---|---|---|---|
| 497 | (no name) | yes | no | 116 |
| 498 | (no name) | yes | no | 133 |
| 499 | (no name) | yes | no | 127 |
| 500 | (no name) | yes | no | 127 |
| 740 | (no name) | yes | no | 46 |
| 741 | (no name) | yes | no | 46 |
| 742 | (no name) | yes | no | 40 |
| 743 | (no name) | yes | no | 40 |
| 744 | (no name) | yes | no | 31 |
| 745 | (no name) | yes | no | 31 |

## Files only in en data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Day1_en.tsv` | file_only | 2 |
| `AdjustTrackEventToken_Gacha_de.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_en.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_es.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_fr.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_it.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_th.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Invite_en.tsv` | file_only | 4 |
| `AdjustTrackEventToken_LegendStageClear_en.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_en.tsv` | file_only | 65 |
| `AdjustTrackEventToken_StageClear_en.tsv` | file_only | 79 |
| `AdjustTrackEventToken_UserRank_en.tsv` | file_only | 12 |
| `stageRC030_02.csv` | positional | 25 |
| `stageRS116_01.csv` | positional | 25 |
| `stageRS116_02.csv` | positional | 25 |

---

Game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) which is hosted by [fieryhenry](https://codeberg.org/fieryhenry).

Unofficial fan project. Not affiliated with or endorsed by PONOS Corp. The Battle Cats, its names and its game data are the property of PONOS.
