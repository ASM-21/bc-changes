# Battle Cats parity: JP 16.0.3 versus EN 15.7.1

| | Ahead | Behind |
|---|---|---|
| Region | jp | en |
| Data version | 16.0.3 (folder `game_data/jp/16.0.3`) | 15.7.1 (folder `game_data/en/15.7.1`) |
| Upstream commit | `55306e8` | `55306e8` |
| Commit date (UTC) | 2026-12-01 (date of the commit read; the folder may be older) | 2026-12-01 (date of the commit read; the folder may be older) |

Rows and files listed here are in jp data 16.0.3 (folder game_data/jp/16.0.3, upstream commit 55306e8, committed 2026-12-01 or earlier) but not in en data 15.7.1 (folder game_data/en/15.7.1, upstream commit 55306e8, committed 2026-12-01 or earlier). A gap means one of two things, and this report cannot tell which: the en game has not received it yet, or the en data in the source repository is older than the en game. A date marked "or earlier" is the date of the commit read from the live source: the data was uploaded then or earlier. No date here is a release date. Rows that are exact copies of a family's placeholder row are left out, and so are stand-in units (files that repeat the Cat's values); both rules rest on one source.

IDs follow bc-dataset's ID scheme. Names are from bc-dataset's names table for jp 15.7.2 (bc-dataset commit `f48d1eb`), shown for every version because IDs do not change; status: registry single-source, suite label single-source.

Full data: `jp_vs_en.json` and its detail files.

## Summary

| Count | Value |
|---|---|
| Units only in jp data | 6 |
| Forms only in jp data (units in both) | 6 |
| Enemies only in jp data | 8 |
| Files only in jp data | 129 |
| Files only in en data | 15 |
| Rows only in jp data (row-keyed files) | 21 |
| Placeholder rows left out | 0 |
| Stand-in units left out | 10 |
| Values of stand-in units left out | 737 |
| Rows only in en data (row-keyed files) | 0 |
| Same row, different value (both have the column) | 347 |
| Same row, column in one region only | 201 |
| Other files whose content differs | 146 |

## Units only in jp data

| unit_id | Name (form 0) | Evidence |
|---|---|---|
| 882 | (no name) | unit883.csv only in jp; unitbuy.csv row 882 only in jp; unitlevel.csv row 882 only in jp |
| 883 | (no name) | unit884.csv only in jp; unitbuy.csv row 883 only in jp; unitlevel.csv row 883 only in jp |
| 884 | (no name) | unit885.csv only in jp; unitbuy.csv row 884 only in jp; unitlevel.csv row 884 only in jp |
| 885 | (no name) | unit886.csv only in jp; unitbuy.csv row 885 only in jp; unitlevel.csv row 885 only in jp |
| 886 | (no name) | unit887.csv only in jp; unitbuy.csv row 886 only in jp; unitlevel.csv row 886 only in jp |
| 887 | (no name) | unit888.csv only in jp; unitbuy.csv row 887 only in jp; unitlevel.csv row 887 only in jp |

## Forms only in jp data

