# 性能評価と検証

モデルの性能を正しく測る仕組み（バリデーション設計、リーク防止、データセット品質）は、あらゆるコンペの土台です。
「CV と LB の乖離」への向き合い方は、コンペ経験から実務に持ち帰れる代表的な知見でもあります。

## 押さえどころ

- リークとは「本来使えない情報を学習に使ってしまうこと」で、運用時に入手できない情報の混入やデータ定義の誤解が典型例である（[リーク問題について](https://tech-blog.abeja.asia/entry/advent-2023-day15)）。
- 過去コンペで実際に起きたライセンスやデータ漏洩などのトラブル事例を知っておくと、同じ落とし穴を避けやすい（[トラブルがあったコンペに学ぶ](https://speakerdeck.com/tereka114/toraburugaatutakonpenixue-budetafen-xi)）。
- データセット品質はモデリング以前の前提条件。ラベル誤りを体系的に見つける Confident Learning や、モデルではなくデータを改善する Data-Centric AI の視点がコンペと実務の双方で参照される。
- バリデーション設計では「CV（手元の交差検証）と LB（順位表）の乖離」への対処が中心となる。train/test の分布差を調べる adversarial validation や shake-up（最終順位の変動）の要因分析が定跡として蓄積されている。
- K-fold の分割数も慣習ではなく効用最大化を基準に決定する議論が出ている（[Determining the K in K-fold cross-validation](https://arxiv.org/abs/2511.12698)）。
- 時系列データでは時間分割のバリデーションが必須（[時系列予測コンペ](./time-series.md)）。
- 評価の対象はコンペ参加だけでなくベンチマーク構築にも広がっている。Kaggle 自体も「Kaggle Benchmarks」（文書抽出の [ExtractBench](https://www.kaggle.com/benchmarks/llamaindex-org/extractbench-leaderboard) など）やモデル対戦の「Game Arena」を展開し、フロンティアモデルの評価基盤へと機能を広げている（[エージェント対戦コンペ](./agent-competition.md)）。
- AI ベンチマーク評価の信頼性と標準化を議論するサミット（[Bench Summit](https://rsvp.withgoogle.com/events/bench-summit-by-kaggle?pli=1)）や AI 評価のオンライン集中講座（[5-Day AI Evaluation Intensive Course with Google](https://www.kaggle.com/competitions/5-day-ai-evaluation-intensive-course-with-google)）の開講など、評価規範の形成と手法の普及にも関与している。
- 信頼できる CV が作れたら、あとは CV を信じて[実験を回す](./experiment-management.md)のが定跡。

## 資料

### リーク対策

- [機械学習の落とし穴 リーク問題について](https://tech-blog.abeja.asia/entry/advent-2023-day15): リークの定義と実例、混入を防ぐための実践的な確認手順を整理した記事。
- [トラブルがあったコンペに学ぶデータ分析](https://speakerdeck.com/tereka114/toraburugaatutakonpenixue-budetafen-xi): ライセンスやデータ漏洩など、過去コンペで発生したトラブルの実例と教訓を参加者目線でまとめたスライド。
- [Feature Importanceによる特徴量選択とリーク](https://speakerdeck.com/rsakata/feature-importanceniyorute-zheng-liang-xuan-ze-toriku): 変数重要度による特徴量選択でのデータ分割の注意点を人工データで検証した資料。
- [金融業界での機械学習活用アンチパターン論文の要点まとめ記事](https://zenn.dev/atfujita/articles/35a546f083b69a): データ漏洩やサンプリングなどの問題を扱う論文の解説。
- [金融持株会社を題材にした機械学習アンチパターン論文](https://arxiv.org/abs/2107.00079): コロナ禍での性能悪化やデータ漏洩の問題を扱う原論文。
- [「M4」コンペ参加者による論文（データリーク議論）](https://arxiv.org/abs/2003.12796): コンペ成功要因の一つとしてデータリークを指摘し、コンペ設計への提言も含む。

### データセット品質・ラベル誤り

- ["良い"データセット構築を考える](https://speakerdeck.com/kentaroy47/detasetutogou-zhu-nituite)
- [学習データって増やせばいいんですか？](https://speakerdeck.com/ftakahashi/xue-xi-detatutezeng-yasebaiindesuka): データを増やすべきか絞るべきかを、絞り込みが有効な条件とともに論じる発表資料。
- [第3回関東kaggler会 🤔 妙だな... (Jun Koda)](https://speakerdeck.com/junkoda/di-3hui-guan-dong-kagglerhui-miao-dana-dot-dot-dot-jun-koda): データへの違和感をきっかけに潜んだ特徴を発見した経験を紹介する発表資料。
- [機械学習におけるEDAって結局何するの？](https://tech-blog.abeja.asia/entry/advent-2023-day25): 探索的データ分析の目的と心構えを整理した記事。
- [Data-centric視点で過去コンペを振り返る](https://speakerdeck.com/inoichan/data-centricshi-dian-deguo-qu-konpewozhen-rifan-ru): モデルのチューニングではなくデータの質やラベル修正に着目し、過去コンペの取り組みを振り返る発表資料。
- [Confident Learning](https://speakerdeck.com/asei/confident-learning): 多クラス分類でラベル誤りを効率的に発見する手法の解説資料。
- [Data-Centric AI（Andrew Ng提唱）をまとめた資料](https://www.slideshare.net/KazuyukiMiyazawa/datacentric-ai): 「Data-Centric AI Competition」の解法も紹介する資料。
- [Confident Learningを実践する記事（Reutersデータセット）](https://aotamasaki.hatenablog.com/entry/reuter_with_confident_learning): 誤ラベル検知後に擬似ラベルを付与するアプローチを試行。
- [Confident Learningの解説記事（ICML2020）](https://aotamasaki.hatenablog.com/entry/confident_learning): データセット内の誤ラベルを検知する汎用的な枠組みの提案。pip install 対応。

### バリデーション設計・CV

- [金圏フィニッシュからの転落（Kaggle Advent Calendar 2026）](https://zenn.dev/yyama0/articles/50567d1bfc519d): RSNA コンペなどこれまで取り組んだ 3 つのコンペを題材に、Public で金メダル圏内にいながら最終順位が大きく悪化した事例と背景を振り返る体験記。
- [Determining the K in K-fold cross-validation](https://arxiv.org/abs/2511.12698): 交差検証の分割数 K を慣習ではなく効用最大化を基準に決定する枠組みを提案した論文。
- [shake-upを科学する](https://speakerdeck.com/rsakata/shake-upwoke-xue-suru): コンペ終了時の大きな順位変動の要因を、実体験とシミュレーションから考察する資料。
- [今までにKaggleコンペで使ったLB Probing手法について](https://zenn.dev/bilzard/articles/lb-probing-technique): 提出スコアから評価データの情報を引き出す LB Probing の紹介。
- [ホールドアウト検証に対する交差検証の理論的優位性を報告する論文の解説記事](https://iblog.ridge-i.com/entry/2021/05/26/110000): 見積もられる誤差の違いを議論する記事。
- [NeurIPS2020「Dataset Shift」論文まとめ資料](https://speakerdeck.com/mkimura/neurips2020-papers-on-dataset-shift-and-machine-learning): 学習・評価データセットの条件が異なる問題設計を扱う論文のまとめ。
- ["adversarial validation"に関する2016年の記事](https://www.kdnuggets.com/2016/10/adversarial-validation-explained.html): Kaggler の間で言葉の定義や使い方が議論された記事。
- [Kaggle「COVID19 Global Forecasting」から派生した検証研究](https://github.com/h2oai/covid19-backtesting-publication): 時系列モデルの予測誤差が感染拡大の段階に応じて異なる点を確認し、段階を問わない検証の重要性を強調。

### 評価指標・ベンチマーク

- [ExtractBench](https://www.kaggle.com/benchmarks/llamaindex-org/extractbench-leaderboard): Kaggle Benchmarks 上に公開されたスキーマ指定の文書抽出ベンチマーク。370 文書、4,869 ページを対象に、長い表での抜け漏れ、該当なし項目での値のでっち上げ、根拠箇所の特定、抽出コストを評価する。
- [リーダーボードという名の幻影：LMArenaは信じられるのか？](https://jiwasawa.github.io/blog_jp/posts/lmarena/): LLM 対戦評価「Chatbot Arena」の信頼性を指摘した論文の紹介記事。
- [Position: AI Competitions Provide the Gold Standard for Empirical Rigor in GenAI Evaluation](https://arxiv.org/abs/2505.00612): データの事前学習混入（データ汚染）が避けにくい生成 AI 評価で、コンペ形式の厳密さを gold standard と位置づける position paper。
- [AIモデルのベンチマークや評価の環境としてKaggleがひっそりと進化している話](https://ho.lc/blog/kaggle-benchmark): コンペ運営で培った対不正技術を活かした「Kaggle Benchmark」による独立したモデル評価環境の紹介。
- [深層学習の予測不確実性をまとめた調査論文の紹介資料](https://www.slideshare.net/ssuser8672d7/uncertainty-in-deep-neural-networks-250505655): 学習・評価データセットの特性差やアンサンブル手法などを取り上げる資料。
- [Uncertainty Baselines: Benchmarks for Uncertainty & Robustness in Deep Learning 解説記事](https://research.google/blog/baselines-for-uncertainty-and-robustness-in-deep-learning/): 標準的な深層学習手法の実装集を公開する取り組みの紹介。
- [ニューラルネットや決定木を簡単なモデルで近似して説明する手法の解説記事](https://qiita.com/tmaehara/items/300e61e4a7a0907e441b): LIME などの専用ライブラリを使わずに説明する手続きを紹介。
- [混同行列ライブラリ「PyCM」の紹介記事](https://tech-blog.optim.co.jp/entry/2020/12/08/100000): 画像分類やセグメンテーションを例に具体的な使い方を解説。
- [ROC曲線の解説記事](https://zenn.dev/jackthekaggler/articles/64b4e32cce7d34022ae3): 図を用いて丁寧に説明する入門記事。
- [順序分類タスクの評価指標を提案する論文の解説（ACL2020読み会）](https://speakerdeck.com/diracdiego/20200906-acl2020-metric-for-ordinal-classification-yoheikikuta): 評価指標が満たすべき性質の定義と実験的検証を紹介。
- [Calibration勉強会のまとめ記事](https://yukoishizaki.hatenablog.com/entry/2020/05/24/145155): 分類モデルの出力値を補正する「Calibration」を扱う勉強会のまとめ。
- [評価指標「MCC」の解説記事](https://guchio3.hatenablog.com/entry/2020/03/13/222815): 他の指標との違いや導出を丁寧にまとめた記事。
- [機械学習モデルの説明性・公平性に関するまとめスライド](https://www.slideshare.net/SatoshiHara3/ver2-225753735): 大阪大学と産業技術総合研究所の研究者による発表資料。

## 関連概念

- [時系列予測コンペ](./time-series.md) / [表データコンペ](./tabular.md) / [実験管理](./experiment-management.md) / [エージェント対戦コンペ](./agent-competition.md) / [コンペ形式・技術動向の変遷](./competition-evolution.md)
