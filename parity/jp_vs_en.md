# Battle Cats parity: JP 15.0.0 versus EN 14.7.0

| | Ahead | Behind |
|---|---|---|
| Region | jp | en |
| Data version | 15.0.0 (folder `15.0.0jp`) | 14.7.0 (folder `14.7.0en`) |
| Upstream commit | `17c3935` | `f5303ad` |
| Commit date (UTC) | 2025-11-06 | 2025-10-21 |

Rows and files listed here are in jp data 15.0.0 (folder 15.0.0jp, upstream commit 17c3935, committed 2025-11-06) but not in en data 14.7.0 (folder 14.7.0en, upstream commit f5303ad, committed 2025-10-21). A gap means one of two things, and this report cannot tell which: the en game has not received it yet, or the en data in the source repository is older than the en game. Commit dates are when the data was uploaded, not release dates. Rows that are exact copies of a family's placeholder row are left out; that rule rests on one source.

IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for jp 15.0.0 (bc-dataset commit `b584f08`), shown for every version because IDs do not change; status: registry single-source, suite label single-source.

Full data: `jp_vs_en.json` and its detail files.

## Summary

| Count | Value |
|---|---|
| Units only in jp data | 7 |
| Forms only in jp data (units in both) | 1 |
| Enemies only in jp data | 10 |
| Files only in jp data | 115 |
| Files only in en data | 13 |
| Rows only in jp data (row-keyed files) | 25 |
| Placeholder rows left out | 0 |
| Rows only in en data (row-keyed files) | 0 |
| Same row, different value (both have the column) | 664 |
| Same row, column in one region only | 1265 |
| Other files whose content differs | 137 |

## Units only in jp data

| unit_id | Name (form 0) | Evidence |
|---|---|---|
| 830 | 獅子番長ラクレス | unit831.csv only in jp; unitbuy.csv row 830 only in jp; unitlevel.csv row 830 only in jp |
| 831 | スカーフにゃんこ | unit832.csv only in jp; unitbuy.csv row 831 only in jp; unitlevel.csv row 831 only in jp |
| 832 | ハットにゃんこ | unit833.csv only in jp; unitbuy.csv row 832 only in jp; unitlevel.csv row 832 only in jp |
| 833 | ヘルメットにゃんこ | unit834.csv only in jp; unitbuy.csv row 833 only in jp; unitlevel.csv row 833 only in jp |
| 834 | ゴーグルにゃんこ | unit835.csv only in jp; unitbuy.csv row 834 only in jp; unitlevel.csv row 834 only in jp |
| 835 | リボンにゃんこ | unit836.csv only in jp; unitbuy.csv row 835 only in jp; unitlevel.csv row 835 only in jp |
| 836 | ニャンコオー | unit837.csv only in jp; unitbuy.csv row 836 only in jp; unitlevel.csv row 836 only in jp |

## Forms only in jp data

| unit_id | form | Name |
|---|---|---|
| 137 | 3 | ウルトラかさじぞう |

## Enemies only in jp data

| enemy_id | Name |
|---|---|
| 750 | 怪人わんこ |
| 751 | ワルザベス |
| 752 | ミセス・ペン |
| 753 | カオ男爵 |
| 754 | ビッグカオ男爵 |
| 755 | コワラッキョ夫人 |
| 756 | ダイコワラッキョ夫人 |
| 757 | 極悪大帝ワルモーン |
| 758 | 超極悪大帝ワルモーン |
| 759 | 13周年記念ケーキわんこ |

