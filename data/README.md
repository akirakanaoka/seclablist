# ディレクトリのデータとREADME生成

[初回移行元](https://github.com/akirakanaoka/seclablist/blob/97c2281e1007d3748b79e5d4a1f7f43cf06914a1/README.md)の記載を構造化したデータを更新している。確認根拠や判定の記録は [reviews/](../reviews/) で管理する。

- `institutions.json`：機関IDと機関名。
- `institution_readings.json`：同じ機関IDに対応する読み（ひらがな）。新規機関を追加する際は必ず両方を更新する。正式名称の読みで並べ、「公立」「国立」などから始まる名称もそのまま扱う。読みは表示には使わない。
- `labs.json`：研究室・拠点・学科等のIDと名称、所属機関。個人のみの項目では unit は null。
- `researchers.json`：敬称と前後空白を除いた氏名。本人確認済みの重複所属は同じIDを使用する。同名の名寄せには暫定的なものもあるため、同姓同名の別人と確認した場合はIDを分割する。
- `entries.json`：掲載項目。section は独自研究室サイト（lab_site）と教員紹介等（other）。visible は公開の可否。非表示項目はデータに残し、READMEには出力しない。parent と duplicate_of は過去の関連項目の参照。format は旧READMEの表記復元用で、氏名省略・別行表示・敬称の扱いは現行表示でも維持する。IDは並べ替えても振り直さない。
- `README.template.md`：READMEの説明、掲載基準、更新履歴、一覧・集計・最終更新日のプレースホルダー。
- `README.metadata.json`：表示内容のハッシュと最終更新日。生成スクリプトが管理する（手作業では更新しない）。

README は機関名の読み（五十音順）でグループ化し、同一機関内では独自研究室サイトを先に、教員紹介等を後に掲載する。同一区分の中では entries の配列順を維持する。掲載機関数は公開項目の機関ID数、掲載項目数は visible=true の行数、氏名掲載教員数は表示する研究者IDの重複を除いた数（氏名省略の項目のみで参照されるIDを含まない）。学生募集状況を数えるものではない。

## 生成・検証

リポジトリ直下で Python 3 の標準ライブラリだけで実行できる。

```sh
python scripts/render.py --write
python scripts/render.py
python -m unittest discover -s scripts -p 'test_*.py'
```

`--write` は README を再生成し、日付以外の生成内容に変更がある場合のみ、日本時間で最終更新日とハッシュを `README.metadata.json` に記録する。変更がなければ日付もハッシュも維持する。引数なしでは参照関係、メタデータ、READMEの一致を検証する。日付が変わってもチェック結果は変わらない。

READMEを直接編集せず、データまたはテンプレートを更新してから再生成し、READMEとメタデータを同じコミットに含める。
