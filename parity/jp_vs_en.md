# Battle Cats parity: JP 15.7.2 versus EN 15.6.1

| | Ahead | Behind |
|---|---|---|
| Region | jp | en |
| Data version | 15.7.2 (folder `game_data/jp/15.7.2`) | 15.6.1 (folder `game_data/en/15.6.1`) |
| Upstream commit | `8644713` | `8644713` |
| Commit date (UTC) | 2026-10-24 (date of the commit read; the folder may be older) | 2026-10-24 (date of the commit read; the folder may be older) |

Rows and files listed here are in jp data 15.7.2 (folder game_data/jp/15.7.2, upstream commit 8644713, committed 2026-10-24 or earlier) but not in en data 15.6.1 (folder game_data/en/15.6.1, upstream commit 8644713, committed 2026-10-24 or earlier). A gap means one of two things, and this report cannot tell which: the en game has not received it yet, or the en data in the source repository is older than the en game. A date marked "or earlier" is the date of the commit read from the live source: the data was uploaded then or earlier. No date here is a release date. Rows that are exact copies of a family's placeholder row are left out, and so are stand-in units (files that repeat the Cat's values); both rules rest on one source.

IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for jp 15.7.2 (bc-dataset commit `f48d1eb`), shown for every version because IDs do not change; status: registry single-source, suite label single-source.

Full data: `jp_vs_en.json` and its detail files.

## Summary

| Count | Value |
|---|---|
| Units only in jp data | 6 |
| Forms only in jp data (units in both) | 7 |
| Enemies only in jp data | 4 |
| Files only in jp data | 61 |
| Files only in en data | 14 |
| Rows only in jp data (row-keyed files) | 17 |
| Placeholder rows left out | 0 |
| Stand-in units left out | 10 |
| Values of stand-in units left out | 737 |
| Rows only in en data (row-keyed files) | 0 |
| Same row, different value (both have the column) | 359 |
| Same row, column in one region only | 132 |
| Other files whose content differs | 137 |

## Units only in jp data

| unit_id | Name (form 0) | Evidence |
|---|---|---|
| 876 | (no name) | unit877.csv only in jp; unitbuy.csv row 876 only in jp; unitlevel.csv row 876 only in jp |
| 877 | いなばの白うさぎ | unit878.csv only in jp; unitbuy.csv row 877 only in jp; unitlevel.csv row 877 only in jp |
| 878 | 悠久山安慈 | unit879.csv only in jp; unitbuy.csv row 878 only in jp; unitlevel.csv row 878 only in jp |
| 879 | 瀬田宗次郎 | unit880.csv only in jp; unitbuy.csv row 879 only in jp; unitlevel.csv row 879 only in jp |
| 880 | 志々雄真実 | unit881.csv only in jp; unitbuy.csv row 880 only in jp; unitlevel.csv row 880 only in jp |
| 881 | 比古清十郎 | unit882.csv only in jp; unitbuy.csv row 881 only in jp; unitlevel.csv row 881 only in jp |

## Forms only in jp data

A form is new when the unit's form count rises: cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source). A row of a unit file above that count is shown as a row, not as a form.

| unit_id | form | Name |
|---|---|---|
| 401 | 3 | 天雷の大精霊テラボルタ |
| 471 | 2 | ブラックライスト |
| 472 | 2 | デカネロン |
| 479 | 2 | グミネコソーダ |
| 567 | 2 | 雷電のチビクロプスネコ |
| 746 | 2 | 不殺の流浪人・緋村剣心 |
| 754 | 2 | 智謀の武神・明智光秀 |

## Enemies only in jp data

| enemy_id | Name |
|---|---|
| 788 | 悠久山安慈 |
| 789 | 瀬田宗次郎 |
| 790 | 志々雄真実 |
| 791 | 比古清十郎 |