## Files only in jp data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Gacha_ja.tsv` | file_only | 11 |
| `AdjustTrackEventToken_LegendStageClear_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_ja.tsv` | file_only | 87 |
| `AdjustTrackEventToken_StageClear_ja.tsv` | file_only | 40 |
| `AdjustTrackEventToken_UserRank_ja.tsv` | file_only | 12 |
| `BeaconEventData.csv` | file_only | 1 |
| `BeaconSetting.csv` | file_only | 1 |
| `GamatotoExpedition_SpecialDropItem.csv` | file_only | 2 |
| `MapData_049.csv` | file_only | 46 |
| `MapData_050.csv` | file_only | 7 |
| `MapStageDataA_075.csv` | positional | 12 |
| `MapStageDataA_076.csv` | positional | 12 |
| `MapStageDataND_025.csv` | positional | 8 |
| `MapStageDataRE_077.csv` | positional | 12 |
| `MapStageDataR_038.csv` | positional | 3 |
| `MapStageDataR_039.csv` | positional | 3 |
| `MapStageDataSR_017.csv` | positional | 7 |
| `MapStageDataS_412.csv` | positional | 12 |
| `MapStageDataS_413.csv` | positional | 7 |
| `MapStageDataS_414.csv` | positional | 7 |
| `MapStageDataS_415.csv` | positional | 12 |
| `MapStageDataS_416.csv` | positional | 7 |
| `MapStageDataS_417.csv` | positional | 3 |
| `Slot_pattern_007.csv` | file_only | 4 |
| `bg1096.json` | file_only | 1 |
| `nyankoPictureBookData_CharaGet.csv` | file_only | 1 |
| `slot_imagegroup_007.csv` | file_only | 6 |
| `stageEX077_00.csv` | positional | 23 |
| `stageEX077_01.csv` | positional | 23 |
| `stageEX077_02.csv` | positional | 10 |
| `stageEX077_03.csv` | positional | 10 |
| `stageEX077_04.csv` | positional | 20 |
| `stageEX077_05.csv` | positional | 20 |
| `stageEX077_06.csv` | positional | 21 |
| `stageEX077_07.csv` | positional | 21 |
| `stageEX077_08.csv` | positional | 27 |
| `stageEX077_09.csv` | positional | 27 |
| `stageRA075_00.csv` | positional | 29 |
| `stageRA075_01.csv` | positional | 29 |
| `stageRA075_02.csv` | positional | 29 |
| `stageRA075_03.csv` | positional | 29 |
| `stageRA075_04.csv` | positional | 29 |
| `stageRA075_05.csv` | positional | 28 |
| `stageRA075_06.csv` | positional | 28 |
| `stageRA075_07.csv` | positional | 28 |
| `stageRA075_08.csv` | positional | 28 |
| `stageRA075_09.csv` | positional | 28 |
| `stageRA076_00.csv` | positional | 23 |
| `stageRA076_01.csv` | positional | 23 |
| `stageRA076_02.csv` | positional | 23 |
| `stageRA076_03.csv` | positional | 23 |
| `stageRA076_04.csv` | positional | 23 |
| `stageRA076_05.csv` | positional | 20 |
| `stageRA076_06.csv` | positional | 20 |
| `stageRA076_07.csv` | positional | 20 |
| `stageRA076_08.csv` | positional | 20 |
| `stageRA076_09.csv` | positional | 20 |
| `stageRND025_00.csv` | positional | 29 |
| `stageRND025_01.csv` | positional | 27 |
| `stageRND025_02.csv` | positional | 12 |
| `stageRND025_03.csv` | positional | 11 |
| `stageRND025_04.csv` | positional | 8 |
| `stageRND025_05.csv` | positional | 11 |
| `stageRR038_00.csv` | positional | 56 |
| `stageRR039_00.csv` | positional | 218 |
| `stageRS364_03.csv` | positional | 25 |
| `stageRS412_00.csv` | positional | 12 |
| `stageRS412_01.csv` | positional | 16 |
| `stageRS412_02.csv` | positional | 17 |
| `stageRS412_03.csv` | positional | 9 |
| `stageRS412_04.csv` | positional | 17 |
| `stageRS412_05.csv` | positional | 26 |
| `stageRS412_06.csv` | positional | 28 |
| `stageRS412_07.csv` | positional | 25 |
| `stageRS412_08.csv` | positional | 24 |
| `stageRS412_09.csv` | positional | 20 |
| `stageRS413_00.csv` | positional | 23 |
| `stageRS413_01.csv` | positional | 23 |
| `stageRS413_02.csv` | positional | 29 |
| `stageRS413_03.csv` | positional | 31 |
| `stageRS413_04.csv` | positional | 29 |
| `stageRS414_00.csv` | positional | 9 |
| `stageRS414_01.csv` | positional | 24 |
| `stageRS414_02.csv` | positional | 26 |
| `stageRS414_03.csv` | positional | 31 |
| `stageRS414_04.csv` | positional | 29 |
| `stageRS415_00.csv` | positional | 25 |
| `stageRS415_01.csv` | positional | 24 |
| `stageRS415_02.csv` | positional | 21 |
| `stageRS415_03.csv` | positional | 23 |
| `stageRS415_04.csv` | positional | 21 |
| `stageRS415_05.csv` | positional | 17 |
| `stageRS415_06.csv` | positional | 22 |
| `stageRS415_07.csv` | positional | 12 |
| `stageRS415_08.csv` | positional | 21 |
| `stageRS415_09.csv` | positional | 9 |
| `stageRS416_00.csv` | positional | 17 |
| `stageRS416_01.csv` | positional | 18 |
| `stageRS416_02.csv` | positional | 20 |
| `stageRS416_03.csv` | positional | 19 |
| `stageRS416_04.csv` | positional | 21 |
| `stageRS417_00.csv` | positional | 25 |
| `stageRSR017_00.csv` | positional | 19 |
| `stageRSR017_01.csv` | positional | 19 |
| `stageRSR017_02.csv` | positional | 19 |
| `stageRSR017_03.csv` | positional | 21 |
| `stageRSR017_04.csv` | positional | 21 |
| `unit831.csv` | keyed | 3 |
| `unit832.csv` | keyed | 3 |
| `unit833.csv` | keyed | 3 |
| `unit834.csv` | keyed | 3 |
| `unit835.csv` | keyed | 3 |
| `unit836.csv` | keyed | 3 |
| `unit837.csv` | keyed | 3 |
| `zombie_lottery.csv` | file_only | 6 |