A form is new when the unit's form count rises: cell 2 of its row in `nyankoPictureBookData.csv`, at most its file's rows (bc-dataset's rule, single-source). A row of a unit file above that count is shown as a row, not as a form.

| unit_id | form | Name |
|---|---|---|
| 159 | 3 | (no name) |
| 471 | 2 | ブラックライスト |
| 472 | 2 | デカネロン |
| 479 | 2 | グミネコソーダ |
| 567 | 2 | 雷電のチビクロプスネコ |
| 746 | 2 | 不殺の流浪人・緋村剣心 |

## Enemies only in jp data

| enemy_id | Name |
|---|---|
| 792 | (no name) |
| 793 | (no name) |
| 794 | (no name) |
| 795 | (no name) |
| 796 | (no name) |
| 797 | (no name) |
| 798 | (no name) |
| 799 | (no name) |

## Files only in jp data

| File | How compared | Rows |
|---|---|---|
| `AdjustTrackEventToken_Day1_ja.tsv` | file_only | 2 |
| `AdjustTrackEventToken_Gacha_ja.tsv` | file_only | 11 |
| `AdjustTrackEventToken_Invite_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_LegendStageClear_ja.tsv` | file_only | 4 |
| `AdjustTrackEventToken_Purchase_ja.tsv` | file_only | 88 |
| `AdjustTrackEventToken_StageClear_ja.tsv` | file_only | 40 |
| `AdjustTrackEventToken_UserRank_ja.tsv` | file_only | 12 |
| `BeaconEventData.csv` | file_only | 1 |
| `BeaconSetting.csv` | file_only | 1 |
| `Certification011.preset` | file_only | 1 |
| `Certification012.preset` | file_only | 1 |
| `Certification013.preset` | file_only | 1 |
| `Certification014.preset` | file_only | 1 |
| `MapData_055.csv` | file_only | 80 |
| `MapStageDataND_037.csv` | positional | 8 |
| `MapStageDataPR_001.csv` | positional | 17 |
| `MapStageDataPR_002.csv` | positional | 17 |
| `MapStageDataPR_003.csv` | positional | 17 |
| `MapStageDataPR_004.csv` | positional | 32 |
| `MapStageDataSR_029.csv` | positional | 7 |
| `MapStageDataS_436.csv` | positional | 3 |
| `Mission_designation.csv` | file_only | 2 |
| `RoguelikeBonusBuff.json` | file_only | 3980 |
| `RoguelikeBonusBuffSkill.json` | file_only | 908 |
| `RoguelikeBonusChara.json` | file_only | 809 |
| `RoguelikeBonusEffectAbility.json` | file_only | 369 |
| `RoguelikeBonusLotteryGroup.json` | file_only | 835 |
| `RoguelikeBonusLotteryWeight.csv` | file_only | 11 |
| `RoguelikeBonusMapStageLottery.json` | file_only | 117 |
| `RoguelikeBonusPermanent.json` | file_only | 53 |
| `RoguelikeMapSettings.json` | file_only | 53 |
| `Slot_pattern_008.csv` | file_only | 4 |
| `bg1104.json` | file_only | 1 |
| `bg1105.json` | file_only | 1 |
| `bg1106.json` | file_only | 1 |
| `slot_imagegroup_008.csv` | file_only | 6 |
| `stageRND037_00.csv` | positional | 12 |
| `stageRND037_01.csv` | positional | 29 |
| `stageRND037_02.csv` | positional | 16 |
| `stageRND037_03.csv` | positional | 20 |
| `stageRND037_04.csv` | positional | 15 |
| `stageRND037_05.csv` | positional | 16 |
| `stageRPR001_00.csv` | positional | 10 |
| `stageRPR001_01.csv` | positional | 14 |
| `stageRPR001_02.csv` | positional | 14 |
| `stageRPR001_03.csv` | positional | 17 |
| `stageRPR001_04.csv` | positional | 9 |
| `stageRPR001_05.csv` | positional | 14 |
| `stageRPR001_06.csv` | positional | 9 |
| `stageRPR001_07.csv` | positional | 13 |
| `stageRPR001_08.csv` | positional | 10 |
| `stageRPR001_09.csv` | positional | 9 |
| `stageRPR001_10.csv` | positional | 13 |
| `stageRPR001_11.csv` | positional | 10 |
| `stageRPR001_12.csv` | positional | 10 |
| `stageRPR001_13.csv` | positional | 16 |
| `stageRPR001_14.csv` | positional | 24 |
| `stageRPR002_00.csv` | positional | 14 |
| `stageRPR002_01.csv` | positional | 6 |
| `stageRPR002_02.csv` | positional | 6 |
| `stageRPR002_03.csv` | positional | 8 |
| `stageRPR002_04.csv` | positional | 7 |
| `stageRPR002_05.csv` | positional | 14 |
| `stageRPR002_06.csv` | positional | 20 |
| `stageRPR002_07.csv` | positional | 6 |
| `stageRPR002_08.csv` | positional | 14 |
| `stageRPR002_09.csv` | positional | 22 |
| `stageRPR002_10.csv` | positional | 15 |
| `stageRPR002_11.csv` | positional | 18 |
| `stageRPR002_12.csv` | positional | 18 |
| `stageRPR002_13.csv` | positional | 19 |
| `stageRPR002_14.csv` | positional | 21 |
| `stageRPR003_00.csv` | positional | 10 |
| `stageRPR003_01.csv` | positional | 12 |
| `stageRPR003_02.csv` | positional | 16 |
| `stageRPR003_03.csv` | positional | 6 |
| `stageRPR003_04.csv` | positional | 10 |
| `stageRPR003_05.csv` | positional | 23 |
| `stageRPR003_06.csv` | positional | 15 |
| `stageRPR003_07.csv` | positional | 11 |
| `stageRPR003_08.csv` | positional | 13 |
| `stageRPR003_09.csv` | positional | 15 |
| `stageRPR003_10.csv` | positional | 11 |
| `stageRPR003_11.csv` | positional | 26 |
| `stageRPR003_12.csv` | positional | 16 |
| `stageRPR003_13.csv` | positional | 12 |
| `stageRPR003_14.csv` | positional | 26 |
| `stageRPR004_00.csv` | positional | 10 |
| `stageRPR004_01.csv` | positional | 14 |
| `stageRPR004_02.csv` | positional | 14 |
| `stageRPR004_03.csv` | positional | 17 |
| `stageRPR004_04.csv` | positional | 9 |
| `stageRPR004_05.csv` | positional | 14 |
| `stageRPR004_06.csv` | positional | 9 |
| `stageRPR004_07.csv` | positional | 13 |
| `stageRPR004_08.csv` | positional | 10 |
| `stageRPR004_09.csv` | positional | 24 |
| `stageRPR004_10.csv` | positional | 14 |
| `stageRPR004_11.csv` | positional | 20 |
| `stageRPR004_12.csv` | positional | 6 |
| `stageRPR004_13.csv` | positional | 14 |
| `stageRPR004_14.csv` | positional | 22 |
| `stageRPR004_15.csv` | positional | 15 |
| `stageRPR004_16.csv` | positional | 18 |
| `stageRPR004_17.csv` | positional | 18 |
| `stageRPR004_18.csv` | positional | 19 |
| `stageRPR004_19.csv` | positional | 21 |
| `stageRPR004_20.csv` | positional | 23 |
| `stageRPR004_21.csv` | positional | 15 |
| `stageRPR004_22.csv` | positional | 11 |
| `stageRPR004_23.csv` | positional | 13 |
| `stageRPR004_24.csv` | positional | 15 |
| `stageRPR004_25.csv` | positional | 11 |
| `stageRPR004_26.csv` | positional | 26 |
| `stageRPR004_27.csv` | positional | 16 |
| `stageRPR004_28.csv` | positional | 12 |
| `stageRPR004_29.csv` | positional | 26 |
| `stageRS436_00.csv` | positional | 25 |
| `stageRSR029_00.csv` | positional | 27 |
| `stageRSR029_01.csv` | positional | 26 |
| `stageRSR029_02.csv` | positional | 27 |
| `stageRSR029_03.csv` | positional | 25 |
| `stageRSR029_04.csv` | positional | 25 |
| `unit883.csv` | keyed | 3 |
| `unit884.csv` | keyed | 3 |
| `unit885.csv` | keyed | 3 |
| `unit886.csv` | keyed | 3 |
| `unit887.csv` | keyed | 3 |
| `unit888.csv` | keyed | 1 |

## Rows only in jp data

| File | Row | Entity | Values |
|---|---|---|---|
| `t_unit.csv` | 794 | enemy 792 | `270000,3,6,580,0,320,1000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 795 | enemy 793 | `90,3,5,8,20,110,15,0,320,0,0,0` and 101 more |
| `t_unit.csv` | 796 | enemy 794 | `2500000,2,5,40000,40,240,4000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 797 | enemy 795 | `200000,3,8,12000,40,250,750,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 798 | enemy 796 | `2000000,3,3,9500,40,500,6000,0,320,0,1,1` and 101 more |
| `t_unit.csv` | 799 | enemy 797 | `12000,3,20,7500,0,140,800,0,320,0,0,0` and 101 more |
| `t_unit.csv` | 800 | enemy 798 | `2800000,8,23,32000,0,200,5000,0,320,0,0,1` and 101 more |
| `t_unit.csv` | 801 | enemy 799 | `30,1,3,1,0,110,7,0,320,0,0,1` and 101 more |
| `unit160.csv` | 3 | unit 159 form 3 | `3300,5,27,2500,0,405,2750,1100,0,320,0,0` and 107 more |
| `unitbuy.csv` | 882 | unit 882 | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 883 | unit 883 | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 884 | unit 884 | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 885 | unit 885 | `0,0,1500,2000,3200,4800,6800,9200,12000,15200,18800,22800` and 51 more |
| `unitbuy.csv` | 886 | unit 886 | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitbuy.csv` | 887 | unit 887 | `0,0,7800,9800,14800,21800,42500,64300,93200,118000,197400,513500` and 51 more |
| `unitlevel.csv` | 882 | unit 882 | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 883 | unit 883 | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 884 | unit 884 | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 885 | unit 885 | `20,20,20,20,20,20,10,10,10,10,10,10` and 8 more |
| `unitlevel.csv` | 886 | unit 886 | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |
| `unitlevel.csv` | 887 | unit 887 | `20,20,20,20,20,20,10,10,5,5,5,5` and 8 more |

## Same row, different value or column in one region only

`(none)` means that region's row does not have the column: its file is narrower, which is a format difference, not a value.

| File | Row | Entity | Column | jp | en |
|---|---|---|---|---|---|
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_52 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_53 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_54 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_55 | `-1` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_56 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_57 | `-1` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_58 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_59 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_60 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_61 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_62 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_63 | `1` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_64 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_65 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_66 | `-1` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_67 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_68 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_69 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_70 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_71 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_72 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_73 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_74 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_75 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_76 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_77 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_78 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_79 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_80 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_81 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_82 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_83 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_84 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_85 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_86 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_87 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_88 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_89 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_90 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_91 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_92 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_93 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_94 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_95 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_96 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_97 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_98 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_99 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_100 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_101 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_102 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_103 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_104 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_105 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_106 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_107 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_108 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_109 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_110 | `-1` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_111 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_112 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_113 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_114 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_115 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_116 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_117 | `0` | (none) |
| `unit160.csv` | 0 | unit 159 form 0 (冥界のカリファ) | col_118 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_52 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_53 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_54 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_55 | `-1` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_56 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_57 | `-1` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_58 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_59 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_60 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_61 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_62 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_63 | `1` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_64 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_65 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_66 | `-1` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_67 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_68 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_69 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_70 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_71 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_72 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_73 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_74 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_75 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_76 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_77 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_78 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_79 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_80 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_81 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_82 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_83 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_84 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_85 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_86 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_87 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_88 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_89 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_90 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_91 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_92 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_93 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_94 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_95 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_96 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_97 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_98 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_99 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_100 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_101 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_102 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_103 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_104 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_105 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_106 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_107 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_108 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_109 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_110 | `-1` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_111 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_112 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_113 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_114 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_115 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_116 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_117 | `0` | (none) |
| `unit160.csv` | 1 | unit 159 form 1 (冥界のＸカリファ) | col_118 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_52 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_53 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_54 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_55 | `-1` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_56 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_57 | `-1` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_58 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_59 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_60 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_61 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_62 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_63 | `1` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_64 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_65 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_66 | `-1` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_67 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_68 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_69 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_70 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_71 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_72 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_73 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_74 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_75 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_76 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_77 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_78 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_79 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_80 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_81 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_82 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_83 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_84 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_85 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_86 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_87 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_88 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_89 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_90 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_91 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_92 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_93 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_94 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_95 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_96 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_97 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_98 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_99 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_100 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_101 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_102 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_103 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_104 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_105 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_106 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_107 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_108 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_109 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_110 | `-1` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_111 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_112 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_113 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_114 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_115 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_116 | `0` | (none) |
| `unit160.csv` | 2 | unit 159 form 2 (冥界のＸＸカリファ) | col_117 | `0` | (none) |

348 more entries are in `jp_vs_en.json` and its detail files.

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
