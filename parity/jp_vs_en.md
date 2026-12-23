# Battle Cats parity: JP 16.1.0 versus EN 16.0.0

| | Ahead | Behind |
|---|---|---|
| Region | jp | en |
| Data version | 16.1.0 (folder `game_data/jp/16.1.0`) | 16.0.0 (folder `game_data/en/16.0.0`) |
| Upstream commit | `e7e23f5` | `e7e23f5` |
| Commit date (UTC) | 2026-12-14 (date of the commit read; the folder may be older) | 2026-12-14 (date of the commit read; the folder may be older) |

Rows and files listed here are in jp data 16.1.0 (folder game_data/jp/16.1.0, upstream commit e7e23f5, committed 2026-12-14 or earlier) but not in en data 16.0.0 (folder game_data/en/16.0.0, upstream commit e7e23f5, committed 2026-12-14 or earlier). A gap means one of two things, and this report cannot tell which: the en game has not received it yet, or the en data in the source repository is older than the en game. A date marked "or earlier" is the date of the commit read from the live source: the data was uploaded then or earlier. No date here is a release date. Rows that are exact copies of a family's placeholder row are left out, and so are stand-in units (files that repeat the Cat's values); both rules rest on one source.

IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for jp 16.1.0 (bc-dataset commit `7b1d9fa`), shown for every version because IDs do not change; status: registry single-source, suite label single-source.

Full data: `jp_vs_en.json` and its detail files.

## Summary

| Count | Value |
|---|---|
| Units only in jp data | 4 |
| Forms only in jp data (units in both) | 6 |
| Enemies only in jp data | 4 |
| Files only in jp data | 87 |
| Files only in en data | 15 |
| Rows only in jp data (row-keyed files) | 12 |
| Placeholder rows left out | 0 |
| Stand-in units left out | 10 |
| Values of stand-in units left out | 737 |
| Rows only in en data (row-keyed files) | 0 |
| Same row, different value (both have the column) | 353 |
| Same row, column in one region only | 3319 |
| Other files whose content differs | 140 |

## Units only in jp data

| unit_id | Name (form 0) | Evidence |
|---|---|---|
| 888 | 幼獣アル | unit889.csv only in jp; unitbuy.csv row 888 only in jp; unitlevel.csv row 888 only in jp |
| 889 | 恋慕の狐娘ヒメユリ | unit890.csv only in jp; unitbuy.csv row 889 only in jp; unitlevel.csv row 889 only in jp |
| 890 | チョコボックスネコ | unit891.csv only in jp; unitbuy.csv row 890 only in jp; unitlevel.csv row 890 only in jp |
| 891 | ネコ大根 | unit892.csv only in jp; unitbuy.csv row 891 only in jp; unitlevel.csv row 891 only in jp |

## Forms only in jp data

A form is new when the unit's form count rises: cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source). A row of a unit file above that count is shown as a row, not as a form.

| unit_id | form | Name |
|---|---|---|
| 451 | 2 | 巨大神機ビッグバンベンケイ |
| 471 | 2 | ブラックライスト |
| 472 | 2 | デカネロン |
| 479 | 2 | グミネコソーダ |
| 567 | 2 | 雷電のチビクロプスネコ |
| 746 | 2 | 不殺の流浪人・緋村剣心 |

## Enemies only in jp data

| enemy_id | Name |
|---|---|
| 800 | リスポーン |
| 801 | 未わんこ |
| 802 | チョコボックスネコ |
| 803 | (no name) |