## Files only in jp data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Day1_ja.tsv` | file_only | 2 |
| `AdjustTrackEventToken_ExternalPurchase_ja.tsv` | file_only | 18 |
| `AdjustTrackEventToken_Gacha_ja.tsv` | file_only | 11 |
| `AdjustTrackEventToken_LegendStageClear_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_ja.tsv` | file_only | 88 |
| `AdjustTrackEventToken_StageClear_ja.tsv` | file_only | 40 |
| `AdjustTrackEventToken_UserRank_ja.tsv` | file_only | 12 |
| `BeaconEventData.csv` | file_only | 1 |
| `BeaconSetting.csv` | file_only | 1 |
| `MapStageDataC_273.csv` | positional | 7 |
| `MapStageDataC_274.csv` | positional | 7 |
| `MapStageDataC_275.csv` | positional | 7 |
| `MapStageDataC_276.csv` | positional | 5 |
| `MapStageDataND_035.csv` | positional | 8 |
| `MapStageDataND_036.csv` | positional | 8 |
| `MapStageDataR_049.csv` | positional | 3 |
| `MapStageDataSR_028.csv` | positional | 7 |
| `Treasure_gauge.json` | file_only | 6 |
| `bg1103.json` | file_only | 1 |
| `stageRC273_00.csv` | positional | 21 |
| `stageRC273_01.csv` | positional | 25 |
| `stageRC273_02.csv` | positional | 26 |
| `stageRC273_03.csv` | positional | 24 |
| `stageRC273_04.csv` | positional | 28 |
| `stageRC274_00.csv` | positional | 23 |
| `stageRC274_01.csv` | positional | 20 |
| `stageRC274_02.csv` | positional | 26 |
| `stageRC274_03.csv` | positional | 20 |
| `stageRC274_04.csv` | positional | 21 |
| `stageRC275_00.csv` | positional | 28 |
| `stageRC275_01.csv` | positional | 26 |
| `stageRC275_02.csv` | positional | 26 |
| `stageRC275_03.csv` | positional | 20 |
| `stageRC275_04.csv` | positional | 23 |
| `stageRC276_00.csv` | positional | 29 |
| `stageRC276_01.csv` | positional | 21 |
| `stageRC276_02.csv` | positional | 28 |
| `stageRND035_00.csv` | positional | 14 |
| `stageRND035_01.csv` | positional | 28 |
| `stageRND035_02.csv` | positional | 12 |
| `stageRND035_03.csv` | positional | 14 |
| `stageRND035_04.csv` | positional | 12 |
| `stageRND035_05.csv` | positional | 13 |
| `stageRND036_00.csv` | positional | 10 |
| `stageRND036_01.csv` | positional | 30 |
| `stageRND036_02.csv` | positional | 13 |
| `stageRND036_03.csv` | positional | 20 |
| `stageRND036_04.csv` | positional | 12 |
| `stageRND036_05.csv` | positional | 13 |
| `stageRR049_00.csv` | positional | 57 |
| `stageRSR028_00.csv` | positional | 28 |
| `stageRSR028_01.csv` | positional | 24 |
| `stageRSR028_02.csv` | positional | 23 |
| `stageRSR028_03.csv` | positional | 23 |
| `stageRSR028_04.csv` | positional | 26 |
| `unit877.csv` | keyed | 1 |
| `unit878.csv` | keyed | 3 |
| `unit879.csv` | keyed | 3 |
| `unit880.csv` | keyed | 3 |
| `unit881.csv` | keyed | 3 |
| `unit882.csv` | keyed | 3 |

## Rows only in jp data

| File | Row | Entity | Values |
|---|---|---|---|
| `t_unit.csv` | 790 | enemy 788 (悠久山安慈) | `35000,2,8,1600,150,360,3000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 791 | enemy 789 (瀬田宗次郎) | `10000,5,10,500,60,400,2000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 792 | enemy 790 (志々雄真実) | `528000,1,10,4730,40,350,3000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 793 | enemy 791 (比古清十郎) | `1600000,2,12,100000,85,410,3000,0,320,0,0,1` and 101 more |
| `unit402.csv` | 3 | unit 401 form 3 (天雷の大精霊テラボルタ) | `3800,3,20,2000,50,370,2550,1375,0,320,0,0` and 106 more |
| `unitbuy.csv` | 876 | unit 876 | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 877 | unit 877 (いなばの白うさぎ) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 878 | unit 878 (悠久山安慈) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 879 | unit 879 (瀬田宗次郎) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 880 | unit 880 (志々雄真実) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 881 | unit 881 (比古清十郎) | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitlevel.csv` | 876 | unit 876 | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 877 | unit 877 (いなばの白うさぎ) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 878 | unit 878 (悠久山安慈) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 879 | unit 879 (瀬田宗次郎) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 880 | unit 880 (志々雄真実) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 881 | unit 881 (比古清十郎) | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |

## Same row, different value or column in one region only

`(none)` means that region's row does not have the column: its file is narrower, which is a format difference, not a value.

| File | Row | Entity | Column | jp | en |
|---|---|---|---|---|---|
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_85 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_86 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_87 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_88 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_89 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_90 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_91 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_92 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_93 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_94 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_95 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_96 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_97 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_98 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_99 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_100 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_101 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_102 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_103 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_104 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_105 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_106 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_107 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_108 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_109 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_110 | `-1` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_111 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_112 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_113 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_114 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_115 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_116 | `0` | (none) |
| `unit402.csv` | 0 | unit 401 form 0 (雷の精霊ボルト) | col_117 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_85 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_86 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_87 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_88 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_89 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_90 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_91 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_92 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_93 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_94 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_95 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_96 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_97 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_98 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_99 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_100 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_101 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_102 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_103 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_104 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_105 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_106 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_107 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_108 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_109 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_110 | `-1` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_111 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_112 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_113 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_114 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_115 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_116 | `0` | (none) |
| `unit402.csv` | 1 | unit 401 form 1 (天雷の精霊ピカボルト) | col_117 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_85 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_86 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_87 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_88 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_89 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_90 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_91 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_92 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_93 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_94 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_95 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_96 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_97 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_98 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_99 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_100 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_101 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_102 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_103 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_104 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_105 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_106 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_107 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_108 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_109 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_110 | `-1` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_111 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_112 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_113 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_114 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_115 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_116 | `0` | (none) |
| `unit402.csv` | 2 | unit 401 form 2 (天雷の精霊王ギガボルト) | col_117 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_113 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_114 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_115 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_116 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_117 | `0` | (none) |
| `unit747.csv` | 0 | unit 746 form 0 (緋村剣心) | col_118 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_113 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_114 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_115 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_116 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_117 | `0` | (none) |
| `unit747.csv` | 1 | unit 746 form 1 (緋村剣心CC) | col_118 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_3 | `2450` | `2150` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_4 | `0` | `86` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_13 | `15` | `27` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_44 | `200` | `0` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_45 | `600` | `0` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_49 | `1` | `0` |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_113 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_114 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_115 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_116 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_117 | `0` | (none) |
| `unit747.csv` | 2 | unit 746 form 2 (不殺の流浪人・緋村剣心) | col_118 | `0` | (none) |
| `unit755.csv` | 0 | unit 754 form 0 (明智光秀) | col_113 | `0` | (none) |
| `unit755.csv` | 0 | unit 754 form 0 (明智光秀) | col_114 | `0` | (none) |
| `unit755.csv` | 0 | unit 754 form 0 (明智光秀) | col_115 | `0` | (none) |
| `unit755.csv` | 0 | unit 754 form 0 (明智光秀) | col_116 | `0` | (none) |
| `unit755.csv` | 0 | unit 754 form 0 (明智光秀) | col_117 | `0` | (none) |
| `unit755.csv` | 1 | unit 754 form 1 (武神・明智光秀) | col_113 | `0` | (none) |
| `unit755.csv` | 1 | unit 754 form 1 (武神・明智光秀) | col_114 | `0` | (none) |
| `unit755.csv` | 1 | unit 754 form 1 (武神・明智光秀) | col_115 | `0` | (none) |
| `unit755.csv` | 1 | unit 754 form 1 (武神・明智光秀) | col_116 | `0` | (none) |
| `unit755.csv` | 1 | unit 754 form 1 (武神・明智光秀) | col_117 | `0` | (none) |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_0 | `3500` | `3000` |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_46 | `1` | `0` |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_86 | `100` | `50` |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_110 | `876` | `755` |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_113 | `0` | (none) |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_114 | `0` | (none) |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_115 | `0` | (none) |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_116 | `0` | (none) |
| `unit755.csv` | 2 | unit 754 form 2 (智謀の武神・明智光秀) | col_117 | `0` | (none) |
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

291 more entries are in `jp_vs_en.json` and its detail files.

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
