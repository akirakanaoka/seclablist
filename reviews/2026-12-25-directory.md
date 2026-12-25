# 研究室・教員リストの全件調査（2026年12月25日）

[調査時点の151件](https://github.com/akirakanaoka/seclablist/blob/69a4f78fa3f635bee7e3443828312ad11f9cba25/data/entries.json)に対する一次調査。公開用の一覧には未反映。表の大学名・教員名はすべて**変更前**。IDから元の掲載先、右端の番号から照合資料を開ける。

## 判定の内訳

|主判定|件数|扱い|
|---|---:|---|
|[更新](#更新)|41|所属・名称・教員構成などを変更する案。行中の保留事項は別途判断する。|
|[リンク](#リンク)|20|案内先の変更候補。大学紹介しかない場合は掲載区分も見直す。|
|[退避](#退避)|10|進学先としての現行一覧から外し、履歴に残す候補。本人の研究活動や全員の退職を意味しない。|
|[統合](#統合)|4|重複や共同研究室をまとめる案。参照先のIDとURLは残す。|
|[確認](#確認)|24|情報の不足や不一致があるため現状を保留。|
|[維持](#維持)|49|今回の調査で掲載を変えるだけの根拠がなく、現状を維持。|
|[非表示](#非表示)|3|原本のHTMLコメント内にあった項目。引き続き非表示。|

## 先に確認したい項目

- **研究室が存続し、指導者が変わった例**　E002の筑波大学MDLは残し、移った教員の研究室を別に扱う。E110の大阪大学の現研究室を、旧所属の異なるE074と二重登録しない。
- **活動を終えた例**　E052は研究室自身、E094は大学、E141は大学と本人略歴で終了・定年を確認できる。名誉教授の記載や名簿からの消失だけでは閉鎖を確定しない。
- **同じ研究室を指す例**　E071はE020と完全一致。E136とE107はURLが異なるため、大学案内と研究室サイトの両方を残す。

## 判断の前提

- 表示中148件と非表示3件を対象に、掲載先の取得、研究室単位の検索、掲載氏名236表記の検索を実施。延べ252名分には重複を含む。氏名の一致だけでは人物を統合しない。
- 大学・研究室の公開情報を優先。検索結果の抜粋、研究者データベース、過去の資料を含む。取得時点のキャッシュや名簿の年度に差があり、全員の現職、兼務、学生募集を保証するものではない。
- URL欄は閲覧ツールでの結果。HTTPステータスの実測ではない。再取得にはHTTPSでの再照会を含む。結果混在はE020とE071で同じURLの取得結果が異なったもの。取得78件、再取得4件、案内のみ2件、文字化け2件、結果混在1件、未取得64件。未取得だけを理由に掲載を外さない。
- [旧PR #40・#41・#42の再検証](2026-12-25.md)をE134、E035、E041、E075に反映した。客員を除く既存の方針を維持し、特任・特命・研究員は職名を明記して個別に判断する。

## 更新

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E002](http://www.mdl.cs.tsukuba.ac.jp/ja/)|筑波大学 機械学習/データマイニング研究室<br>佐久間淳|取得|佐久間淳は東京科学大学。筑波大のMDLは教員欄に福地一斗を掲載。筑波の項目を残し、東京科学大学側を分ける。|[1](https://strdb.s.isct.ac.jp/html/100003315_ja.html) [2](https://sites.google.com/view/junsakuma/) [3](https://www.mdl.cs.tsukuba.ac.jp/ja/members/)|
|[E010](http://www.sec.ee.kagu.tus.ac.jp/)|東京理科大学 岩村研究室<br>岩村惠市、佐藤光哉|未取得|岩村研究室の教員欄は岩村惠市。佐藤光哉は電気通信大学の教員情報に掲載。|[1](https://www.rs.tus.ac.jp/iwamuralab/members.html) [2](https://d3ctc1v6gkh7de.cloudfront.net/research/information/teacher/750) [3](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201801015732987466)|
|[E011](http://www.research.kobe-u.ac.jp/eng-es3/)|神戸大学 情報通信研究室（ES3）<br>森井昌克、白石善明、高野泰洋|案内のみ|白石・葛野研究室に改称。白石善明、葛野弘樹、森井昌克（特命）を掲載。高野泰洋は公立千歳科学技術大学に掲載。|[1](https://sites.google.com/gsuite.kobe-u.ac.jp/es3/member) [2](https://www.chitose.ac.jp/course/teacher/22)|
|[E016](https://callisto.comlab.soft.iwate-pu.ac.jp/)|岩手県立大学 分散システム学講座<br>高田豊雄、ベッドB.ビスタ、小倉加奈代|未取得|高田豊雄は南山大学。岩手県立大での任期は2025年3月まで。旧講座紹介の残る2名は再確認。|[1](https://porta.nanzan-u.ac.jp/research/view?l=ja&o=affiliation&sl=ja&sm=field&sp=24&u=105072) [2](https://www.soft.iwate-pu.ac.jp/study/lookat/bacesystem/)|
|[E018](http://isec.ec.okayama-u.ac.jp/home/index_jp.html)|岡山大学 野上・日下研<br>野上保之、日下卓也、小寺雄太|未取得|情報セキュリティ工学研究室（野上・小寺研究室）へ。日下卓也は2023年4月から島根大学。|[1](https://isec.ec.okayama-u.ac.jp/) [2](https://isec.ec.okayama-u.ac.jp/home/member.html) [3](https://www.staffsearch.shimane-u.ac.jp/kenkyu/search/3e1d2ceb59e6d3ace97ee544d196cf77/detail)|
|[E019](http://www.ec.okayama-u.ac.jp/~dist/)|岡山大学 分散システム構成学研究室<br>舩曵信生、栗林稔|未取得|分散システム構成学の大学案内あり。栗林稔は2023年9月から東北大学。舩曵信生の現指導体制は再確認。|[1](https://www.cne.okayama-u.ac.jp/research/section06/) [2](https://www.isl.is.tohoku.ac.jp/front_page/members/kuribayashi/kuribayashi-profile/)|
|[E020](http://www.iec.hiroshima-u.ac.jp/)|広島大学 計算機基礎学研究室<br>中西透、北須賀輝明、今井克暢|取得|研究室掲載の常勤教員は中西透、北須賀輝明、連卓涛。今井克暢の現所属は未確定。E071とまとめる。|[1](https://iec.hiroshima-u.ac.jp/public/members/)|
|[E021](http://inet-lab.naist.jp/about-inet-lab/)|奈良先端科学技術大学院大学 情報基盤システム学研究室<br>藤川和利、新井イスマイル、垣内正年、油谷暁|取得|藤川和利とARAYA Kibrom Destaを掲載。油谷・垣内は客員。新井イスマイルはパーベイシブ・インテリジェンス研究室に分ける。|[1](https://isw3.naist.jp/Research/cs-inet-ja.html) [2](https://isw3.naist.ac.jp/Research/cs-pi-ja.html)|
|[E022](http://iplab.naist.jp/)|奈良先端科学技術大学院大学 サイバーレジリエンス構成学研究室<br>門林雄基、妙中雄三、Doudou Fall|取得|門林雄基・妙中雄三に加えMuhammad Muzamil Aslamを確認。Doudou Fallは現教員欄に見当たらず、転出先は未確定。|[1](https://isw3.naist.jp/Research/cs-ip-ja.html)|
|[E023](http://www.iselab.jp)|奈良先端科学技術大学院大学 情報セキュリティ工学研究室<br>林優一、藤本大介、キムヨンウ|取得|林優一・藤本大介に鍛治秀伍・北澤太基を追加する案。キムヨンウは客員准教授のため現行の客員除外方針を適用。|[1](https://www.iselab.jp/member.html)|
|[E025](http://www.asl.cs.ritsumei.ac.jp/)|立命館大学 毛利研究室（システムソフトウェア研究室）<br>毛利公一、鄭俊俊|取得|毛利公一を維持。鄭俊俊は2024年4月から広島大学。客員は追加しない。|[1](https://www.asl.cs.ritsumei.ac.jp/%25E3%2583%25A1%25E3%2583%25B3%25E3%2583%2590) [2](https://seeds.office.hiroshima-u.ac.jp/profile/ja.c1b1491e563a3c40520e17560c007669.html)|
|[E031](http://kmlab.iis.u-tokyo.ac.jp/index_j.html)|東京大学 松浦研究室<br>松浦幹太、Miodrag Mihaljevic|再取得|2026年7月の名簿に松浦幹太と講師の田村研輔。Miodrag Mihaljevicの現職区分は保留。|[1](https://kmlab.iis.u-tokyo.ac.jp/members_j.html)|
|[E034](http://www.yamagula.ic.i.u-tokyo.ac.jp/)|東京大学 山口利恵研究室<br>山口利恵、Mhd Irvan|取得|山口利恵と特任講師Mhd Irvanに加え特任助教の小林良輔を確認。|[1](https://www.yamagula.ic.i.u-tokyo.ac.jp/members.html)|
|[E035](http://crypto.mist.i.u-tokyo.ac.jp/)|東京大学 高木研究室<br>高木剛、工藤桃成|未取得|高木・高安研究室へ。高木剛、高安敦、相川勇輔、小貫啓史を掲載し、工藤桃成は福岡工業大学へ。旧PR #41。|[1](https://crypto.mist.i.u-tokyo.ac.jp/) [2](https://www.keisu.t.u-tokyo.ac.jp/faculty/?c=mist) [3](https://www.u-tokyo.ac.jp/focus/ja/people/k0001_05126.html) [4](https://researcherdb02.fit.ac.jp/html/100000071_ja.html)|
|[E039](http://www.net.itc.nagoya-u.ac.jp/lab/)|名古屋大学 村瀬・嶋田研究室<br>村瀬勉、嶋田創、山口由紀子|取得|現URLは嶋田研究室。山口由紀子は研究員欄。村瀬研究室の別ページと分け、研究員の扱いを確認。|[1](https://www.net.itc.nagoya-u.ac.jp/lab/) [2](https://www.net.itc.nagoya-u.ac.jp/lab/murase/index.php)|
|[E042](http://shinoda-www.jaist.ac.jp/)|北陸先端科学技術大学院大学 篠田研究室<br>篠田陽一、知念賢一、宇多仁|取得|宇多・篠田研究室に変更。宇多仁、篠田陽一、阿部涼介。知念賢一はE043で再確認。|[1](https://shinoda-www.jaist.ac.jp/index.html.ja) [2](https://fp.jaist.ac.jp/public/Default2.aspx?id=403)|
|[E046](http://lab.iisec.ac.jp/~hashimoto_lab/)|情報セキュリティ大学院大学 橋本研究室<br>橋本正樹|未取得|香川大学の橋本正樹研究室へ。E045の配下から独立させる。|[1](https://www.eng.kagawa-u.ac.jp/~hashimoto_lab/member_hashimoto.html) [2](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201001090875908683)|
|[E053](http://lab.iisec.ac.jp/~yuasa/lab.html)|情報セキュリティ大学院大学 湯浅研究室<br>湯淺墾道|取得|湯淺墾道は明治大学の専任教授。明治大学の教員紹介へ。|[1](https://www.meiji.ac.jp/mugs2/faculty/yuasa-harumichi.html) [2](https://www.iisec.ac.jp/education/professors/)|
|[E057](http://lab.iisec.ac.jp/~matsui_lab/)|情報セキュリティ大学院大学 松井俊浩研究室<br>松井俊浩|取得|松井俊浩は東京情報デザイン専門職大学に掲載。旧研究室の扱いは別途確認。|[1](https://www.tid.ac.jp/contents/professor/toshihiro-matsui/) [2](https://www.iisec.ac.jp/education/professors/)|
|[E059](http://www.nm.cs.uec.ac.jp/)|電気通信大学 沼尾研究室<br>沼尾雅之|未取得|沼尾雅之は2024年4月から東京情報デザイン専門職大学。大学教員紹介へ。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901061460635206) [2](https://www.tid.ac.jp/contents/professor/)|
|[E062](http://sakiyama-lab.jp/)|電気通信大学 﨑山研究室<br>﨑山一男|取得|﨑山・李・宮原研究室。﨑山一男、李陽、宮原大輝を掲載。E064も参照。|[1](https://sakiyama-lab.jp/member/)|
|[E068](https://www.net.lab.uec.ac.jp/index.html)|電気通信大学 加藤・大坐畠研究室<br>加藤聰彦、大坐畠智、山本嶺|取得|大坐畠・山本研究室。大坐畠智と山本嶺を掲載。加藤聰彦は大学の名誉教授等の区分。|[1](https://www.net.lab.uec.ac.jp/) [2](https://www.researchportal.office.uec.ac.jp/esploro/profile/%E3%82%AB%E3%83%88%E3%82%A6_%E3%83%88%E3%82%B7%E3%83%92%E3%82%B3)|
|[E069](https://sites.google.com/site/koikelabo/)|東京工業大学 小池研究室<br>小池英樹、宮藤詩緒|取得|東京科学大学へ大学名変更。小池研究室と宮藤詩緒の研究室ページを分ける候補。|[1](https://www.vogue.cs.titech.ac.jp/top) [2](https://www.sar.comp.isct.ac.jp/ja/members/miyafuji-shio/)|
|[E070](http://www.security.mot.titech.ac.jp/)|東京工業大学 尾形研究室<br>尾形わかは|未取得|東京科学大学へ大学名変更。尾形わかはのセンター教員紹介を案内先候補に。|[1](https://cybersecurity.c.titech.ac.jp/profs/ogata.html) [2](https://www.crypt.ict.e.titech.ac.jp/users/wakaha/indexj.html)|
|[E074](http://www-infosec.ist.osaka-u.ac.jp/)|大阪大学 藤原研究室<br>藤原融、安永憲司、矢内直人、Jason Paul Miranda Cruz|未取得|藤原融は島根大、安永憲司は東京科学大。大阪大資料にCruzの退職記載あり。矢内直人の現所属は保留。五十部研究室（E110）との混同に注意。|[1](https://www.ist.osaka-u.ac.jp/files/overview/publication/publicationIstPlaza_No18.pdf#page=82) [2](https://www.staffsearch.shimane-u.ac.jp/kenkyu/search/1412e66ccaf311ad4bd81449a5f8a39e/detail) [3](https://tcc.c.titech.ac.jp/yasunaga/) [4](https://www.janog.gr.jp/meeting/janog57/wp-content/uploads/2025/12/janog57-pqc-takahashi_yanai.pdf#page=3) [5](https://www.crypt-sec.ist.osaka-u.ac.jp/ja)|
|[E075](https://cy2sec.comm.eng.osaka-u.ac.jp/miyaji-lab/index-jp.html)|大阪大学 宮地研究室<br>宮地充子、鄭振牟、高野祐輝、奥村伸也|取得|宮地充子・奥村伸也・樽谷優弥を掲載。鄭振牟と高野祐輝を同研究室の行から外す候補。旧PR #42の王先生は現行名簿に見当たらない。|[1](https://cy2sec.comm.eng.osaka-u.ac.jp/miyaji-lab/index-jp.html)|
|[E078](http://www.aoki.ecei.tohoku.ac.jp/index-j.html)|東北大学 青木研究室<br>青木孝文、伊藤康一|未取得|青木・伊藤（康）研究室へ。青木孝文、伊藤康一に加え特任准教授の前田圭介を確認。|[1](https://www.aoki.ecei.tohoku.ac.jp/members/)|
|[E084](http://research.nii.ac.jp/~iechizen/official/index.html)|情報学研究所 越前研究室<br>越前功|取得|機関名を国立情報学研究所へ統一。E133の機関IDと照合し、越前研究室を維持。|[1](https://research.nii.ac.jp/~iechizen/official/members.html) [2](https://www.soken.ac.jp/faculty-directory/detail/informatics-echizenisao.html)|
|[E085](http://research.nii.ac.jp/sonehara-lab/index.html)|情報学研究所 曽根原研究室<br>曽根原登|取得|国立情報学研究所での在職期間と津田塾大学の所属情報あり。現在の指導継続は要確認。|[1](https://cps.tsuda.ac.jp/e69ab900000008c0-att/190409_sonehara-profile.pdf#page=1) [2](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201101043477275734)|
|[E089](http://www.sos.info.hiroshima-cu.ac.jp/)|広島市立大学 組み込みデザイン研究室<br>中田明夫、島和之、双紙正和、村田佳洋、佐藤康臣|未取得|2023年4月から組込みデザイン研究グループ。中田明夫、双紙正和、村田佳洋、佐藤康臣。島和之は2021年に別研究室へ。|[1](https://www.sos.info.hiroshima-cu.ac.jp/index.html) [2](https://mail.sos.info.hiroshima-cu.ac.jp/)|
|[E095](https://d-trust.sfc.wide.ad.jp)|慶應義塾大学 手塚研究室・村井合同研究室 Digital Trust<br>手塚悟|取得|現サイトはDigital Trust（手塚研究会）。手塚悟の指導と明記。旧合同研究室表記を見直す。|[1](https://d-trust.sfc.wide.ad.jp/)|
|[E097](https://www.facebook.com/FunTakahashiNakamuraLab/)|はこだて未来大学 中村嘉隆研究室<br>中村嘉隆|未取得|中村嘉隆は京都橘大学工学部教授。旧Facebookリンクを教員紹介へ変更し、個人欄に移す案。|[1](https://kenkyu.tachibana-u.ac.jp/ktuhp/KgApp?resId=S000304) [2](https://www.tachibana-u.ac.jp/research_area/general_academic/cire/cire_staff.html)|
|[E100](http://www.keisana.ike.tottori-u.ac.jp/)|鳥取大学 社会情報システム/計算機応用研究室<br>菅原一孔、川村尚生、高橋健一、笹間俊彦|未取得|現在の教員欄は川村尚生、高橋健一、東野正幸。笹間俊彦は知能システム制御研究室に掲載。菅原一孔の現職は保留。|[1](https://www.keisana.eecs.tottori-u.ac.jp/?Member=) [2](https://isc.eecs.tottori-u.ac.jp/official/doku.php?id=member)|
|[E103](http://www.net.cs.tuat.ac.jp/)|東京農工大学 山井研究室<br>山井成良、北川直哉|取得|山井成良と中川令を掲載。北川直哉は国立情報学研究所の教員紹介へ。|[1](https://www.net.cs.tuat.ac.jp/member/) [2](https://www.nii.ac.jp/faculty/architecture/kitagawa_naoya/)|
|[E106](http://iseclab.ec.t.kanazawa-u.ac.jp/ja/index.html)|金沢大学 情報セキュリティ研究室<br>満保雅浩、鄭振牟|取得|指導教員欄は満保雅浩・江村恵太（2025年4月更新）。鄭振牟の現所属は確定せず。|[1](https://iseclab.ec.t.kanazawa-u.ac.jp/ja/member.html)|
|[E109](http://eus-lab1.sakura.ne.jp/)|兵庫県立大学大学院 IoTシステム研究室<br>中本幸一|未取得|中本幸一は2023年4月からノートルダム清心女子大学。旧IoTシステム研究室の承継は未確定。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901059764827832) [2](https://www.ndsu.ac.jp/department/staff_list.php?c=staff_view&pk=17180737650021&return_category=)|
|[E110](https://www.ai.u-hyogo.ac.jp/~isobe/)|兵庫県立大学大学院 暗号・情報セキュリティ研究グループ<br>五十部孝典|未取得|五十部孝典は大阪大学大学院情報科学研究科。暗号基盤講座の五十部研究室へ。|[1](https://search.rdb.osaka-u.ac.jp/ja/24f1804870fd25fc.html) [2](https://www.crypt-sec.ist.osaka-u.ac.jp/ja)|
|[E111](https://secarchlab.github.io/)|兵庫県立大学大学院 セキュアアーキテクチャ研究室<br>栗原淳|取得|栗原淳は2026年1月に東京科学大学へ。兵庫県立大学の在学生への言及もあり、旧研究室の閉鎖は断定しない。|[1](https://sec.comp.isct.ac.jp/repo/lab-info-20260115.pdf#page=3) [2](https://sec.comp.isct.ac.jp/) [3](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201901005849225399)|
|[E114](https://www.klab.is.sci.toho-u.ac.jp/)|東邦大学 金岡研究室<br>金岡晃|再取得|ユーザブルセキュリティ研究室（金岡研究室）の併記を提案。訪問教授は追加しない。|[1](https://www.klab.is.sci.toho-u.ac.jp/member/) [2](https://juken.toho-u.ac.jp/labo/sci/is/chinou/post-227.html)|
|[E118](https://www.fun.ac.jp/faculty/shirase-masaaki)|はこだて未来大学 白勢政明|取得|大学名を公立はこだて未来大学に統一。白勢政明の紹介は維持。|[1](https://www.fun.ac.jp/faculty/shirase-masaaki/)|
|[E134](http://sun.ac.jp/siebold/sec/)|長崎県立大学 情報セキュリティ学科<br>日下部茂、小松文子、チャットウィチェンチャイ ソムチャイ、松崎なつめ、加藤雅彦、山口文彦、穴田啓晃、岡田雅之、喜多義弘、齋藤正也、星野文学、島成佳、小林信博|取得|公式一覧の13名を候補とする。原本から7名を外し7名を追加する案。詳細は旧PR #40の再検証表を参照。|[1](https://www.sun.ac.jp/security/instructor/)|

## リンク

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E012](https://windy.mind.meiji.ac.jp/)|明治大学 菊池研究室<br>菊池浩明|未取得|明治大学の菊池浩明の教員ページから直接リンクされる研究室へ。|[1](https://www.kikn.fms.meiji.ac.jp/) [2](https://www.meiji.ac.jp/ims/faculty/mkmht000000abukg.html)|
|[E024](http://www.cysec.cs.ritsumei.ac.jp/)|立命館大学 サイバーセキュリティ研究室<br>上原哲太郎|未取得|2026年5月のメンバー欄で上原哲太郎を確認。新ドメインのメンバー欄を候補に。|[1](https://cysec.ise.ritsumei.ac.jp/members/)|
|[E032](http://www.os.ecc.u-tokyo.ac.jp/)|東京大学 品川研究室<br>品川高廣|未取得|2026年10月の教員欄に品川高廣。新しい研究室ドメインの案内へ。|[1](https://www.os.is.s.u-tokyo.ac.jp/member/)|
|[E076](http://tama.sirt.osaka/)|大阪大学 情報セキュリティ　猪俣研究室<br>猪俣敦夫|未取得|大阪大学D3センターの猪俣研究室メンバー紹介へ。|[1](https://spa.d3c.osaka-u.ac.jp/?page_id=54)|
|[E088](http://www0.info.kanagawa-u.ac.jp/~matsuo/)|神奈川大学 松尾和人研究室<br>松尾和人|未取得|神奈川大学の松尾和人の教員紹介から研究室への導線あり。|[1](https://www.kanagawa-u.ac.jp/professor/details/details_101861.html)|
|[E090](http://nmana.kanagawa-it.ac.jp/)|神奈川工科大学 マナブ研<br>岡本学|未取得|マナブ研の公式ページと大学のセキュア・バリアフリー研究室紹介を参照。|[1](https://manabulab.sakura.ne.jp/) [2](https://kait.jp/research/navi/mokamoto.html)|
|[E099](http://www2.kanazawa-it.ac.jp/senlab/)|金沢工業大学 千石靖研究室<br>千石靖|未取得|金沢工業大学の千石靖研究室ガイドを候補に。|[1](https://kitnet.jp/laboratories/labo0086/index.html)|
|[E102](http://www.ocsl.jt.u-tokai.ac.jp/)|東海大学 大東研究室<br>大東俊博|未取得|大東研究室のGitHub Pagesと大学紹介を照合。|[1](https://ohigashi-lab.github.io/) [2](https://www.u-tokai.ac.jp/ud-information-and-telecommunication-engineering/research-introduction/ohigashi_toshihiro/)|
|[E116](http://professor.kanagawa-u.ac.jp/eng/systems/prof06.html)|神奈川大学 森田光|未取得|神奈川大学の森田光の教員紹介へ。|[1](https://www.kanagawa-u.ac.jp/professor/details/details_101708.html)|
|[E119](https://www.jaist.ac.jp/areas/sn/laboratory/fujisaki.html)|北陸先端科学技術大学院大学 藤﨑研究室<br>藤﨑英一郎|未取得|JAISTの藤﨑英一郎の現行研究者総覧と本人ページを参照。|[1](https://fp.jaist.ac.jp/public/Default2.aspx?id=664&l=0) [2](https://www.jaist.ac.jp/~fujisaki/)|
|[E120](http://www.teu.ac.jp/info/lab/project/com/dep.html?id=121)|東京工科大学 情報セキュリティ研究室<br>宇田隆哉|未取得|東京工科大学の情報セキュリティ研究室（宇田研究室）の紹介へ。|[1](https://www.teu.ac.jp/research/labos/computer-science/advanced/info/03.html)|
|[E123](http://evaweb.u-toyama.ac.jp/html/74_ja.html)|富山大学 沖野浩二|未取得|富山大学総合情報基盤センターに沖野浩二の掲載あり。|[1](https://www.itc.u-toyama.ac.jp/about/staff.html)|
|[E128](http://soar-rd.shinshu-u.ac.jp/profile/ja.WUnUbpkh.html)|信州大学 田中清|未取得|信州大学の田中清の教員情報と田中・エルナン研究室の紹介あり。|[1](https://soar-rd.shinshu-u.ac.jp/search/detail.html?lang=ja&systemId=WUnUbpkh) [2](https://www.shinshu-u.ac.jp/faculty/engineering/eict/laboratory/cat/post_21/)|
|[E129](https://research.dl.saga-u.ac.jp/profile/ja.0fa3191b99e2d474.html)|佐賀大学 堀良彰|未取得|佐賀大学の教職員紹介に堀良彰の掲載あり。|[1](https://lecture.is.saga-u.ac.jp/msis/g-csit-jp/staff/) [2](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901085542209910)|
|[E130](http://www.sist.ac.jp/thlab/oishi.html)|静岡理工科大学 情報・物理セキュリティ研究室<br>大石和臣|未取得|静岡理工科大学の大石和臣の研究室紹介へ。|[1](https://www.sist.ac.jp/informatics/computer/laboratory/oishi/)|
|[E138](http://www.koidelab.net/koide/koide/Welcome.html)|九州大学 小出洋|未取得|九州大学の情報システムセキュリティ研究室（小出洋）へ。|[1](https://www.eng.kyushu-u.ac.jp/research-education/labs/lab-post-2630/)|
|[E144](https://www.kait.jp/ug_gr/undergrad/info_science/infoNW_com/academic/okamoto.html)|神奈川工科大学 コンピュータウイルス対策研究室<br>岡本剛|未取得|神奈川工科大学のコンピュータウイルス対策研究室（岡本剛）の紹介へ。|[1](https://kait.jp/research/navi/tokamoto.html)|
|[E145](http://www.bunkyo.ac.jp/faculty/fac-info/information-systems/faculty/index.html)|文教大学 青木和麻呂|未取得|文教大学の青木和麻呂の教員紹介へ。|[1](https://www.bunkyo.ac.jp/department/information/professor/) [2](https://www.bunkyo.ac.jp/faculty/gs-info/education/professor/)|
|[E146](https://www.akita-pu.ac.jp/stic/souran/scholar/detail.php?id=356)|秋田県立大学 山口高康|未取得|山口高康の大学教員紹介と研究室のメンバー欄を確認。研究室サイト欄への移動候補。|[1](https://www.mse.akita-pu.ac.jp/teachingstaff/) [2](https://www.cps.akita-pu.ac.jp/members/)|
|[E147](http://univdb.rikkyo.ac.jp/view?l=ja&u=100002214&k=%E5%AE%89%E7%94%B0%E3%80%80%E9%9B%85%E5%93%89&kc=1&sm=keyword&sl=ja&sp=1)|立教大学 安田雅哉|未取得|立教大学の安田雅哉の研究者詳細を参照。余分な検索パラメータを省く。|[1](https://univdb.rikkyo.ac.jp/view?l=ja&u=100002214)|

## 退避

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E028](http://www.goto.info.waseda.ac.jp/index-j.html)|早稲田大学 後藤研究室<br>後藤滋樹|取得|後藤滋樹は名誉教授。最終講義の案内あり。同姓の別研究室へリンクを変更しない。|[1](https://w-rdb.waseda.jp/html/100002458_ja.html) [2](https://www.goto.info.waseda.ac.jp/goto-last-lecture.html)|
|[E041](http://grampus.jaist.ac.jp/miyaji-lab/index-jp.html)|北陸先端科学技術大学院大学 宮地研究室<br>宮地充子、面和成、布田裕一、蘇春華、田中覚|未取得|宮地充子のJAIST在職は2023年3月まで。大阪大E075、筑波大E005は別管理。布田裕一は東京工科大、蘇春華は会津大。田中覚の同定は保留。旧PR #42。|[1](https://www.secomzaidan.jp/tokutei/security2/interview/miyaji/index.html) [2](https://cy2sec.comm.eng.osaka-u.ac.jp/miyaji-lab/index-jp.html) [3](https://jyuken.teu.ac.jp/grad/lab/cs/index2.html?id=178) [4](https://sulab-sever.u-aizu.ac.jp/members)|
|[E050](http://lab.iisec.ac.jp/~sato/index.html)|情報セキュリティ大学院大学 佐藤研究室<br>佐藤直|文字化け|佐藤直の本人略歴に2017年退職の記載あり。元ページは文字化け。|[1](https://cybercell.info/) [2](https://www.iisec.ac.jp/education/professors/)|
|[E052](http://lab.iisec.ac.jp/~harada_lab/)|情報セキュリティ大学院大学 原田研究室<br>原田要之助|取得|研究室自身が2019年3月での活動終了を明記。|[1](https://www.iisec.ac.jp/education/professors/)|
|[E054](http://lab.iisec.ac.jp/~hayashi_lab/)|情報セキュリティ大学院大学 林研究室<br>林紘一郎|取得|林紘一郎は名誉教授。現役の研究室としての掲載を見直す。|[1](https://lab.iisec.ac.jp/~hayashi/) [2](https://www.iisec.ac.jp/education/professors/)|
|[E065](http://www.yoshiura.hc.uec.ac.jp/cgi-bin/wiki/wiki.cgi?page=FrontPage)|電気通信大学 吉浦・市野研究室<br>吉浦裕|未取得|吉浦裕は名誉教授。市野研究室はE067を残す。|[1](https://researchers.uec.ac.jp/search/detail.html?lang=ja&systemId=3f491ba4846f0839520e17560c007669) [2](https://www.ichino.lab.uec.ac.jp/)|
|[E081](http://kurosawa.cis.ibaraki.ac.jp/KuroIwa.html)|茨城大学 黒澤馨研究室<br>黒澤馨|未取得|茨城大学名誉教授との記載あり。中央大学の客員等の情報だけで新規追加しない。|[1](https://saiensu.co.jp/search/?isbn=978-4-86481-901-5&y=2019) [2](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901026314971407)|
|[E092](http://www.sasase.ics.keio.ac.jp/)|慶應義塾大学 笹瀬研究室<br>笹瀬巌|取得|慶應の教員情報では笹瀬巌は名誉教授。旧サイトの同窓会記事と現役の募集を区別。|[1](https://www.k-ris.keio.ac.jp/html/100011749_ja.html)|
|[E094](https://cysec-lab.keio.ac.jp/)|慶應義塾大学 サイバーセキュリティ研究センター<br>砂原秀樹、河野健二、中村修、武田圭史、村井純、三次仁、植原啓介、岡部正勝、新保史生、手塚悟、鈴木茂哉、山内正人|未取得|慶應義塾の「終了したセンター一覧」に掲載。所属12名の一括退職とは扱わず、E091・E093・E095を維持。|[1](https://www.keio.ac.jp/ja/org/kgri/research-centers/past-centers/center-64-1/)|
|[E141](https://www.soka.ac.jp/faculty-profiles/naoya-torii/)|創価大学 鳥居直哉|未取得|創価大学が2023年3月に鳥居直哉の定年に伴う最終講義を報告。産総研の招聘先を大学研究室として追加しない。|[1](https://www.soka.ac.jp/en/science/news_science/2023/03/8134/) [2](https://www.cpsec.aist.go.jp/group/hsrg/researcher/torii/index.html)|

## 統合

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E060](http://ohta-lab.jp/)|電気通信大学 太田・岩本・渡邉研究室<br>太田和夫、岩本貢、渡邉洋平|未取得|岩本・渡邉はE061を残す。太田和夫は大学の現プロフィールで名誉教授。|[1](https://researchers.uec.ac.jp/search/detail.html?lang=ja&st=researcher&systemId=3508271be57688cd520e17560c007669) [2](https://iw-lab.jp/member/)|
|[E064](http://www.uec-li-lab.com/)|電気通信大学 李研究室<br>李陽|未取得|李陽の現行ページはE062の共同研究室。旧単独項目をまとめる。|[1](https://sakiyama-lab.jp/member/li/) [2](https://sakiyama-lab.jp/member/)|
|[E071](http://www.iec.hiroshima-u.ac.jp/)|広島大学 計算機基礎学研究室<br>中西透、北須賀輝明、今井克暢|結果混在|E020と大学名、研究室名、教員、URLが完全一致。E020に集約。|[1](https://iec.hiroshima-u.ac.jp/public/members/)|
|[E136](https://www.kogakuin.ac.jp/faculty/lab/info_lab147.html)|工学院大学 セキュリティ科学研究室<br>藤川真樹|取得|E107と同一教員・研究室。大学案内を副リンクに残す。|[1](https://www.kogakuin.ac.jp/faculty/lab/info_lab147.html)|

## 確認

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E001](http://www.cipher.risk.tsukuba.ac.jp/)|筑波大学 暗号・情報セキュリティ研究室<br>西出隆志、面和成|未取得|西出研究室と面研究室（E005）の個別ページあり。旧共同ページの後継は未確定。|[1](https://www.risk.tsukuba.ac.jp/~nishide/nindex-j.html) [2](https://www.risk.tsukuba.ac.jp/~nishide/members.html) [3](https://www.risk.tsukuba.ac.jp/omote-lab/member/)|
|[E008](https://tdu-isl.github.io/home/)|東京電機大学 情報セキュリティ研究室<br>寺田真敏、廣瀬幸|取得|寺田・廣瀬の両名を掲載。一方、九州工業大学にも廣瀬幸の教員情報があり、掲載時期と兼務を確認。|[1](https://tdu-isl.github.io/home/member.html) [2](https://www.tobata.kyutech.ac.jp/lab-info/professor/miyuki_hirose/)|
|[E009](http://www.rs.noda.sut.ac.jp/~kanekolb/hp/mysite2/index.htm)|東京理科大学 金子研究室<br>金子敏信、五十嵐保隆|未取得|五十嵐保隆の研究室紹介では金子敏信は非常勤嘱託教授。主宰者名と案内先を再確認。|[1](https://www.tus.ac.jp/ridai/doc/ji/RIJIA01Detail.php?act=nam&diu=4d2c&hp=1&kin=lab)|
|[E026](http://ipsr.ynu.ac.jp/)|横浜国立大学 情報・物理セキュリティ研究拠点<br>松本勉、四方順司、吉岡克成、田辺瑠偉、吉田直樹|未取得|拠点の現行名簿は未確定。田辺瑠偉は順天堂大学と横浜国立大学非常勤の記載あり。個別の所属と拠点参加を区別。|[1](https://www.cpsec.aist.go.jp/institute/member/matsumoto/index.html) [2](https://er-web.ynu.ac.jp/html/SHIKATA_Junji/gknai_shokm_keirk_1_ja.html) [3](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201801015044740872) [4](https://er-web.ynu.ac.jp/html/YOSHIDA_Naoki/ja.html)|
|[E027](http://www.slab.ynu.ac.jp/)|横浜国立大学 四方研究室<br>四方順司|未取得|四方順司の大学在籍を確認。E026の配下でよいか、研究室固有URLも含めて保留。|[1](https://er-web.ynu.ac.jp/html/SHIKATA_Junji/gknai_shokm_keirk_1_ja.html)|
|[E037](http://www.sec.is.kit.ac.jp/)|京都工芸繊維大学 情報セキュリティ研究室<br>稲葉宏幸、Lu Chen|取得|稲葉宏幸は大学掲載あり。Lu Chenの現在の研究室所属は未確定。|[1](https://www.liaison.kit.ac.jp/researchers_db/introduction/info_hum_sci/%E7%A8%B2%E8%91%89%E3%80%80%E5%AE%8F%E5%B9%B8) [2](https://www.is.kit.ac.jp/people/faculty/)|
|[E038](http://www.nuee.nagoya-u.ac.jp/labs/tiwata/top-j.html)|名古屋大学 情報セキュリティ研究グループ<br>岩田哲|文字化け|岩田哲の現職を確認。元ページは文字化けし、旧名簿は古いため現行の案内先は保留。|[1](https://profs.provost.nagoya-u.ac.jp/html/100000194_ja.html) [2](https://www.nuee.nagoya-u.ac.jp/labs/tiwata/former_members-j.html)|
|[E043](http://www.jaist.ac.jp/is/labs/chinen-lab/)|北陸先端科学技術大学院大学 知念研究室<br>知念賢一|取得|JAIST関連資料はあるが、E042の新名簿に知念賢一の記載なし。現職と研究室の独立性を再確認。|[1](https://www.jaist.ac.jp/hdest/member/) [2](https://shinoda-www.jaist.ac.jp/index.html.ja)|
|[E045](http://lab.iisec.ac.jp/~tanaka_lab/)|情報セキュリティ大学院大学 田中研究室<br>田中英彦、橋本正樹|取得|旧構成員欄と現行専任一覧が異なる。田中英彦の指導継続は未確認。橋本正樹はE046へ。|[1](https://www.iisec.ac.jp/education/professors/) [2](https://lab.iisec.ac.jp/~tanaka_lab/members/index.html) [3](https://www.eng.kagawa-u.ac.jp/~hashimoto_lab/member_hashimoto.html)|
|[E051](http://lab.iisec.ac.jp/~doi_lab/)|情報セキュリティ大学院大学 土井研究室<br>土井洋|案内のみ|土井洋の個別教員ページは残るが現行専任一覧と一致せず。所属の断定を保留。|[1](https://www.iisec.ac.jp/education/professors/doi.html) [2](https://www.iisec.ac.jp/education/professors/)|
|[E055](http://lab.iisec.ac.jp/~hiromatsu_lab/)|情報セキュリティ大学院大学 廣松研究室<br>廣松毅|再取得|廣松毅は過去資料に客員の記載。現行の専任・指導状況を確認できず。|[1](https://www.jsps.go.jp/file/storage/j-di/publications/1_hiromatsu_estrela.pdf#page=1) [2](https://www.iisec.ac.jp/education/professors/)|
|[E072](http://itslab.inf.kyushu-u.ac.jp/index-j.html)|九州大学 櫻井研究室<br>櫻井幸一|未取得|九州大学の櫻井幸一の紹介に研究室へのリンクあり。元URLの到達性は再確認。|[1](https://cs.kyushu-u.ac.jp/organization/atc/kouichi-sakurai/) [2](https://www.eng.kyushu-u.ac.jp/research-education/labs/lab-artificial-intelligence-information-technology-security/)|
|[E077](http://fuee.u-fukui.ac.jp/~ics/)|福井大学 情報通信システム研究室<br>廣瀬勝一、田辺英彦|未取得|廣瀬勝一・田辺英彦は大学の教員紹介に掲載。同じ研究室で指導を続けているかは保留。|[1](https://www.eng.u-fukui.ac.jp/graduate_school/safe_society/el_system/teacher/index.html)|
|[E079](http://www.ns.kogakuin.ac.jp/~wwa1056/)|工学院大学 分散アルゴリズム研究室<br>真鍋義文|未取得|工学院大学の真鍋義文の略歴と研究室への案内あり。元URLの到達性を再確認。|[1](https://www.ns.kogakuin.ac.jp/manabe/profile2.html)|
|[E093](http://lab.keioac.jp)|慶應義塾大学 武田圭史研究室<br>武田圭史|未取得|武田圭史の教員情報・研究会あり。研究室固有ページの移転先は未確定。|[1](https://www.k-ris.keio.ac.jp/html/100012607_ja.html) [2](https://gslbs.keio.jp/pub-syllabus/detail?entno=37382&lang=jp&ttblyr=2025)|
|[E101](http://tochikubo-lab.jp/index.html)|日本大学 栃窪研究室<br>栃窪孝也|未取得|日本大学の栃窪孝也の教員情報を確認。独立サイトの現行URLは未確定。|[1](https://researcher-web.nihon-u.ac.jp/search/detail?lang=ja&systemId=e0b7802e00fd38a6706ec7354f539c5b)|
|[E112](https://kanai-lab.k.hosei.ac.jp/)|法政大学 金井敦研究室<br>金井敦|未取得|法政大学の金井敦の教員情報あり。研究室の独立ページの現況は保留。|[1](https://kenkyu-web.hosei.ac.jp/hosei/detail.html?lang=ja&systemId=05a2df74bb1a47af)|
|[E117](http://www.is.kanagawa-u.ac.jp/lab/cryptography.html)|神奈川大学 暗号システム研究室<br>藤岡淳、佐々木太良|未取得|両教員の個別紹介あり。共同研究室名と最新の案内先は要確認。|[1](https://www.kanagawa-u.ac.jp/professor/details/details_101888.html) [2](https://www.kanagawa-u.ac.jp/professor/details/details_101499.html)|
|[E121](http://researchmap.jp/m.tada)|千葉大学 多田充|未取得|多田充は千葉大学の研究者情報あり。大学の募集資料と本人ページの更新状況を区別する。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201101097157958054) [2](https://www.se.chiba-u.jp/admission/latter/files/2026/info_s_2026_doctoralApplication_02.pdf#page=78)|
|[E124](http://hue2.jm.hirosaki-u.ac.jp/html/592_ja.html)|弘前大学 長瀬智行|未取得|長瀬智行の弘前大学での活動は確認できたが、現在の職位・案内先は未確定。|[1](https://www.security-camp.or.jp/minicamp/aomori2020.html) [2](https://www.hirosaki-u.ac.jp/25123/)|
|[E131](https://www.kitakyu-u.ac.jp/env/faculty/d-media/introduction/takashi-satoh.html)|北九州市立大学 佐藤敬|未取得|北九州市立大学の佐藤敬の担当記録あり。現行の教員紹介は未特定。|[1](https://www.kitakyu-u.ac.jp/campus/courses/syllabus/20092000/ecf96c245d2642afbf54bff163e3af23.pdf#page=38) [2](https://www.kitakyu-u.ac.jp/env/681dd186d2d9a321b052b18d89f5af28.pdf#page=19)|
|[E135](http://kgpublic.tsuda.ac.jp/view?l=ja&u=100000389&a2=0000001&a3=0000004&k=%E5%A4%A7%E5%A1%9A&kc=1&o=namea&pp=10&sm=affiliation&sl=ja&sp=1)|津田塾大学 大塚亜未|未取得|2024年1月更新の津田塾大学の大塚亜未の研究者情報あり。現職を確定できる大学公式の案内先が必要。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=201901001588111867)|
|[E142](https://www.kait.jp/ug_gr/undergrad/info_science/infoNW_com/academic/uehira.html)|神奈川工科大学 画像応用研究室<br>上平員丈|未取得|上平員丈に研究推進機構の所属情報あり。画像応用研究室の現行の指導体制は未確定。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901067939980844)|
|[E143](https://www.kait.jp/ug_gr/undergrad/info_science/infoNW_com/academic/okazaki.html)|神奈川工科大学 ネットワークセキュリティ研究室<br>岡崎美蘭|未取得|岡崎美蘭の大学研究紹介あり。ネットワークセキュリティ研究室の現名称は保留。|[1](https://www.kait.jp/tech_news/375.html) [2](https://www.kanagawa-it.ac.jp/~l4024/research/pdf/doc_06_01_2020.pdf#page=4)|

## 維持

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E003](http://www.osss.cs.tsukuba.ac.jp/)|筑波大学 システムソフトウェア研究室<br>加藤和彦、阿部洋丈、長谷部浩二、岡瑞起|未取得|研究室の教員欄は4名と一致。Notionの案内先を併記候補とする。|[1](https://osss-tsukuba.notion.site/OSSS-fc9900a308104b1abcd6152631742e18) [2](https://trios.tsukuba.ac.jp/researcher/0000000951)|
|[E004](http://www.softlab.cs.tsukuba.ac.jp/)|筑波大学 ソフトウェア研究室<br>新城靖、佐藤聡、中井央|取得|教員の新城・佐藤と研究室概要の中井を照合。元のページを維持。|[1](https://www.softlab.cs.tsukuba.ac.jp/index.html) [2](https://www.softlab.cs.tsukuba.ac.jp/members.html)|
|[E005](https://www.risk.tsukuba.ac.jp/omote-lab/)|筑波大学 面研究室<br>面和成|取得|面研究室のメンバー欄あり。E001との関係は別途整理。|[1](https://www.risk.tsukuba.ac.jp/omote-lab/member/)|
|[E006](https://syssec.cs.tsukuba.ac.jp/wp/)|筑波大学 システムセキュリティ研究室<br>大山恵弘|取得|大山研究室のメンバー欄あり。|[1](https://syssec.cs.tsukuba.ac.jp/wp/index.php/members/)|
|[E007](https://www.crisec.cs.tsukuba.ac.jp/)|筑波大学 暗号理論研究室<br>國廣昇|取得|筑波大学の暗号理論研究室を確認。|[1](https://www.crisec.cs.tsukuba.ac.jp/)|
|[E013](https://www.saitolab.org/)|明治大学 情報セキュリティ研究室<br>齋藤孝道|取得|齋藤孝道と研究室メンバー欄を確認。|[1](https://saitolab.org/members/) [2](https://www.meiji.ac.jp/sst/grad/teacher/05/6t5h7p000001cm3j.html)|
|[E014](https://wwp.shizuoka.ac.jp/nishigaki/)|静岡大学 西垣研究室<br>西垣正勝|取得|西垣研究室の教員紹介あり。|[1](https://wwp.shizuoka.ac.jp/nishigaki/members/)|
|[E015](https://sec.inf.shizuoka.ac.jp/)|静岡大学 大木哲史研究室<br>大木哲史|取得|研究室と学部の教員紹介あり。|[1](https://sec.inf.shizuoka.ac.jp/people/) [2](https://www.inf.shizuoka.ac.jp/teacher/oki-tetsushi/)|
|[E017](http://www.swlab.cs.okayama-u.ac.jp/lab/yamauchi/index-j.html)|岡山大学 山内研究室<br>山内利宏|取得|基盤ソフトウェア／セキュリティ学研究室（山内研究室）の略称を維持。|[1](https://www.swlab.cs.okayama-u.ac.jp/lab/yamauchi/index-j.html)|
|[E029](http://nsl.cs.waseda.ac.jp/)|早稲田大学 森達哉研究室<br>森達哉|取得|森達哉研究室の現員表を確認。|[1](https://nsl.cs.waseda.ac.jp/ja/current-people-ja/)|
|[E030](https://sako-lab.jp/)|早稲田大学 佐古研究室<br>佐古和恵|取得|佐古研究室のメンバーと教員紹介あり。|[1](https://sako-lab.jp/ja/member) [2](https://sako-lab.jp/ja/faculty)|
|[E033](https://www.sekiya-lab.info/)|東京大学 関谷研究室<br>関谷勇司|取得|関谷研究室と大学教員情報を確認。|[1](https://www.u-tokyo.ac.jp/focus/ja/people/people001738.html)|
|[E036](https://www.iplove.net/)|東京大学 宮本大輔研究室<br>宮本大輔|取得|宮本大輔の東京大学教員情報と照合。|[1](https://www.u-tokyo.ac.jp/focus/ja/people/k0001_02226.html)|
|[E040](http://www.sis.otsuma.ac.jp/i-lab/)|大妻女子大学 市村研究室<br>市村哲|取得|市村哲の専攻案内あり。|[1](https://www.sis.otsuma.ac.jp/seminar/design/satoshi-ichimura/)|
|[E044](http://www.jaist.ac.jp/is/labs/beuran-lab/)|北陸先端科学技術大学院大学 Beuran研究室<br>Razvan Beuran|取得|Cybersecurity Research Labの責任者としてRazvan Beuranを確認。|[1](https://fp.jaist.ac.jp/public/Default2.aspx?id=656)|
|[E047](http://lab.iisec.ac.jp/~goto_lab/)|情報セキュリティ大学院大学 後藤研究室<br>後藤厚宏|取得|後藤厚宏は専任教員一覧に掲載。|[1](https://www.iisec.ac.jp/education/professors/)|
|[E048](http://lab.iisec.ac.jp/~arita_lab/)|情報セキュリティ大学院大学 有田研究室<br>有田正剛|取得|有田正剛は専任教員一覧に掲載。|[1](https://www.iisec.ac.jp/education/professors/) [2](https://www.iisec.ac.jp/education/professors/arita.html)|
|[E049](http://lab.iisec.ac.jp/~okubo_lab/)|情報セキュリティ大学院大学 大久保研究室<br>大久保隆夫|取得|大久保隆夫は情報セキュリティ研究科長として掲載。|[1](https://www.iisec.ac.jp/education/professors/) [2](https://www.iisec.ac.jp/education/professors/okubo.html)|
|[E056](https://ai.iisec.ac.jp/)|情報セキュリティ大学院大学 大塚研究室<br>大塚玲|取得|大塚玲は専任教員一覧と研究室掲載あり。|[1](https://www.iisec.ac.jp/education/professors/) [2](https://ai.iisec.ac.jp/members/)|
|[E058](https://www.iisec-inaba-lab.com/)|情報セキュリティ大学院大学 稲葉研究室<br>稲葉緑|取得|稲葉緑は専任教員一覧に掲載。研究室にも2026年の更新あり。|[1](https://www.iisec.ac.jp/education/professors/) [2](https://www.iisec-inaba-lab.com/)|
|[E061](https://iw-lab.jp/)|電気通信大学 岩本・渡邉研究室<br>岩本貢、渡邉洋平|取得|岩本・渡邉研究室を独立項目にする。E060の整理後に親を外す。|[1](https://iw-lab.jp/member/)|
|[E063](https://www.sugawara-lab.jp/)|電気通信大学 菅原研究室<br>菅原健|取得|菅原健の大学教員紹介と照合。|[1](https://www.uec.ac.jp/research/information/teacher/401)|
|[E066](http://www.az.inf.uec.ac.jp/)|電気通信大学 高田研究室<br>高田哲司|取得|高田哲司の大学教員情報を確認。|[1](https://researchers.uec.ac.jp/search/detail.html?systemId=0033285ac01892b1520e17560c007669)|
|[E067](http://www.ichino.lab.uec.ac.jp/)|電気通信大学 市野研究室<br>市野将嗣|取得|市野将嗣の研究室を確認。E065とは分ける。|[1](https://www.ichino.lab.uec.ac.jp/)|
|[E073](https://imi.kyushu-u.ac.jp/~lmdac/index.html)|九州大学 先進暗号数理デザイン室<br>縫田光司、池松泰彦|取得|縫田光司・池松泰彦を所員一覧で確認。|[1](https://imi.kyushu-u.ac.jp/~lmdac/staff.html)|
|[E080](https://security-kouza.github.io/)|京都大学 阿部・ティブシ研究室<br>阿部正幸、ティブシメディ|取得|京都大学の共同研究室として掲載を維持。企業所属の兼務と客員は別に扱う。|[1](https://security-kouza.github.io/people.html)|
|[E082](http://nenya.cis.ibaraki.ac.jp/)|茨城大学 大瀧研究室<br>大瀧保広|取得|大瀧保広の大学教員情報あり。元URLのサーバー名だけでは研究室名が分かりにくい。|[1](https://researchers.ibaraki.ac.jp/search/detail.html?lang=ja&st=researcher&systemId=0dc3e7ccd52ef6b8520e17560c007669)|
|[E083](https://www.yoneyama-lab.jp/)|茨城大学 米山研究室<br>米山一樹|取得|米山研究室のメンバー欄を確認。|[1](https://www.yoneyama-lab.jp/people)|
|[E091](http://www.sslab.ics.keio.ac.jp/)|慶應義塾大学 河野研究室<br>河野健二、Pierre-Louis Aublin|取得|河野研究室の案内を確認。|[1](https://www.sslab.ics.keio.ac.jp/)|
|[E096](https://www.ssn.nitech.ac.jp/)|名古屋工業大学 齋藤・掛井研究室<br>齋藤彰一、掛井将平|取得|齋藤・掛井研究室は2026年度の構成を公開。|[1](https://www.ssn.nitech.ac.jp/)|
|[E098](http://www.ksl.ci.kyutech.ac.jp/index-j.html)|九州工業大学 光来研究室<br>光来健一|取得|光来研究室の2026年12月の活動を確認。|[1](https://www.ksl.ci.kyutech.ac.jp/~kourai/index-j.html)|
|[E105](http://www.suzuki.sist.chukyo-u.ac.jp/)|中京大学 インターネット崩壊研究室<br>鈴木常彦|取得|中京大学の鈴木常彦のゼミ案内あり。|[1](https://nc.chukyo-u.ac.jp/gakubu/kou/jouhou/)|
|[E107](http://www.ns.kogakuin.ac.jp/~jt13557/index.html)|工学院大学 セキュリティ科学研究室<br>藤川真樹|取得|藤川真樹研究室。E136は同じ研究室の大学案内なので、両URLを保持する。|[1](https://www.kogakuin.ac.jp/faculty/lab/info_lab147.html)|
|[E108](http://www.cs.info.mie-u.ac.jp/)|三重大学 コンピュータソフトウェア研究室<br>河内亮周、山田俊行|取得|河内亮周と山田俊行の両名を確認。|[1](https://www.cs.info.mie-u.ac.jp/members.html)|
|[E113](https://sites.google.com/site/imaizumilab/)|千葉大学 今泉研究室<br>今泉貴史|未取得|千葉大学の今泉貴史の欄に元URLを確認。今泉祥子の同名研究室には変更しない。|[1](https://www.tj.chiba-u.jp/ie/teacher.html)|
|[E115](https://cis.k.hosei.ac.jp/info/faculty/computer/obana.html)|法政大学 尾花賢|取得|大学の尾花賢の教員紹介へ到達。正規URLの候補あり。|[1](https://cis.hosei.ac.jp/depts/cs/obana/)|
|[E122](http://www.tsukuba-tech.ac.jp/department/hs/hs_staffs.html#OKAMOTO_TAKESHI)|筑波技術大学 岡本健|取得|大学教員一覧の岡本健を確認。同姓同名の他大学教員に置換しない。|[1](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200901093253614613)|
|[E125](https://srhumdb.miyazaki-u.ac.jp/html/61_ja.html)|宮崎大学 岡崎直宣|取得|宮崎大学の岡崎直宣の研究者情報を確認。|[1](https://srhumdb.miyazaki-u.ac.jp/html/61_ja.html)|
|[E126](http://www.kansai-u.ac.jp/Fc_inf/fm/staff/kuwakado.html)|関西大学 桑門秀典|取得|関西大学の桑門秀典の教員紹介あり。|[1](https://www.kansai-u.ac.jp/ordist/staff/data/id016594.html)|
|[E127](http://www.is.kyusan-u.ac.jp/~toshi/)|九州産業大学 下川俊彦|取得|下川俊彦のページを確認。|[1](https://www.is.kyusan-u.ac.jp/~toshi/)|
|[E132](http://www.naruto-u.ac.jp/edb/researcher/2010121603552/)|鳴門教育大学 曽根直人|取得|鳴門教育大学の研究者情報で曽根直人を確認。|[1](https://www.naruto-u.ac.jp/edb/researcher/2010121603552/)|
|[E133](http://www.takakura.com/hiroki/)|国立情報学研究所 高倉弘喜|取得|高倉弘喜のページに国立情報学研究所と研究室への導線あり。|[1](https://www.nii.ac.jp/faculty/architecture/takakura_hiroki/)|
|[E137](https://www.kogakuin.ac.jp/faculty/lab/info_lab148.html)|工学院大学 サイバーセキュリティ研究室<br>小林良太郎|取得|工学院大学の小林良太郎の研究室紹介あり。|[1](https://www.kogakuin.ac.jp/faculty/lab/info_lab148.html)|
|[E139](https://www.tut.ac.jp/university/faculty/cs/post_52.html)|豊橋技術科学大学 鈴木幸太郎|取得|豊橋技術科学大学の鈴木幸太郎の教員紹介あり。|[1](https://www.tut.ac.jp/university/faculty/cs/post_52.html)|
|[E140](https://campus.internet.ac.jp/faculty/teacher/tsunoo_yukiyasu?utm_campaign=DA)|東京通信大学 角尾幸保|取得|東京通信大学の角尾幸保の教員紹介あり。|[1](https://campus.internet.ac.jp/faculty/teacher/tsunoo_yukiyasu)|
|[E148](http://profs.provost.nagoya-u.ac.jp/view/html/100009250_ja.html)|名古屋大学 楫勇一|取得|名古屋大学の楫勇一の研究者情報あり。|[1](https://profs.provost.nagoya-u.ac.jp/html/100009250_ja.html)|
|[E149](https://w-rdb.waseda.jp/html/100002901_ja.html)|早稲田大学 高島克幸|未取得|2026年4月の早稲田大学の専任一覧と同じ研究者URLを検索で確認。|[1](https://prj-edu-math.w.waseda.jp/professors.html) [2](https://w-rdb.waseda.jp/html/100002901_ja.html)|
|[E150](https://www.iag.meisei-u.ac.jp/meuhp/KgApp?resId=S001191)|明星大学 小暮淳|取得|明星大学の小暮淳の教員情報あり。|[1](https://www.iag.meisei-u.ac.jp/meuhp/KgApp?keyword=%E9%80%9A%E4%BF%A1+&resId=S001191)|
|[E151](https://www.tmu.ac.jp/stafflist/data/a/316.html)|東京都立大学 内山成憲|取得|東京都立大学の内山成憲の教員紹介あり。|[1](https://www.tmu.ac.jp/stafflist/data/a/316.html)|

## 非表示

|元のID|元の掲載内容|URL|調査結果と対応案|資料|
|---|---|---|---|---|
|[E086](http://www.nda.ac.jp/~kqcsec/)|防衛大学校 コンピュータ工学研究室<br>黒川恭一、松原隆、岩井啓輔|再取得|防衛大学校の岩井啓輔に関連する情報あり。旧ページも取得できたが、当時の非表示理由は不明。|[1](https://www.nda.ac.jp/~iwai/)|
|[E087](http://crypto.ie.akita-u.ac.jp/)|秋田大学 山村研究室<br>山村明弘、Szilard Zsolt Fazekas、高谷眞弓|未取得|秋田大学でFazekasの情報あり。旧3名の体制は未確認。|[1](https://emme.riko.akita-u.ac.jp/staffs/)|
|[E104](http://www.ise.chuo-u.ac.jp/ise-labs/jchao-lab/)|中央大学 趙研究室<br>趙晋輝|未取得|中央大学での過去の活動情報はあるが、現行の指導先は未確認。|[1](https://www.chuo-u.ac.jp/academics/faculties/advanced/departments/infotech/news/2023/10/68142/)|
