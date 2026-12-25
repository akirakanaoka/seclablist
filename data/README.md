# 初回移行のデータ

[移行元](https://github.com/akirakanaoka/seclablist/blob/97c2281e1007d3748b79e5d4a1f7f43cf06914a1/README.md)の記載を保存したもの。現所属の確認状況を示すデータではない。[既存PRの検証](../reviews/2026-12-25.md)は別に管理する。

- institutions.json は機関名の原表記74種。情報学研究所と国立情報学研究所など、表記だけでは統合していない。
- labs.json は機関と名称でまとめた研究室・拠点・学科等122組。個人のみの項目では unit は null。
- researchers.json は敬称と前後空白を除いた氏名236種。延べ252件。同名は暫定的に同じIDを参照し、本人確認後に必要に応じて分割する。氏名数は実人数を保証しない。
- entries.json の配列順が表示順。section は元の2区分（lab_site 114件、other 37件）。visible はコメントによる非表示を区別する。parent は原文の字下げを表す。format は表記の復元用。IDは並べ替えても振り直さない。
- E086、E087、E104 は非表示。表示148行のうち E071 は E020 と同一。E107 と E136 は同じ研究室でリンク先と区分が異なるため両方保持した。
- README.template.md は見出しや説明文を保持する。「その他」のresearchmap検索リンクは掲載件数に含めない。

リポジトリ直下で Python 3 の標準ライブラリだけで実行できる。

    python scripts/render.py
    python scripts/render.py --write

引数なしでは参照関係とREADMEの一致を確認する。--write はREADME全体を再生成する。既存のREADME直接編集を取り込んでから実行し、差分を確認すること。