## Files only in jp data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Day1_ja.tsv` | file_only | 2 |
| `AdjustTrackEventToken_ExternalPurchase_ja.tsv` | file_only | 18 |
| `AdjustTrackEventToken_Gacha_ja.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Invite_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_LegendStageClear_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_ja.tsv` | file_only | 89 |
| `AdjustTrackEventToken_StageClear_ja.tsv` | file_only | 40 |
| `AdjustTrackEventToken_UserRank_ja.tsv` | file_only | 12 |
| `BeaconEventData.csv` | file_only | 1 |
| `BeaconSetting.csv` | file_only | 1 |
| `MapStageDataA_082.csv` | positional | 12 |
| `MapStageDataND_038.csv` | positional | 8 |
| `MapStageDataND_039.csv` | positional | 8 |
| `MapStageDataRE_082.csv` | positional | 6 |
| `MapStageDataRE_083.csv` | positional | 6 |
| `MapStageDataSR_030.csv` | positional | 7 |
| `MapStageDataSR_031.csv` | positional | 7 |
| `MapStageDataS_437.csv` | positional | 6 |
| `MapStageDataS_438.csv` | positional | 8 |
| `MapStageDataS_439.csv` | positional | 3 |
| `MapStageDataS_440.csv` | positional | 3 |
| `MapStageDataS_441.csv` | positional | 3 |
| `MapStageDataS_442.csv` | positional | 3 |
| `MapStageDataS_443.csv` | positional | 7 |
| `stageEX082_00.csv` | positional | 13 |
| `stageEX082_01.csv` | positional | 26 |
| `stageEX082_02.csv` | positional | 25 |
| `stageEX082_03.csv` | positional | 14 |
| `stageEX083_00.csv` | positional | 25 |
| `stageEX083_01.csv` | positional | 28 |
| `stageEX083_02.csv` | positional | 23 |
| `stageEX083_03.csv` | positional | 21 |
| `stageRA082_00.csv` | positional | 20 |
| `stageRA082_01.csv` | positional | 20 |
| `stageRA082_02.csv` | positional | 20 |
| `stageRA082_03.csv` | positional | 20 |
| `stageRA082_04.csv` | positional | 20 |
| `stageRA082_05.csv` | positional | 22 |
| `stageRA082_06.csv` | positional | 20 |
| `stageRA082_07.csv` | positional | 20 |
| `stageRA082_08.csv` | positional | 20 |
| `stageRA082_09.csv` | positional | 20 |
| `stageRND038_00.csv` | positional | 10 |
| `stageRND038_01.csv` | positional | 28 |
| `stageRND038_02.csv` | positional | 11 |
| `stageRND038_03.csv` | positional | 22 |
| `stageRND038_04.csv` | positional | 10 |
| `stageRND038_05.csv` | positional | 30 |
| `stageRND039_00.csv` | positional | 12 |
| `stageRND039_01.csv` | positional | 29 |
| `stageRND039_02.csv` | positional | 12 |
| `stageRND039_03.csv` | positional | 12 |
| `stageRND039_04.csv` | positional | 12 |
| `stageRND039_05.csv` | positional | 12 |
| `stageRS437_00.csv` | positional | 20 |
| `stageRS437_01.csv` | positional | 12 |
| `stageRS437_02.csv` | positional | 28 |
| `stageRS437_03.csv` | positional | 28 |
| `stageRS438_00.csv` | positional | 4 |
| `stageRS438_01.csv` | positional | 4 |
| `stageRS438_02.csv` | positional | 4 |
| `stageRS438_03.csv` | positional | 4 |
| `stageRS438_04.csv` | positional | 4 |
| `stageRS438_05.csv` | positional | 4 |
| `stageRS439_00.csv` | positional | 20 |
| `stageRS440_00.csv` | positional | 7 |
| `stageRS441_00.csv` | positional | 7 |
| `stageRS442_00.csv` | positional | 7 |
| `stageRS443_00.csv` | positional | 20 |
| `stageRS443_01.csv` | positional | 20 |
| `stageRS443_02.csv` | positional | 20 |
| `stageRS443_03.csv` | positional | 20 |
| `stageRS443_04.csv` | positional | 20 |
| `stageRSR030_00.csv` | positional | 26 |
| `stageRSR030_01.csv` | positional | 25 |
| `stageRSR030_02.csv` | positional | 30 |
| `stageRSR030_03.csv` | positional | 22 |
| `stageRSR030_04.csv` | positional | 27 |
| `stageRSR031_00.csv` | positional | 26 |
| `stageRSR031_01.csv` | positional | 29 |
| `stageRSR031_02.csv` | positional | 26 |
| `stageRSR031_03.csv` | positional | 26 |
| `stageRSR031_04.csv` | positional | 24 |
| `unit889.csv` | keyed | 3 |
| `unit890.csv` | keyed | 3 |
| `unit891.csv` | keyed | 3 |
| `unit892.csv` | keyed | 3 |

## Rows only in jp data

