# コンペ開催

コンペへの参加ではなく、開催側の知見を集めたページです。
コミュニティコンペの運営ノウハウから、企業や研究のデータを用いた開催事例までを扱います。

## 押さえどころ

- 企業主催コンペでは問題設計の工夫に関する報告が多い。金融時系列（三井物産コモディティ予測や JPX 株価予測）を手がけた開催者による一連の解説は、データリークが生じやすい領域における設計上の勘所を具体的に示している。
- 金融時系列のように成績が相場環境に左右される領域では、順位の不安定さ自体が設計課題になる。同じ開催者が 2011 年以降のコンペをたどった[設計史](https://zenn.dev/gamella/articles/f5e6bddab37c8d)は、評価プロトコル、予測対象、相対値の算出方法、評価指標という複数の軸を並行して改良してきた蓄積として、この分野の設計を読み解いている。
- 社内コンペは人材育成や組織文化の醸成を目的に据える例が目立つ（NTT グループ横断 100 人規模、パナソニック、リクルート、DeNA など）。難易度調整や役割設計など、外部公開のコミュニティコンペとは異なる運営上の配慮が語られる。
- コミュニティコンペ（atmaCup、関西 Kaggler 会、大学サークルなど）は、個人や小規模チームでも開催できることを示す実践記が多い。Kaggle でも賞金対応、コンペのクローン、提出の再採点、カスタム評価関数など機能が拡充されており（[続・コミュニティコンペのススメ](https://speakerdeck.com/nejumi/kansai-kaggler-kai-20261113-zoku-komyuniti-konpe-no)）、Hugging Face Competitions を使う軽量な開催方法とあわせて、継続開催や評価設計のノウハウが共有されている。
- コーディングエージェントが普及した直近では、初学者向けハッカソンでもエージェントを禁止せず、データ観察と仮説検証に時間を使わせる問題設計の工夫が語られている（[YANS2026 ハッカソン設計](https://s-kat0.hatenablog.com/entry/2026/09/08/171026)）。
- 研究データを使った学会併設コンペは、開催後に成果を論文化する流れが定着している（重力波、IceCube、PANDA、OpenVaccine など Nature 系ジャーナルや arXiv への掲載例が複数）。上位解法の紹介だけでなく、コンペという形式自体の有効性を検証する内容も含む。
- 開催後に続編を検討する段階では、分野の実務家と Kaggler で望ましい設計が食い違うことがある。[CZII の開催報告論文](https://www.nature.com/articles/s41592-026-03198-4)は、分野側が汎化を測る難しい設定（教師なし学習や分布外データでの評価）を求めたのに対し、参加者側は課題が明確で評価指標が単純なコンペを好み、合意に至らなかった経緯を記録している。
- 学会の開催支援制度のような外部の後ろ盾は、賞金や評価環境の費用だけでなく広報面でも効く。[LA-Bench 2025 の主催者インタビュー](https://kikaku.ai-gakkai.or.jp/article/interview-labench2025)は、学会経由の告知でドメイン外（AI 側）の参加者が増え、受賞者の顔ぶれも多様になったと述べている。
- 論文化の流れは学会併設コンペに限らない。参加者どうしが対戦する形式のコミュニティコンペでは、試行錯誤の過程自体が対戦ログとして残るため、開催そのものが研究用データを生む副産物を持つ（[atmaCup #21 のプロンプト対戦ログを分析した ICLR 2026 ワークショップ論文](https://www.atma.co.jp/news/4d27cbb5-13a1-46d2-84cf-0d3544a3d99e)）。
- プラットフォーム運営者側の視点（Solafune、Nishika、RecSys Challenge など）からは、個人情報や機密データの取り扱いへの懸念（Nishika）、有効だった審査や運営の手法の総括（RecSys Challenge）など、参加者目線では見えにくい運営特有の論点が語られる。
- 評価の公平性を保つ運営側の対処も重要になっており、ハッカソンの採点基準や公開ノートブックの共有期限に加え、エージェントコンペで評価方法そのものを操作する提出を失格とする判断事例も報告されている（[Gemma 4 Developer Agent 失格報告](https://www.kaggle.com/competitions/gemma-4-developer-agent/discussion/769860)）。
- 評価設計やリーク対策は[性能評価と検証](./evaluation-validation.md)と表裏の関係にある。

## 資料

### 企業主催コンペの開催報告

- [LINEヤフー データサイエンス Meetup「三井物産コモディティ予測チャレンジ」の舞台裏-AlpacaTechパート](https://speakerdeck.com/gamella/lineyahu-detasaiensu-meetup-san-jing-wu-chan-komodeiteiyu-ce-tiyarenzi-nowu-tai-li-alpacatechpato): 企業主催 Kaggle コンペの設計担当者による発表資料。金融タスク特有の問題設計の工夫を解説。
- [Kaggleコンペ開催に実際にかかる費用と、今後生成AIに関わる企業が改めてKaggleコンペ開催に挑戦するべき理由](https://note.com/tomoya_kitayama/n/nfe267fb95bab): 開催支援の実績をもとに費用構造を算定した記事。ホスティング費や賞金のほか、再配布ライセンスの交渉や運要素を抑える事前検証など、見落としやすい実務負担を解説している。
- [Kaggleコンペ「MITSUI & CO. Commodity Prediction Challenge」問題設計 詳細解説](https://zenn.dev/gamella/articles/7e944bd18cdbe6): 同コンペの設計担当者による解説記事。金融時系列コンペ特有の課題と設計意図を詳述。
- [【Kaggle×人材育成】NTTグループ横断で100人が参加！Python初心者も2時間で楽しめるKaggleオンサイトコンペをやった話](https://qiita.com/daikon_desu/items/e6f672324d5d9c2ab1f3): 企業内の初心者向けオンサイトコンペの開催報告。修正箇所をプロンプトに限定する難易度調整など運営の工夫を紹介。
- [JPX Tokyo Stock Exchange Prediction 開催知見](https://zenn.dev/gamella/articles/eaf7fe5a96bdf0): 株価予測コンペにおける問題設計の工夫と知見をまとめた主催者記事。
- [botterのためのKaggle金融予測コンペの設計史](https://zenn.dev/gamella/articles/f5e6bddab37c8d): 2011 年から 2026 年までの金融予測コンペを、設計者の視点で通観した記事。評価プロトコル、予測対象の選定、相対値の設計、評価指標という 4 つの軸で、順位の不安定さへの対処がどう積み重なってきたかを整理している。
- [日経電子版のデータを用いた機械学習コンペティションをKaggle Days Tokyoで開催しました](https://hack.nikkei.com/blog/report_kaggle_days_tokyo)
- [パナソニックグループ社内コンペの開催報告](https://tech-ai.panasonic.com/jp/blog_page.html?id=20220805): Kaggle Grandmaster の社員が監修し、データも公開された社内コンペの報告記事。
- [社内コンペ開催に向けたサンプルノートブックの紹介記事](https://blog.recruit.co.jp/data/articles/mlcomp2021_sample_notebooks/): 社内コンペの参加者向けに提供したベースラインノートブックの設計意図を解説した記事。
- [リクルート社内機械学習コンテストの開催報告連載記事](https://blog.recruit.co.jp/data/articles/ml_compe2021_vol1/): 社内コンペ開催の背景や人材育成の狙いを紹介した連載記事。
- [社内データ分析コンペを独自サイトで開催した事例記事](https://engineers.ntt.com/entry/2021/08/30/130431): 順位表に加えコード共有や議論機能も備えた独自コンペサイトの構築事例。
- [DeNAの機械学習基盤に関する発表動画](https://techcon.dena.com/2021/session/12/): 事業課題の解決にコンペ形式を取り入れた仕組みと基盤の紹介動画。
- [プッシュ通知開封率予測を題材にした社内コンペの紹介記事](https://tech.connehito.com/entry/2020/08/27/165753): 自社データを題材にした社内コンペの設計と運用事例を紹介した記事。

### コミュニティコンペの開催Tips・実践記

- [[関西Kaggler会 20261113] 続・コミュニティコンペのススメ](https://speakerdeck.com/nejumi/kansai-kaggler-kai-20261113-zoku-komyuniti-konpe-no): 50 件以上の開催経験をもとに、賞金対応、コンペのクローン、提出の再採点、カスタム評価関数といった Kaggle の機能と活用法を紹介した資料。漫画のセリフ生成や VLA によるクレーンゲームなどの開催事例を通じ、評価設計の工夫と難しさも振り返っている。
- [LLMがコードを書く時代の初学者向けハッカソン設計 in YANS2026](https://s-kat0.hatenablog.com/entry/2026/09/08/171026): 若手シンポジウム YANS2026 のハッカソン運営記。コーディングエージェントの使用を禁じるのではなく、論文の引用ハルシネーション検出を題材にデータ観察と仮説検証に時間を使わせる問題設計を解説している。
- [コミュニティコンペティションを開催するときの Tips 集](https://www.abap34.com/posts/community_competetion_tips.html)
- [コンペを気楽に開催しよーぜ!@関西Kaggler会](https://speakerdeck.com/nyk510/konpewoqi-le-nikai-cui-siyoze-at-guan-xi-kagglerhui): atmaCup 主催者によるコンペ開催のすすめの発表資料。
- [Kaggleコミュニティコンペの開き方と振り返り](https://qiita.com/Ryushi496/items/dfc5dea38ac03e33acc8)
- [Kaggle days Championshipのようなコンペを開催した話](https://zenn.dev/ryushi496/articles/4df4f2412cfdd9): 6 時間で 2 コンペを解く形式のコミュニティコンペの開催報告。
- [kaggleコミュニティコンペ開催報告と上位解法](https://zenn.dev/ryushi496/articles/6213f94a4c7f29): 写真の撮影国を当てるコミュニティコンペの開催報告と上位解法。
- [traP コンペ 2023 夏 sponsored by ピクシブ株式会社 運営後記](https://trap.jp/post/1975/): 大学サークルによるコミュニティコンペ運営の記録。
- [東工大サークルでの Kaggle 部設立記](https://trap.jp/post/1697/): 初心者向けコンペの開催記録を含む Kaggle 部設立の記事。
- [Hugging FaceのCompetitionsでscriptコンペをホストしてみた](https://www.ai-shift.co.jp/techblog/4271): Hugging Face の Competitions 機能による社内コンペ開催の報告。
- [[関西Kaggler会 配布版] コミュニティコンペの継続的な開催について](https://speakerdeck.com/nejumi/guan-xi-kagglerhui-pei-bu-ban-komiyuniteikonpenoji-sok-de-nakai-cui-nituite): Kaggle の機能を用いた独自コンペの継続開催の知見をまとめた資料。
- [Kaggle Conversations（Adaption Labs）](https://www.youtube.com/watch?v=lnKnLZd66Ng): Adaption Labs の CEO が、同社が開催した Kaggle コンペの狙いと AI 研究の展望を語る動画シリーズ。
- [Kaggleでコンペを開催する場合の検討事項をまとめた記事](https://note.com/m3dag/n/na1f1667a0ccb): 必要な情報や開催の利点を紹介する記事。
- [「CA × atmaCup 2nd」開催側視点の振り返り記事](https://developers.cyberagent.co.jp/blog/archives/28220/): サイバーエージェントによるコンペ開催の意義を語る記事。
- [サイバーエージェントのデータ分析コンペ開催知見の発表資料](https://speakerdeck.com/ykaneko1992/bizinesu-falseren-de-nixi-siikonpekai-cui-falseyarifang): 開催で得られた知見とビジネス価値を紹介。Mobility Technologies やヤフーの Master も登壇。
- [atmaCup主催者nyk510さんによるコンペ設計の取り組み紹介](https://speakerdeck.com/nyk510/onsaitodetakonpefalsemei-li-guan-waruquan-yuan-gale-siikonpeshe-ji-falsetamefalsequ-rizu-mi): コンペの課題設計や初心者向けサポートの取り組みを解説した資料。
- [atmaCup主催者nyk510さんのPodcast出演](https://shirokane-kougyou.github.io/episode/27): atmaCup 開催の経緯や主催者としての狙いを語ったポッドキャスト。
- [アイリス株式会社が機械学習コンペ環境構築コードをOSS公開](https://github.com/AillisInc/ml_competition_platform): 評価指標の定義や予測ファイルの投稿機能を備えたコンペ基盤のオープンソース実装。

### 研究データ・学会併設コンペの開催論文

- [Learning to detect continuous gravitational waves: an open data-analysis competition](https://arxiv.org/abs/2509.06445)
- [Public Kaggle Competition IceCube Analysis](https://arxiv.org/abs/2307.15289)
- [PLAsTiCC Astronomical Classification Results](https://arxiv.org/abs/2012.12392)
- [Ribonanza: deep learning of RNA structure through dual crowdsourcing](https://www.biorxiv.org/content/10.1101/2024.02.24.581671v1): Kaggle「Stanford Ribonanza RNA Folding」の成果と知見をまとめた論文。
- [IceCube -- Neutrinos in Deep Ice The Top 3 Solutions from the Public Kaggle Competition](https://arxiv.org/abs/2310.15674): IceCube コンペ上位 3 チームの取り組みを紹介する論文。
- [大規模な船舶の検出・特性評価コンペの結果報告論文](https://arxiv.org/abs/2206.00897): データセットやコードも公開したコンペ結果の報告論文。
- [SIGNATE「SUBARU 画像認識チャレンジ」データセット・結果報告論文](https://arxiv.org/abs/2204.12717): 運転支援システム「アイサイト」の走行中画像から先行車速度を推論するコンペの報告書。
- [Kaggle「LANL Earthquake Prediction」開催に関する論文](https://www.pnas.org/content/118/5/e2011362118): 優勝チームの解法アプローチやコンペ開催の意義を分析した論文。
- [Kaggle「PANDA Challenge」の成果を報告するNature Medicine掲載論文](https://www.wouterbulten.nl/blog/tech/panda-challenge/): 課題の背景やコンペ上位解法を紹介する論文。
- [SIGNATE「熱帯低気圧（台風等）検出アルゴリズム作成」コンペのまとめ論文](https://progearthplanetsci.springeropen.com/articles/10.1186/s40645-021-00459-y): 海洋研究開発機構主催コンペを通じた性能向上を報告する論文。
- [Deep learning models for predicting RNA degradation via dual crowdsourcing](https://www.nature.com/articles/s42256-022-00571-8): Kaggle「OpenVaccine」の成果と得られた知見をまとめた Nature Machine Intelligence 掲載論文。
- [Analysis of the Human Protein Atlas Weakly Supervised Single-Cell Classification competition](https://www.nature.com/articles/s41592-022-01606-z): コンペの設計と結果を報告する論文。
- [Lessons learned from a Kaggle challenge for particle picking in cryo-electron tomography](https://www.nature.com/articles/s41592-026-03198-4): クライオ電子線トモグラフィ画像からタンパク質複合体を検出する Kaggle「CZII - CryoET Object Identification」の開催報告論文。上位 10 チームがいずれも 3D U-Net を基盤としていたことや、主催者のベースラインにデータ拡張を足すだけでスコアが大きく伸びたことを、主催者側で再現および検証している。
- [チューニングコンペティション（LLM-jp）開催報告](https://drive.google.com/file/d/1M1bpEDvARxSq-KNbudf1B8V4kbpYxO5u/view): 言語処理学会第 31 回年次大会のワークショップ内で開催された LLM チューニングコンペの開催報告。
- [atmaCup #21の競技データを活用した論文が、ICLR 2026 Workshopに採択されました](https://www.atma.co.jp/news/4d27cbb5-13a1-46d2-84cf-0d3544a3d99e): LLM の攻撃プロンプトと防御プロンプトを対戦形式で競ったコンペの対戦ログ（247 名、29,084 試合）が、国際会議のワークショップ論文の分析対象になったという開催者側の告知。
- [Non-Monotonicity and Catastrophic Risk of Prompt Interventions in Adversarial LLM Control](https://openreview.net/forum?id=HPw77rwbrb): 上記の論文。プロンプトに指示や制約を足すことが必ずしも性能向上につながらない点を、コンペで蓄積されたプロンプト拡張の前後スコアから分析している。

### 審査・運営ルールの設計

- [Google - The Gemma 4 Developer Agent Competition：暫定 1 位チームを含む複数チームの失格報告](https://www.kaggle.com/competitions/gemma-4-developer-agent/discussion/769860): コーディング能力を競う同コンペで、主催者レビューの結果、評価指標の最適化ではなく評価方法そのものを操作する挙動を含んでいたとして暫定 1 位チームを含む複数チームを失格とした公式報告。
- [Announcing the Measuring Progress Toward AGI: Cognitive Abilities Hackathon Winners](https://www.kaggle.com/competitions/kaggle-measuring-agi/discussion/724918): ハッカソン形式コンペの受賞発表スレッド。審査基準に照らして受賞作の評価過程に一貫性がないとする問題提起があり、採点の配点が公開されないことや、生成 AI で量産された提出物を人手で審査しきれるのかという論点が議論された。
- [Public Notebook Sharing Deadline: August 2](https://www.kaggle.com/competitions/pokemon-tcg-ai-battle/discussion/728935): 開催中のコンペで公開ノートブックの共有を締め切ると告知したスレッド。テストセットが全公開の最適化や対戦形式のコンペで、終盤の公開が順位を左右する問題への運営側の対処例。

### プラットフォーム運営者の視点

- [【募集案内】人工知能学会コンペティション開催支援制度募集要領](https://www.ai-gakkai.or.jp/event/ai-seminar/competition_convening_support/): 最大 100 万円の助成でコンペ開催を支援する学会制度。
- [2026年度人工知能学会コンペティション開催支援制度募集要領](https://kikaku.ai-gakkai.or.jp/article/about_competitionsupport): 2026 年度の募集要領。1 件あたり上限 50 万円で 3 件程度を採択する条件のほか、応募資格、選考基準、2023 年度以降に採択されたコンペの一覧を掲載している。
- [参加者を呼び込み、挑戦を後押し 「実験手順生成AIコンペ」主催者に聞く、コンペ開催の狙いと今後](https://kikaku.ai-gakkai.or.jp/article/interview-labench2025): 上記の制度に 2025 年度に採択された「LA-Bench 2025」主催者へのインタビュー。個別の成功事例が比較できない分野に共通の土俵を作るという開催の狙いや、助成金を賞金、評価環境、旅費に配分した内訳を語っている。
- [データサイエンスコンテストを開催するときに考えること](https://qiita.com/torumitsutake/items/c4998e455f76808a63a7): Solafune 運営者による開催側視点の検討事項まとめ。
- [Nishika「判例の個人情報の自動マスキング」コンペ運営振り返り記事](https://note.com/nishika_inc/n/n78447a423abe): 開催背景、上位解法、固有表現抽出データセットの作成手順を紹介。
- [Nishikaによる「データサイエンスコンペ」紹介記事（運営視点）](https://note.com/nishika_inc/n/n473a6c4a6a07): コンペのメリットと情報保護上の懸念を運営目線で解説。

## 関連概念

- [コンペプラットフォーム](../../platform.md) / [性能評価と検証](./evaluation-validation.md)