## Rows only in jp data

| File | Row | Entity | Values |
|---|---|---|---|
| `t_unit.csv` | 752 | enemy 750 (怪人わんこ) | `90,3,30,8,10,120,15,0,320,0,1,0` and 99 more |
| `t_unit.csv` | 753 | enemy 751 (ワルザベス) | `50000,1,6,700,0,150,600,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 754 | enemy 752 (ミセス・ペン) | `12000,3,12,825,0,130,550,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 755 | enemy 753 (カオ男爵) | `60000,2,2,2000,55,340,4000,0,320,0,1,1` and 99 more |
| `t_unit.csv` | 756 | enemy 754 (ビッグカオ男爵) | `600000,2,2,33000,120,490,4000,0,320,0,1,1` and 99 more |
| `t_unit.csv` | 757 | enemy 755 (コワラッキョ夫人) | `320000,5,7,1700,30,200,1500,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 758 | enemy 756 (ダイコワラッキョ夫人) | `900000,5,7,14000,100,600,1500,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 759 | enemy 757 (極悪大帝ワルモーン) | `110000,3,5,1000,100,420,3000,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 760 | enemy 758 (超極悪大帝ワルモーン) | `150000,3,5,3000,180,420,3000,0,320,0,0,1` and 99 more |
| `t_unit.csv` | 761 | enemy 759 (13周年記念ケーキわんこ) | `30,1,3,1,0,110,7,0,320,0,0,1` and 99 more |
| `unit138.csv` | 3 | unit 137 form 3 (ウルトラかさじぞう) | `1100,3,19,400,40,320,500,190,0,320,0,0` and 105 more |
| `unitbuy.csv` | 830 | unit 830 (獅子番長ラクレス) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 831 | unit 831 (スカーフにゃんこ) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 832 | unit 832 (ハットにゃんこ) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 833 | unit 833 (ヘルメットにゃんこ) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 834 | unit 834 (ゴーグルにゃんこ) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 835 | unit 835 (リボンにゃんこ) | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 836 | unit 836 (ニャンコオー) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitlevel.csv` | 830 | unit 830 (獅子番長ラクレス) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 831 | unit 831 (スカーフにゃんこ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 832 | unit 832 (ハットにゃんこ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 833 | unit 833 (ヘルメットにゃんこ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 834 | unit 834 (ゴーグルにゃんこ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 835 | unit 835 (リボンにゃんこ) | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 836 | unit 836 (ニャンコオー) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |

## Same row, different value or column in one region only

`(none)` means that region's row does not have the column: its file is narrower, which is a format difference, not a value.

| File | Row | Entity | Column | jp | en |
|---|---|---|---|---|---|
| `t_unit.csv` | 0 |  | col_110 | `0` | (none) |
| `t_unit.csv` | 1 |  | col_110 | `0` | (none) |
| `t_unit.csv` | 2 | enemy 0 (わんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 3 | enemy 1 (にょろ) | col_110 | `0` | (none) |
| `t_unit.csv` | 4 | enemy 2 (例のヤツ) | col_110 | `0` | (none) |
| `t_unit.csv` | 5 | enemy 3 (カバちゃん) | col_110 | `0` | (none) |
| `t_unit.csv` | 6 | enemy 4 (ブタヤロウ) | col_110 | `0` | (none) |
| `t_unit.csv` | 7 | enemy 5 (ジャッキー・ペン) | col_110 | `0` | (none) |
| `t_unit.csv` | 8 | enemy 6 (ゴリさん) | col_110 | `0` | (none) |
| `t_unit.csv` | 9 | enemy 7 (メェメェ) | col_110 | `0` | (none) |
| `t_unit.csv` | 10 | enemy 8 (ゴマさま) | col_110 | `0` | (none) |
| `t_unit.csv` | 11 | enemy 9 (パオン) | col_110 | `0` | (none) |
| `t_unit.csv` | 12 | enemy 10 (カ・ンガリュ) | col_110 | `0` | (none) |
| `t_unit.csv` | 13 | enemy 11 (一角くん) | col_110 | `0` | (none) |
| `t_unit.csv` | 14 | enemy 12 (クマ先生) | col_110 | `0` | (none) |
| `t_unit.csv` | 15 | enemy 13 (ワニック) | col_110 | `0` | (none) |
| `t_unit.csv` | 16 | enemy 14 (ウサ銀) | col_110 | `0` | (none) |
| `t_unit.csv` | 17 | enemy 15 (リッスントゥミー) | col_110 | `0` | (none) |
| `t_unit.csv` | 18 | enemy 16 (ブラックマ) | col_110 | `0` | (none) |
| `t_unit.csv` | 19 | enemy 17 (赤羅我王) | col_110 | `0` | (none) |
| `t_unit.csv` | 20 | enemy 18 (カオル君) | col_110 | `0` | (none) |
| `t_unit.csv` | 21 | enemy 19 | col_110 | `0` | (none) |
| `t_unit.csv` | 22 | enemy 20 | col_110 | `0` | (none) |
| `t_unit.csv` | 23 | enemy 21 (カンバン娘) | col_110 | `0` | (none) |
| `t_unit.csv` | 24 | enemy 22 (ガガガガ) | col_110 | `0` | (none) |
| `t_unit.csv` | 25 | enemy 23 (悪の帝王 ニャンダム) | col_110 | `0` | (none) |
| `t_unit.csv` | 26 | enemy 24 (ぶんぶん先生) | col_110 | `0` | (none) |
| `t_unit.csv` | 27 | enemy 25 | col_110 | `0` | (none) |
| `t_unit.csv` | 28 | enemy 26 | col_110 | `0` | (none) |
| `t_unit.csv` | 29 | enemy 27 | col_110 | `0` | (none) |
| `t_unit.csv` | 30 | enemy 28 | col_110 | `0` | (none) |
| `t_unit.csv` | 31 | enemy 29 | col_110 | `0` | (none) |
| `t_unit.csv` | 32 | enemy 30 | col_110 | `0` | (none) |
| `t_unit.csv` | 33 | enemy 31 (師匠) | col_110 | `0` | (none) |
| `t_unit.csv` | 34 | enemy 32 (ダチョウ同好会) | col_110 | `0` | (none) |
| `t_unit.csv` | 35 | enemy 33 (フルぼっこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 36 | enemy 34 (コアラッキョ) | col_110 | `0` | (none) |
| `t_unit.csv` | 37 | enemy 35 (こぶへい) | col_110 | `0` | (none) |
| `t_unit.csv` | 38 | enemy 36 (アヒルンルン) | col_110 | `0` | (none) |
| `t_unit.csv` | 39 | enemy 37 (まゆげどり) | col_110 | `0` | (none) |
| `t_unit.csv` | 40 | enemy 38 (イノシャシ) | col_110 | `0` | (none) |
| `t_unit.csv` | 41 | enemy 39 (ナマルケモルル) | col_110 | `0` | (none) |
| `t_unit.csv` | 42 | enemy 40 (ナカイくん) | col_110 | `0` | (none) |
| `t_unit.csv` | 43 | enemy 41 (だっふんど) | col_110 | `0` | (none) |
| `t_unit.csv` | 44 | enemy 42 (セレブ) | col_110 | `0` | (none) |
| `t_unit.csv` | 45 | enemy 43 (ハイ・エナジー) | col_110 | `0` | (none) |
| `t_unit.csv` | 46 | enemy 44 (ダディ) | col_110 | `0` | (none) |
| `t_unit.csv` | 47 | enemy 45 (ウルフとウルルン) | col_110 | `0` | (none) |
| `t_unit.csv` | 48 | enemy 46 (殺意のわんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 49 | enemy 47 (メタルカバちゃん) | col_110 | `0` | (none) |
| `t_unit.csv` | 50 | enemy 48 (エリザベス2世) | col_110 | `0` | (none) |
| `t_unit.csv` | 51 | enemy 49 (赤井ブン太郎) | col_110 | `0` | (none) |
| `t_unit.csv` | 52 | enemy 50 (ブラックブンブン) | col_110 | `0` | (none) |
| `t_unit.csv` | 53 | enemy 51 (ブラッゴリ) | col_110 | `0` | (none) |
| `t_unit.csv` | 54 | enemy 52 (シャドウボクサー) | col_110 | `0` | (none) |
| `t_unit.csv` | 55 | enemy 53 (クロサワ監督) | col_110 | `0` | (none) |
| `t_unit.csv` | 56 | enemy 54 (超メタルカバちゃん) | col_110 | `0` | (none) |
| `t_unit.csv` | 57 | enemy 55 | col_110 | `0` | (none) |
| `t_unit.csv` | 58 | enemy 56 (メタルサイボーグ) | col_110 | `0` | (none) |
| `t_unit.csv` | 59 | enemy 57 (メタックマ) | col_110 | `0` | (none) |
| `t_unit.csv` | 60 | enemy 58 (メタルカオル君) | col_110 | `0` | (none) |
| `t_unit.csv` | 61 | enemy 59 (メタルゴマさま) | col_110 | `0` | (none) |
| `t_unit.csv` | 62 | enemy 60 | col_110 | `0` | (none) |
| `t_unit.csv` | 63 | enemy 61 | col_110 | `0` | (none) |
| `t_unit.csv` | 64 | enemy 62 (ペ課長) | col_110 | `0` | (none) |
| `t_unit.csv` | 65 | enemy 63 (悪魔王サンタ) | col_110 | `0` | (none) |
| `t_unit.csv` | 66 | enemy 64 (レッドサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 67 | enemy 65 (獅子カバブー) | col_110 | `0` | (none) |
| `t_unit.csv` | 68 | enemy 66 (福の神) | col_110 | `0` | (none) |
| `t_unit.csv` | 69 | enemy 67 (クマトーク) | col_110 | `0` | (none) |
| `t_unit.csv` | 70 | enemy 68 | col_110 | `0` | (none) |
| `t_unit.csv` | 71 | enemy 69 (ホワイトサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 72 | enemy 70 (ブラックサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 73 | enemy 71 (メタルサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 74 | enemy 72 | col_110 | `0` | (none) |
| `t_unit.csv` | 75 | enemy 73 | col_110 | `0` | (none) |
| `t_unit.csv` | 76 | enemy 74 | col_110 | `0` | (none) |
| `t_unit.csv` | 77 | enemy 75 (狂乱のネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 78 | enemy 76 (狂乱のタンクネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 79 | enemy 77 (狂乱のバトルネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 80 | enemy 78 (狂乱のキモネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 81 | enemy 79 (狂乱のウシネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 82 | enemy 80 (狂乱のネコノトリ) | col_110 | `0` | (none) |
| `t_unit.csv` | 83 | enemy 81 (狂乱のネコフィッシュ) | col_110 | `0` | (none) |
| `t_unit.csv` | 84 | enemy 82 (狂乱のネコトカゲ) | col_110 | `0` | (none) |
| `t_unit.csv` | 85 | enemy 83 (狂乱の巨神ネコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 86 | enemy 84 (高校教師) | col_110 | `0` | (none) |
| `t_unit.csv` | 87 | enemy 85 (武者わんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 88 | enemy 86 (メガにゃんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 89 | enemy 87 (ゴリ婿) | col_110 | `0` | (none) |
| `t_unit.csv` | 90 | enemy 88 (セレス) | col_110 | `0` | (none) |
| `t_unit.csv` | 91 | enemy 89 (ノノ) | col_110 | `0` | (none) |
| `t_unit.csv` | 92 | enemy 90 (オルガ) | col_110 | `0` | (none) |
| `t_unit.csv` | 93 | enemy 91 (ノルン) | col_110 | `0` | (none) |
| `t_unit.csv` | 94 | enemy 92 (よいち) | col_110 | `0` | (none) |
| `t_unit.csv` | 95 | enemy 93 (セラム) | col_110 | `0` | (none) |
| `t_unit.csv` | 96 | enemy 94 (フウ) | col_110 | `0` | (none) |
| `t_unit.csv` | 97 | enemy 95 (アウラ) | col_110 | `0` | (none) |
| `t_unit.csv` | 98 | enemy 96 (レイ) | col_110 | `0` | (none) |
| `t_unit.csv` | 99 | enemy 97 (ワイバーン) | col_110 | `0` | (none) |
| `t_unit.csv` | 100 | enemy 98 (癒術士) | col_110 | `0` | (none) |
| `t_unit.csv` | 101 | enemy 99 (夏セレブ) | col_110 | `0` | (none) |
| `t_unit.csv` | 102 | enemy 100 (ビキニグマ) | col_110 | `0` | (none) |
| `t_unit.csv` | 103 | enemy 101 (閻魔大王) | col_110 | `0` | (none) |
| `t_unit.csv` | 104 | enemy 102 (ハシル君) | col_110 | `0` | (none) |
| `t_unit.csv` | 105 | enemy 103 (ゴーストわんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 106 | enemy 104 (ゴーストにょろ) | col_110 | `0` | (none) |
| `t_unit.csv` | 107 | enemy 105 (ゴーストメェメェ) | col_110 | `0` | (none) |
| `t_unit.csv` | 108 | enemy 106 (花火職人（高空）) | col_110 | `0` | (none) |
| `t_unit.csv` | 109 | enemy 107 (花火職人（低空）) | col_110 | `0` | (none) |
| `t_unit.csv` | 110 | enemy 108 (バトルクマッチョ) | col_110 | `0` | (none) |
| `t_unit.csv` | 111 | enemy 109 (ぺ仙人) | col_110 | `0` | (none) |
| `t_unit.csv` | 112 | enemy 110 (マスターダッフン) | col_110 | `0` | (none) |
| `t_unit.csv` | 113 | enemy 111 (豚戦わんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 114 | enemy 112 (エンジェルサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 115 | enemy 113 (天使カバちゃん) | col_110 | `0` | (none) |
| `t_unit.csv` | 116 | enemy 114 (天使ガブリエル) | col_110 | `0` | (none) |
| `t_unit.csv` | 117 | enemy 115 (天使ゴンザレス) | col_110 | `0` | (none) |
| `t_unit.csv` | 118 | enemy 116 (天使愛好家) | col_110 | `0` | (none) |
| `t_unit.csv` | 119 | enemy 117 (カベわんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 120 | enemy 118 (赤毛のにょろ) | col_110 | `0` | (none) |
| `t_unit.csv` | 121 | enemy 119 (マンボーグ鈴木) | col_110 | `0` | (none) |
| `t_unit.csv` | 122 | enemy 120 | col_110 | `0` | (none) |
| `t_unit.csv` | 123 | enemy 121 | col_110 | `0` | (none) |
| `t_unit.csv` | 124 | enemy 122 | col_110 | `0` | (none) |
| `t_unit.csv` | 125 | enemy 123 (ド鳩・サブ・レー) | col_110 | `0` | (none) |
| `t_unit.csv` | 126 | enemy 124 (ブラッコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 127 | enemy 125 (天使スレイプニール) | col_110 | `0` | (none) |
| `t_unit.csv` | 128 | enemy 126 (日の出わんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 129 | enemy 127 (ネコマッチョ) | col_110 | `0` | (none) |
| `t_unit.csv` | 130 | enemy 128 (ネコダンサー) | col_110 | `0` | (none) |
| `t_unit.csv` | 131 | enemy 129 (Hyper Mr.) | col_110 | `0` | (none) |
| `t_unit.csv` | 132 | enemy 130 (猫縛り極上) | col_110 | `0` | (none) |
| `t_unit.csv` | 133 | enemy 131 (暗黒嬢) | col_110 | `0` | (none) |
| `t_unit.csv` | 134 | enemy 132 (重機C・A・T) | col_110 | `0` | (none) |
| `t_unit.csv` | 135 | enemy 133 (ネコぺろきゃん) | col_110 | `0` | (none) |
| `t_unit.csv` | 136 | enemy 134 (イチリンリン) | col_110 | `0` | (none) |
| `t_unit.csv` | 137 | enemy 135 (ムササビネコ忍者) | col_110 | `0` | (none) |
| `t_unit.csv` | 138 | enemy 136 (ネコボーン) | col_110 | `0` | (none) |
| `t_unit.csv` | 139 | enemy 137 (ネコパティシエ) | col_110 | `0` | (none) |
| `t_unit.csv` | 140 | enemy 138 (ネコにぎり) | col_110 | `0` | (none) |
| `t_unit.csv` | 141 | enemy 139 (ネコアミーゴ) | col_110 | `0` | (none) |
| `t_unit.csv` | 142 | enemy 140 (ねこななふん) | col_110 | `0` | (none) |
| `t_unit.csv` | 143 | enemy 141 | col_110 | `0` | (none) |
| `t_unit.csv` | 144 | enemy 142 | col_110 | `0` | (none) |
| `t_unit.csv` | 145 | enemy 143 | col_110 | `0` | (none) |
| `t_unit.csv` | 146 | enemy 144 | col_110 | `0` | (none) |
| `t_unit.csv` | 147 | enemy 145 | col_110 | `0` | (none) |
| `t_unit.csv` | 148 | enemy 146 (はぐれたヤツ) | col_110 | `0` | (none) |
| `t_unit.csv` | 149 | enemy 147 (メタルわんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 150 | enemy 148 (コニャンダム) | col_110 | `0` | (none) |
| `t_unit.csv` | 151 | enemy 149 (松 黒蔵) | col_110 | `0` | (none) |
| `t_unit.csv` | 152 | enemy 150 (工房マンボウ) | col_110 | `0` | (none) |
| `t_unit.csv` | 153 | enemy 151 (マンボ王) | col_110 | `0` | (none) |
| `t_unit.csv` | 154 | enemy 152 (ハマンボ崎あゆみ) | col_110 | `0` | (none) |
| `t_unit.csv` | 155 | enemy 153 (タスマニアオオガニ) | col_110 | `0` | (none) |
| `t_unit.csv` | 156 | enemy 154 (イワシ) | col_110 | `0` | (none) |
| `t_unit.csv` | 157 | enemy 155 (イカ) | col_110 | `0` | (none) |
| `t_unit.csv` | 158 | enemy 156 (マーチン) | col_110 | `0` | (none) |
| `t_unit.csv` | 159 | enemy 157 | col_110 | `0` | (none) |
| `t_unit.csv` | 160 | enemy 158 (タクヤ) | col_110 | `0` | (none) |
| `t_unit.csv` | 161 | enemy 159 (ユキ) | col_110 | `0` | (none) |
| `t_unit.csv` | 162 | enemy 160 (天使ヒオコエル) | col_110 | `0` | (none) |
| `t_unit.csv` | 163 | enemy 161 | col_110 | `0` | (none) |
| `t_unit.csv` | 164 | enemy 162 | col_110 | `0` | (none) |
| `t_unit.csv` | 165 | enemy 163 (ハルシュト) | col_110 | `0` | (none) |
| `t_unit.csv` | 166 | enemy 164 (コーネリア) | col_110 | `0` | (none) |
| `t_unit.csv` | 167 | enemy 165 (アロイス) | col_110 | `0` | (none) |
| `t_unit.csv` | 168 | enemy 166 (にゃんこ化癒術士) | col_110 | `0` | (none) |
| `t_unit.csv` | 169 | enemy 167 (エイリワン) | col_110 | `0` | (none) |
| `t_unit.csv` | 170 | enemy 168 (ワーニック) | col_110 | `0` | (none) |
| `t_unit.csv` | 171 | enemy 169 (カーバチャン) | col_110 | `0` | (none) |
| `t_unit.csv` | 172 | enemy 170 (ゴマサーマン) | col_110 | `0` | (none) |
| `t_unit.csv` | 173 | enemy 171 (レディ・ガ) | col_110 | `0` | (none) |
| `t_unit.csv` | 174 | enemy 172 (デカメガネル) | col_110 | `0` | (none) |
| `t_unit.csv` | 175 | enemy 173 (ヤドカリー) | col_110 | `0` | (none) |
| `t_unit.csv` | 176 | enemy 174 (カヲルさん) | col_110 | `0` | (none) |
| `t_unit.csv` | 177 | enemy 175 (クマンチュー) | col_110 | `0` | (none) |
| `t_unit.csv` | 178 | enemy 176 (破壊生物クオリネン) | col_110 | `0` | (none) |
| `t_unit.csv` | 179 | enemy 177 (イノヴァルカン) | col_110 | `0` | (none) |
| `t_unit.csv` | 180 | enemy 178 (エリザベス56世) | col_110 | `0` | (none) |
| `t_unit.csv` | 181 | enemy 179 (スペースサイクロン) | col_110 | `0` | (none) |
| `t_unit.csv` | 182 | enemy 180 (ギャラクシーニャンダム) | col_110 | `0` | (none) |
| `t_unit.csv` | 183 | enemy 181 (反逆のヴァルキリー) | col_110 | `0` | (none) |
| `t_unit.csv` | 184 | enemy 182 (ハサミーマン) | col_110 | `0` | (none) |
| `t_unit.csv` | 185 | enemy 183 (サイバーX) | col_110 | `0` | (none) |
| `t_unit.csv` | 186 | enemy 184 (プドール夫人) | col_110 | `0` | (none) |
| `t_unit.csv` | 187 | enemy 185 (教授) | col_110 | `0` | (none) |
| `t_unit.csv` | 188 | enemy 186 (1億1000万DL記念ケーキわんこ) | col_110 | `0` | (none) |
| `t_unit.csv` | 189 | enemy 187 | col_110 | `0` | (none) |
| `t_unit.csv` | 190 | enemy 188 | col_110 | `0` | (none) |
| `t_unit.csv` | 191 | enemy 189 (マーズピープル) | col_110 | `0` | (none) |
| `t_unit.csv` | 192 | enemy 190 (モーデン元帥) | col_110 | `0` | (none) |
| `t_unit.csv` | 193 | enemy 191 (アレン・オニール) | col_110 | `0` | (none) |
| `t_unit.csv` | 194 | enemy 192 (マルコ) | col_110 | `0` | (none) |
| `t_unit.csv` | 195 | enemy 193 (SV-001) | col_110 | `0` | (none) |
| `t_unit.csv` | 196 | enemy 194 (ヒュージハーミット) | col_110 | `0` | (none) |
| `t_unit.csv` | 197 | enemy 195 (ジュピターキング) | col_110 | `0` | (none) |
| `t_unit.csv` | 198 | enemy 196 (ハイ・ドゥ) | col_110 | `0` | (none) |
| `t_unit.csv` | 199 | enemy 197 (わんぷきん) | col_110 | `0` | (none) |

1729 more entries are in `jp_vs_en.json` and its detail files.

## Files only in en data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Gacha_de.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_en.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_es.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_fr.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_it.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Gacha_th.tsv` | file_only | 11 |
| `AdjustTrackEventToken_LegendStageClear_en.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_en.tsv` | file_only | 64 |
| `AdjustTrackEventToken_StageClear_en.tsv` | file_only | 79 |
| `AdjustTrackEventToken_UserRank_en.tsv` | file_only | 12 |
| `stageRC030_02.csv` | positional | 25 |
| `stageRS116_01.csv` | positional | 25 |
| `stageRS116_02.csv` | positional | 25 |

---

Game data sourced from [BCData](https://git.battlecatsmodding.org/fieryhenry/BCData) which is hosted by [fieryhenry](https://codeberg.org/fieryhenry).

Unofficial fan project. Not affiliated with or endorsed by PONOS Corp. The Battle Cats, its names and its game data are the property of PONOS.