| File | Row | Entity | Values |
|---|---|---|---|
| `t_unit.csv` | 802 | enemy 800 (リスポーン) | `25000,4,44,2500,0,110,70,0,320,0,0,1` and 105 more |
| `t_unit.csv` | 803 | enemy 801 (未わんこ) | `3000,3,25,600,0,110,150,0,320,0,0,0` and 105 more |
| `t_unit.csv` | 804 | enemy 802 (チョコボックスネコ) | `20,1,10,15,200,100,385,0,320,0,0,0` and 105 more |
| `t_unit.csv` | 805 | enemy 803 | `10,1,0,1,500,50,0,0,320,0,0,0` and 105 more |
| `unitbuy.csv` | 888 | unit 888 (幼獣アル) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 889 | unit 889 (恋慕の狐娘ヒメユリ) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 890 | unit 890 (チョコボックスネコ) | `0,0,300,500,1400,2600,4100,5900,8000,10400,13100,16100` and 51 more |
| `unitbuy.csv` | 891 | unit 891 (ネコ大根) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitlevel.csv` | 888 | unit 888 (幼獣アル) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 889 | unit 889 (恋慕の狐娘ヒメユリ) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 890 | unit 890 (チョコボックスネコ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 891 | unit 891 (ネコ大根) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |

## Same row, different value or column in one region only

`(none)` means that region's row does not have the column: its file is narrower, which is a format difference, not a value.

| File | Row | Entity | Column | jp | en |
|---|---|---|---|---|---|
| `t_unit.csv` | 0 |  | col_113 | `0` | (none) |
| `t_unit.csv` | 0 |  | col_114 | `-1` | (none) |
| `t_unit.csv` | 0 |  | col_115 | `0` | (none) |
| `t_unit.csv` | 0 |  | col_116 | `0` | (none) |
| `t_unit.csv` | 1 |  | col_113 | `0` | (none) |
| `t_unit.csv` | 1 |  | col_114 | `-1` | (none) |
| `t_unit.csv` | 1 |  | col_115 | `0` | (none) |
| `t_unit.csv` | 1 |  | col_116 | `0` | (none) |
| `t_unit.csv` | 2 | enemy 0 (わんこ) | col_113 | `0` | (none) |
| `t_unit.csv` | 2 | enemy 0 (わんこ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 2 | enemy 0 (わんこ) | col_115 | `0` | (none) |
| `t_unit.csv` | 2 | enemy 0 (わんこ) | col_116 | `0` | (none) |
| `t_unit.csv` | 3 | enemy 1 (にょろ) | col_113 | `0` | (none) |
| `t_unit.csv` | 3 | enemy 1 (にょろ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 3 | enemy 1 (にょろ) | col_115 | `0` | (none) |
| `t_unit.csv` | 3 | enemy 1 (にょろ) | col_116 | `0` | (none) |
| `t_unit.csv` | 4 | enemy 2 (例のヤツ) | col_113 | `0` | (none) |
| `t_unit.csv` | 4 | enemy 2 (例のヤツ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 4 | enemy 2 (例のヤツ) | col_115 | `0` | (none) |
| `t_unit.csv` | 4 | enemy 2 (例のヤツ) | col_116 | `0` | (none) |
| `t_unit.csv` | 5 | enemy 3 (カバちゃん) | col_113 | `0` | (none) |
| `t_unit.csv` | 5 | enemy 3 (カバちゃん) | col_114 | `-1` | (none) |
| `t_unit.csv` | 5 | enemy 3 (カバちゃん) | col_115 | `0` | (none) |
| `t_unit.csv` | 5 | enemy 3 (カバちゃん) | col_116 | `0` | (none) |
| `t_unit.csv` | 6 | enemy 4 (ブタヤロウ) | col_113 | `0` | (none) |
| `t_unit.csv` | 6 | enemy 4 (ブタヤロウ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 6 | enemy 4 (ブタヤロウ) | col_115 | `0` | (none) |
| `t_unit.csv` | 6 | enemy 4 (ブタヤロウ) | col_116 | `0` | (none) |
| `t_unit.csv` | 7 | enemy 5 (ジャッキー・ペン) | col_113 | `0` | (none) |
| `t_unit.csv` | 7 | enemy 5 (ジャッキー・ペン) | col_114 | `-1` | (none) |
| `t_unit.csv` | 7 | enemy 5 (ジャッキー・ペン) | col_115 | `0` | (none) |
| `t_unit.csv` | 7 | enemy 5 (ジャッキー・ペン) | col_116 | `0` | (none) |
| `t_unit.csv` | 8 | enemy 6 (ゴリさん) | col_113 | `0` | (none) |
| `t_unit.csv` | 8 | enemy 6 (ゴリさん) | col_114 | `-1` | (none) |
| `t_unit.csv` | 8 | enemy 6 (ゴリさん) | col_115 | `0` | (none) |
| `t_unit.csv` | 8 | enemy 6 (ゴリさん) | col_116 | `0` | (none) |
| `t_unit.csv` | 9 | enemy 7 (メェメェ) | col_113 | `0` | (none) |
| `t_unit.csv` | 9 | enemy 7 (メェメェ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 9 | enemy 7 (メェメェ) | col_115 | `0` | (none) |
| `t_unit.csv` | 9 | enemy 7 (メェメェ) | col_116 | `0` | (none) |
| `t_unit.csv` | 10 | enemy 8 (ゴマさま) | col_113 | `0` | (none) |
| `t_unit.csv` | 10 | enemy 8 (ゴマさま) | col_114 | `-1` | (none) |
| `t_unit.csv` | 10 | enemy 8 (ゴマさま) | col_115 | `0` | (none) |
| `t_unit.csv` | 10 | enemy 8 (ゴマさま) | col_116 | `0` | (none) |
| `t_unit.csv` | 11 | enemy 9 (パオン) | col_113 | `0` | (none) |
| `t_unit.csv` | 11 | enemy 9 (パオン) | col_114 | `-1` | (none) |
| `t_unit.csv` | 11 | enemy 9 (パオン) | col_115 | `0` | (none) |
| `t_unit.csv` | 11 | enemy 9 (パオン) | col_116 | `0` | (none) |
| `t_unit.csv` | 12 | enemy 10 (カ・ンガリュ) | col_113 | `0` | (none) |
| `t_unit.csv` | 12 | enemy 10 (カ・ンガリュ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 12 | enemy 10 (カ・ンガリュ) | col_115 | `0` | (none) |
| `t_unit.csv` | 12 | enemy 10 (カ・ンガリュ) | col_116 | `0` | (none) |
| `t_unit.csv` | 13 | enemy 11 (一角くん) | col_113 | `0` | (none) |
| `t_unit.csv` | 13 | enemy 11 (一角くん) | col_114 | `-1` | (none) |
| `t_unit.csv` | 13 | enemy 11 (一角くん) | col_115 | `0` | (none) |
| `t_unit.csv` | 13 | enemy 11 (一角くん) | col_116 | `0` | (none) |
| `t_unit.csv` | 14 | enemy 12 (クマ先生) | col_113 | `0` | (none) |
| `t_unit.csv` | 14 | enemy 12 (クマ先生) | col_114 | `-1` | (none) |
| `t_unit.csv` | 14 | enemy 12 (クマ先生) | col_115 | `0` | (none) |
| `t_unit.csv` | 14 | enemy 12 (クマ先生) | col_116 | `0` | (none) |
| `t_unit.csv` | 15 | enemy 13 (ワニック) | col_113 | `0` | (none) |
| `t_unit.csv` | 15 | enemy 13 (ワニック) | col_114 | `-1` | (none) |
| `t_unit.csv` | 15 | enemy 13 (ワニック) | col_115 | `0` | (none) |
| `t_unit.csv` | 15 | enemy 13 (ワニック) | col_116 | `0` | (none) |
| `t_unit.csv` | 16 | enemy 14 (ウサ銀) | col_113 | `0` | (none) |
| `t_unit.csv` | 16 | enemy 14 (ウサ銀) | col_114 | `-1` | (none) |
| `t_unit.csv` | 16 | enemy 14 (ウサ銀) | col_115 | `0` | (none) |
| `t_unit.csv` | 16 | enemy 14 (ウサ銀) | col_116 | `0` | (none) |
| `t_unit.csv` | 17 | enemy 15 (リッスントゥミー) | col_113 | `0` | (none) |
| `t_unit.csv` | 17 | enemy 15 (リッスントゥミー) | col_114 | `-1` | (none) |
| `t_unit.csv` | 17 | enemy 15 (リッスントゥミー) | col_115 | `0` | (none) |
| `t_unit.csv` | 17 | enemy 15 (リッスントゥミー) | col_116 | `0` | (none) |
| `t_unit.csv` | 18 | enemy 16 (ブラックマ) | col_113 | `0` | (none) |
| `t_unit.csv` | 18 | enemy 16 (ブラックマ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 18 | enemy 16 (ブラックマ) | col_115 | `0` | (none) |
| `t_unit.csv` | 18 | enemy 16 (ブラックマ) | col_116 | `0` | (none) |
| `t_unit.csv` | 19 | enemy 17 (赤羅我王) | col_113 | `0` | (none) |
| `t_unit.csv` | 19 | enemy 17 (赤羅我王) | col_114 | `-1` | (none) |
| `t_unit.csv` | 19 | enemy 17 (赤羅我王) | col_115 | `0` | (none) |
| `t_unit.csv` | 19 | enemy 17 (赤羅我王) | col_116 | `0` | (none) |
| `t_unit.csv` | 20 | enemy 18 (カオル君) | col_113 | `0` | (none) |
| `t_unit.csv` | 20 | enemy 18 (カオル君) | col_114 | `-1` | (none) |
| `t_unit.csv` | 20 | enemy 18 (カオル君) | col_115 | `0` | (none) |
| `t_unit.csv` | 20 | enemy 18 (カオル君) | col_116 | `0` | (none) |
| `t_unit.csv` | 21 | enemy 19 | col_113 | `0` | (none) |
| `t_unit.csv` | 21 | enemy 19 | col_114 | `-1` | (none) |
| `t_unit.csv` | 21 | enemy 19 | col_115 | `0` | (none) |
| `t_unit.csv` | 21 | enemy 19 | col_116 | `0` | (none) |
| `t_unit.csv` | 22 | enemy 20 | col_113 | `0` | (none) |
| `t_unit.csv` | 22 | enemy 20 | col_114 | `-1` | (none) |
| `t_unit.csv` | 22 | enemy 20 | col_115 | `0` | (none) |
| `t_unit.csv` | 22 | enemy 20 | col_116 | `0` | (none) |
| `t_unit.csv` | 23 | enemy 21 (カンバン娘) | col_113 | `0` | (none) |
| `t_unit.csv` | 23 | enemy 21 (カンバン娘) | col_114 | `-1` | (none) |
| `t_unit.csv` | 23 | enemy 21 (カンバン娘) | col_115 | `0` | (none) |
| `t_unit.csv` | 23 | enemy 21 (カンバン娘) | col_116 | `0` | (none) |
| `t_unit.csv` | 24 | enemy 22 (ガガガガ) | col_113 | `0` | (none) |
| `t_unit.csv` | 24 | enemy 22 (ガガガガ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 24 | enemy 22 (ガガガガ) | col_115 | `0` | (none) |
| `t_unit.csv` | 24 | enemy 22 (ガガガガ) | col_116 | `0` | (none) |
| `t_unit.csv` | 25 | enemy 23 (悪の帝王 ニャンダム) | col_113 | `0` | (none) |
| `t_unit.csv` | 25 | enemy 23 (悪の帝王 ニャンダム) | col_114 | `-1` | (none) |
| `t_unit.csv` | 25 | enemy 23 (悪の帝王 ニャンダム) | col_115 | `0` | (none) |
| `t_unit.csv` | 25 | enemy 23 (悪の帝王 ニャンダム) | col_116 | `0` | (none) |
| `t_unit.csv` | 26 | enemy 24 (ぶんぶん先生) | col_113 | `0` | (none) |
| `t_unit.csv` | 26 | enemy 24 (ぶんぶん先生) | col_114 | `-1` | (none) |
| `t_unit.csv` | 26 | enemy 24 (ぶんぶん先生) | col_115 | `0` | (none) |
| `t_unit.csv` | 26 | enemy 24 (ぶんぶん先生) | col_116 | `0` | (none) |
| `t_unit.csv` | 27 | enemy 25 | col_113 | `0` | (none) |
| `t_unit.csv` | 27 | enemy 25 | col_114 | `-1` | (none) |
| `t_unit.csv` | 27 | enemy 25 | col_115 | `0` | (none) |
| `t_unit.csv` | 27 | enemy 25 | col_116 | `0` | (none) |
| `t_unit.csv` | 28 | enemy 26 | col_113 | `0` | (none) |
| `t_unit.csv` | 28 | enemy 26 | col_114 | `-1` | (none) |
| `t_unit.csv` | 28 | enemy 26 | col_115 | `0` | (none) |
| `t_unit.csv` | 28 | enemy 26 | col_116 | `0` | (none) |
| `t_unit.csv` | 29 | enemy 27 | col_113 | `0` | (none) |
| `t_unit.csv` | 29 | enemy 27 | col_114 | `-1` | (none) |
| `t_unit.csv` | 29 | enemy 27 | col_115 | `0` | (none) |
| `t_unit.csv` | 29 | enemy 27 | col_116 | `0` | (none) |
| `t_unit.csv` | 30 | enemy 28 | col_113 | `0` | (none) |
| `t_unit.csv` | 30 | enemy 28 | col_114 | `-1` | (none) |
| `t_unit.csv` | 30 | enemy 28 | col_115 | `0` | (none) |
| `t_unit.csv` | 30 | enemy 28 | col_116 | `0` | (none) |
| `t_unit.csv` | 31 | enemy 29 | col_113 | `0` | (none) |
| `t_unit.csv` | 31 | enemy 29 | col_114 | `-1` | (none) |
| `t_unit.csv` | 31 | enemy 29 | col_115 | `0` | (none) |
| `t_unit.csv` | 31 | enemy 29 | col_116 | `0` | (none) |
| `t_unit.csv` | 32 | enemy 30 | col_113 | `0` | (none) |
| `t_unit.csv` | 32 | enemy 30 | col_114 | `-1` | (none) |
| `t_unit.csv` | 32 | enemy 30 | col_115 | `0` | (none) |
| `t_unit.csv` | 32 | enemy 30 | col_116 | `0` | (none) |
| `t_unit.csv` | 33 | enemy 31 (師匠) | col_113 | `0` | (none) |
| `t_unit.csv` | 33 | enemy 31 (師匠) | col_114 | `-1` | (none) |
| `t_unit.csv` | 33 | enemy 31 (師匠) | col_115 | `0` | (none) |
| `t_unit.csv` | 33 | enemy 31 (師匠) | col_116 | `0` | (none) |
| `t_unit.csv` | 34 | enemy 32 (ダチョウ同好会) | col_113 | `0` | (none) |
| `t_unit.csv` | 34 | enemy 32 (ダチョウ同好会) | col_114 | `-1` | (none) |
| `t_unit.csv` | 34 | enemy 32 (ダチョウ同好会) | col_115 | `0` | (none) |
| `t_unit.csv` | 34 | enemy 32 (ダチョウ同好会) | col_116 | `0` | (none) |
| `t_unit.csv` | 35 | enemy 33 (フルぼっこ) | col_113 | `0` | (none) |
| `t_unit.csv` | 35 | enemy 33 (フルぼっこ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 35 | enemy 33 (フルぼっこ) | col_115 | `0` | (none) |
| `t_unit.csv` | 35 | enemy 33 (フルぼっこ) | col_116 | `0` | (none) |
| `t_unit.csv` | 36 | enemy 34 (コアラッキョ) | col_113 | `0` | (none) |
| `t_unit.csv` | 36 | enemy 34 (コアラッキョ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 36 | enemy 34 (コアラッキョ) | col_115 | `0` | (none) |
| `t_unit.csv` | 36 | enemy 34 (コアラッキョ) | col_116 | `0` | (none) |
| `t_unit.csv` | 37 | enemy 35 (こぶへい) | col_113 | `0` | (none) |
| `t_unit.csv` | 37 | enemy 35 (こぶへい) | col_114 | `-1` | (none) |
| `t_unit.csv` | 37 | enemy 35 (こぶへい) | col_115 | `0` | (none) |
| `t_unit.csv` | 37 | enemy 35 (こぶへい) | col_116 | `0` | (none) |
| `t_unit.csv` | 38 | enemy 36 (アヒルンルン) | col_113 | `0` | (none) |
| `t_unit.csv` | 38 | enemy 36 (アヒルンルン) | col_114 | `-1` | (none) |
| `t_unit.csv` | 38 | enemy 36 (アヒルンルン) | col_115 | `0` | (none) |
| `t_unit.csv` | 38 | enemy 36 (アヒルンルン) | col_116 | `0` | (none) |
| `t_unit.csv` | 39 | enemy 37 (まゆげどり) | col_113 | `0` | (none) |
| `t_unit.csv` | 39 | enemy 37 (まゆげどり) | col_114 | `-1` | (none) |
| `t_unit.csv` | 39 | enemy 37 (まゆげどり) | col_115 | `0` | (none) |
| `t_unit.csv` | 39 | enemy 37 (まゆげどり) | col_116 | `0` | (none) |
| `t_unit.csv` | 40 | enemy 38 (イノシャシ) | col_113 | `0` | (none) |
| `t_unit.csv` | 40 | enemy 38 (イノシャシ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 40 | enemy 38 (イノシャシ) | col_115 | `0` | (none) |
| `t_unit.csv` | 40 | enemy 38 (イノシャシ) | col_116 | `0` | (none) |
| `t_unit.csv` | 41 | enemy 39 (ナマルケモルル) | col_113 | `0` | (none) |
| `t_unit.csv` | 41 | enemy 39 (ナマルケモルル) | col_114 | `-1` | (none) |
| `t_unit.csv` | 41 | enemy 39 (ナマルケモルル) | col_115 | `0` | (none) |
| `t_unit.csv` | 41 | enemy 39 (ナマルケモルル) | col_116 | `0` | (none) |
| `t_unit.csv` | 42 | enemy 40 (ナカイくん) | col_113 | `0` | (none) |
| `t_unit.csv` | 42 | enemy 40 (ナカイくん) | col_114 | `-1` | (none) |
| `t_unit.csv` | 42 | enemy 40 (ナカイくん) | col_115 | `0` | (none) |
| `t_unit.csv` | 42 | enemy 40 (ナカイくん) | col_116 | `0` | (none) |
| `t_unit.csv` | 43 | enemy 41 (だっふんど) | col_113 | `0` | (none) |
| `t_unit.csv` | 43 | enemy 41 (だっふんど) | col_114 | `-1` | (none) |
| `t_unit.csv` | 43 | enemy 41 (だっふんど) | col_115 | `0` | (none) |
| `t_unit.csv` | 43 | enemy 41 (だっふんど) | col_116 | `0` | (none) |
| `t_unit.csv` | 44 | enemy 42 (セレブ) | col_113 | `0` | (none) |
| `t_unit.csv` | 44 | enemy 42 (セレブ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 44 | enemy 42 (セレブ) | col_115 | `0` | (none) |
| `t_unit.csv` | 44 | enemy 42 (セレブ) | col_116 | `0` | (none) |
| `t_unit.csv` | 45 | enemy 43 (ハイ・エナジー) | col_113 | `0` | (none) |
| `t_unit.csv` | 45 | enemy 43 (ハイ・エナジー) | col_114 | `-1` | (none) |
| `t_unit.csv` | 45 | enemy 43 (ハイ・エナジー) | col_115 | `0` | (none) |
| `t_unit.csv` | 45 | enemy 43 (ハイ・エナジー) | col_116 | `0` | (none) |
| `t_unit.csv` | 46 | enemy 44 (ダディ) | col_113 | `0` | (none) |
| `t_unit.csv` | 46 | enemy 44 (ダディ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 46 | enemy 44 (ダディ) | col_115 | `0` | (none) |
| `t_unit.csv` | 46 | enemy 44 (ダディ) | col_116 | `0` | (none) |
| `t_unit.csv` | 47 | enemy 45 (ウルフとウルルン) | col_113 | `0` | (none) |
| `t_unit.csv` | 47 | enemy 45 (ウルフとウルルン) | col_114 | `-1` | (none) |
| `t_unit.csv` | 47 | enemy 45 (ウルフとウルルン) | col_115 | `0` | (none) |
| `t_unit.csv` | 47 | enemy 45 (ウルフとウルルン) | col_116 | `0` | (none) |
| `t_unit.csv` | 48 | enemy 46 (殺意のわんこ) | col_113 | `0` | (none) |
| `t_unit.csv` | 48 | enemy 46 (殺意のわんこ) | col_114 | `-1` | (none) |
| `t_unit.csv` | 48 | enemy 46 (殺意のわんこ) | col_115 | `0` | (none) |
| `t_unit.csv` | 48 | enemy 46 (殺意のわんこ) | col_116 | `0` | (none) |
| `t_unit.csv` | 49 | enemy 47 (メタルカバちゃん) | col_113 | `0` | (none) |
| `t_unit.csv` | 49 | enemy 47 (メタルカバちゃん) | col_114 | `-1` | (none) |
| `t_unit.csv` | 49 | enemy 47 (メタルカバちゃん) | col_115 | `0` | (none) |
| `t_unit.csv` | 49 | enemy 47 (メタルカバちゃん) | col_116 | `0` | (none) |

3472 more entries are in `jp_vs_en.json` and its detail files.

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
