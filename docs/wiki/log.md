# 操作ログ

LLM Wiki としての操作履歴です（新しいものが上）。

- 2026-12-26 ingest: WKN #367 → 新規 8 件（concepts/competition-hosting に「Google - The Gemma 4 Developer Agent Competition」の失格報告スレッド / concepts/nlp-llm-trends に Anthropic の AI 研究開発セーフガード発表 / concepts/evaluation-validation に「金圏フィニッシュからの転落」 / solutions.md に Enveda CASMI 2026 - Molecule ID From Mass Spectra div を新設し「Trust your CV」振り返り記事 / concepts/optimization に「競プロはKaggleの役に立つ」 / concepts/tabular に Apple Silicon 向け高速化ライブラリ「xgboost-metal」 / milestones.md の「Kaggle Master 振り返り」に「Kaggle Masterになるまで」 / concepts/ai-agent に「2026年に参加した9つのコンペから考えたAIとの付き合い方」）。competition-hosting、optimization、tabular、ai-agent の「押さえどころ」を更新。Google - The Gemma 4 Developer Agent Competition、The Pokémon Company - PTCG AI Battle Challenge Simulation および公式サイト、Kaggle Advent Calendar 2026 は既掲載のためスキップ、SIGNATE「第５回 空戦AIチャレンジ」の終了告知および ARC Prize 2026 - ARC-AGI-3 は時限性／解法未掲載のためスキップ
- 2026-12-25 restructure: サイト全体の事実関係・表記・構成の点検と機能強化を実施。（1）最新状況とリンクの更新: `docs/quickstart.md` の Kaggle 登録ユーザー数を 3000 万人超へ更新し、Notebook の R 言語サポート終了と Papers with Code の Hugging Face Papers 移行・東京工業大学の現校名補足を反映、`README.md` の公開終了済み Kaggler Ja Wiki リンクと GitHub Actions ワークフローへの 404 リンクを修正、`docs/recent.md` の Threads URL と `docs/solutions.md` の Kaggle Solutions URL を移転先へ更新、`docs/events.md` の裸の URL 2 件・誤ネスト・開催済み／2027 年開催イベントの年表記を修正。（2）一覧・概念ページの整理と表記統一: `docs/milestones.md` の誤配置エントリ（Master・Grandmaster 振り返り・インタビュー計 31 件）を本来の見出しへ移設し `Kaggleに入門しました` の誤注釈を本文に基づき修正、`docs/books.md` の重複削除と出版年月順の整列、`docs/solutions.md` の開催年誤り修正（RSNA Intracranial Aneurysm Detection・MABe Challenge 等）・`その他` div の解消と個別コンペへの振り分け・ProbSpace／Solafune のプラットフォーム分類整備・開催年降順への並び替え・他ページ対象記事の移設（`milestones.md`・`concepts/ai-agent.md`）、概念ページ群の「押さえどころ」句点・全角括弧・関連概念ラベルの統一を実施。（3）機能追加とツール修正: `tools/fetch_competitions.py` と `jekyll-gh-pages.yml` を公開中 Pages JSON からの引き継ぎ方式へ変更して終了直後コンペの保持を復旧し `docs/competitions.json` を更新、`tools/build_search_index.py` と `tools/verify_wiki.py`・`tools/check_external_links.py` のパーサと検査項目を強化、`_layouts/default.html`（自動ページ内目次・現在地強調・`/` ショートカット・トップへ戻るボタン・共通フッター・重複 meta 解消）、`docs/search.md`（概念解説索引・カテゴリ絞り込み・ハイライト・URL 同期）、`docs/solutions.md`（キーワード検索・バッジクリック絞り込み・記事数表示・URL 同期）、`docs/concept-map.md`（ページ名検索・接続ノード遷移・タッチ操作）、`docs/calendar.md`（表カラムソート）を拡張
- 2026-12-19 ingest: WKN #366 → 新規 5 件（concepts/environment に Kaggle Notebook の GPU 待ち時間に関する公式報告「[Product update] Update on Queue Times」と「KagglerのためのSRE入門」 / concepts/pytorch に「What's new in TensorFlow 2.22」 / concepts/agent-competition に「Pokémon Trading Card Game AI Battle Challenge」公式サイト / concepts/image-recognition に「画像モデルのバックボーンを選ぶときに考えていること」）。environment、pytorch、image-recognition の「押さえどころ」を更新。CIBMTR - Equity in post-HCT Survival Predictions、The Pokémon Company - PTCG AI Battle Challenge Simulation は既掲載のためスキップ、Novartis - Breast Cancer Progression Prediction（開始告知）、Enveda CASMI 2026 - Molecule ID From Mass Spectra（終了告知）は時限性のためスキップ、ポケモンカードゲームAIエージェントの開発コンテスト第二ラウンド配信は掲載見送り
- 2026-12-12 ingest: WKN #365 → 新規 8 件（service.md と concepts/tabular に TabPFN-4 活用 Claude Code プラグイン「Autofit」 / events.md に「5-Day AI Evaluation Intensive Course with Google」、「第7回 関東Kaggler会」、「Kaggler オープンハウス @ PFNオフィス」および当日発表スライド / solutions.md の RSNA Knee Abnormality Detection に金メダル振り返り記事、Google - The Gemma 4 Developer Agent Competition に銀メダル振り返り記事、The Pokémon Company - PTCG AI Battle Challenge Simulation に振り返り記事）。tabular と evaluation-validation の「押さえどころ」を更新。RSNA Knee Abnormality Detection、Kaggriculture、Gemma 4 Developer Agent Competition、PTCG AI Battle Challenge Simulation は既掲載のためスキップ、ARC Prize 2026（ARC-AGI-2、ARC-AGI-3）の最終結果発表は時限性のためスキップ、著者プロフィールリンク（philippsinger）はスキップ
- 2026-12-05 ingest: WKN #364 → 新規 9 件（recent.md に「AI エージェントを用いた Everyday Kaggle News 運用」 / concepts/tabular に TabPFN-4 関連 3 件〔公式発表記事、Kaggle コミュニティコンペ 17 件でのベンチマーク、LightGBM との比較検証〕 / concepts/ai-agent に「【Kaggle × Claude Code】Agentを開発チームとして回す：人間が課題に集中するための体制づくり」 / solutions.md に KDD Cup 2026: Data Agents for Complex Data Analysis div を新設し優勝解法紹介記事、Data Science Osaka Autumn 2026 div を新設し参加報告スライド〔コンペページ併記〕、Google - The Gemma 4 Developer Agent Competition div を新設しコンペ紹介記事と 1 位 Writeup 解説記事）。tabular、ai-agent、agent-competition の「押さえどころ」を更新。Google - The Gemma 4 Developer Agent Competition（終了告知兼既掲載）、Kaggle Advent Calendar 2026、KDD Cup 2026（dataagent.top）、RSNA Knee Abnormality Detection は既掲載のためスキップ
- 2026-11-28 ingest: WKN #363 → 新規 3 件（books.md に『AHC入門 ―見て、考えて、改善するAtCoder Heuristic Contest』 / events.md の関西Kaggler会 2026#2 に参加録 / concepts/nlp-llm-trends に Fine-tune Gemma 4 models）。関西Kaggler会 交流会 in Osaka 2026#2 は既掲載のためスキップ、Generalist Gaming Agent の開始告知および Google DeepMind / Kaggle の求人情報は時限性のためスキップ
- 2026-11-21 ingest: WKN #362 → 新規 2 件（concepts/competition-hosting に「続・コミュニティコンペのススメ」 / solutions.md の RSNA Knee Abnormality Detection div に振り返り・上位解法まとめ）。competition-hosting の「押さえどころ」にコミュニティコンペの近年の機能拡充と事例を反映。Santa 2026 および SIGNATE 第 3 回地理空間情報データチャレンジの開始告知は時限性のためスキップ、RSNA Knee Abnormality Detection・Bench Summit 2026・Kaggle 公式 YouTube チャンネル（@kaggle、solutions.md 掲載 URL の変種）は既掲載のためスキップ
- 2026-11-18 restructure: 初めてサイトを見る人の視点で全体の文章・概念粒度・トップページ導線を推敲・再構成。（1）概念ページ 16 本の見直し: `ai-agent.md` からコンペ案件リンク 3 件を `agent-competition.md` へ移設して役割を整理、`nlp-llm.md` の「コンペの定跡」（48 件）を 3 小見出しへ分割、`pytorch.md` の H1 を「深層学習の実装・高速化（PyTorch 等）」へ改名、長文の「押さえどころ」の分割と初出専門用語（CV・LB・GBDT・EDA 等）の補足を追加。（2）`README.md` の再構成: 冒頭に初学者向けの入口（入門ガイド・開催カレンダー・コンペ解法・検索／概念マップ）を新設し、「目次」を「最近の更新」より前へ移動、「LLM Wiki」「AtCoder Clans」等のメタ説明を「このサイトについて・更新フロー」へ整理、`pytorch.md` の目次ラベルを H1 と同期。（3）`docs/quickstart.md` の見直し: 提出・順位表・メダルの基本仕組みを追記、「コンペ開催カレンダー」への導線を強化して X bot の重複記載を「最新情報の確認」へ集約、「定番資料」（21 件）を 3 小見出しへ整理
- 2026-11-14 ingest: WKN #361 → 新規 7 件（events.md の「Kaggle Advent Calendar」に 2026 / solutions.md に Biohub - Cell Tracking During Development div を新設し 3 位解法スライド〔論文・ソースコード併記〕および 5 位解法 / solutions.md の RSNA Knee Abnormality Detection div に 67 位銀メダル解法 / events.md に「九州 Kaggler 会」を新設し第 1 回 / events.md の第 6 回関東 Kaggler 会に取材レポート / events.md の第 2 回沖縄 Kaggler 会に開催報告）。
- 2026-11-07 ingest: WKN #360 → 新規 2 件（solutions.md に RSNA Knee Abnormality Detection div を新設し銅メダル解法 / concepts/environment に Slurm 活用記事）。environment の「押さえどころ」にジョブスケジューラ導入による単一 GPU の有効活用とコーディングエージェント連携を反映。ARC Prize 2026 - ARC-AGI-2 および ARC-AGI-3 の提出締切告知は時限性のためスキップ
- 2026-11-03 lint: Issue #25（リンク切れ検査 2026-11）の要手動確認 URL（108 件）を Chrome ヘッドレス等で全件再精査。（1）リダイレクト先や移転先が確認できた計 8 件の URL を更新（`docs/milestones.md` の AAMT 長尾賞受賞記事、`concepts/tabular.md` の deep-table 記事、`concepts/experiment-management.md` の pysen 記事、`docs/platform.md` の森羅プロジェクト公式サイト、`docs/events.md` および `docs/books.md` の currypurin 記事 2 件を独自ドメイン失効に伴い hatenablog ドメインへ、`docs/solutions.md` の t88 参加録 2 件を同様に hatenablog ドメインへ差し替え）。（2）ドメイン失効・接続不能・ブログ非公開化が確認された計 18 件を削除（`docs/events.md` 4 件、`concepts/nlp-llm-trends.md` 6 件、`docs/solutions.md` 4 件〔うちリンク 0 件となった RSNA 2022 Cervical Spine Fracture Detection の div を削除〕、`concepts/experiment-management.md` 1 件、`concepts/audio.md` 1 件、`concepts/nlp-llm.md` 1 件、`concepts/image-recognition-trends.md` 1 件）。（3）`medium.com` / `towardsdatascience.com` や `rist.co.jp`、`shoeisha.co.jp` などの 82 件はブラウザから正常閲覧可能であることを確認し維持

- 2026-11-02 lint: Issue #25（リンク切れ検査 2026-11）で報告および手動確認された外部リンク切れ・移転先 URL を精査。（1）移転先・リダイレクト先が確認できた 4 件の URL を更新（`docs/wiki/concepts/evaluation-validation.md` の Uncertainty Baselines 解説記事を旧 Google Blog から `research.google` へ、`docs/quickstart.md` のディープラーニング講義資料を旧 Medium URL から著者サブドメインへ、`docs/wiki/concepts/image-recognition-trends.md` の FixMatch 解説記事を旧 Medium から `note.com` へ、`docs/wiki/concepts/pytorch.md` の Label Smoothing 解説記事を旧 Medium URL から著者サブドメインへ差し替え）。（2）404 によるリンク切れが確認された 7 件を削除（`docs/solutions.md` 1 件、`docs/wiki/concepts/optimization.md` 1 件、`docs/wiki/concepts/image-recognition-trends.md` 2 件、`docs/wiki/concepts/pytorch.md` 1 件、`docs/milestones.md` 1 件、`docs/service.md` 1 件）。なお、Issue #25 で 404 として報告されていた Topcoder の記事は GET リクエストで 200 応答が確認できたため維持し、403 などで要手動確認とされていたリンクのうち閲覧可能と確認されたものは維持
- 2026-10-31 ingest: WKN #359 → 新規 5 件（events.md の「その他」に Bench Summit / platform.md の「学会併設コンペ」に FT-LLM 2027 / concepts/optimization の「入門・基礎」に AHC はじめての実装教材 / concepts/ai-agent に「AIエージェント時代、Kaggleにどう取り組むか」/ concepts/nlp-llm-trends の「研究動向・サーベイ・イベント」に「現代AI入門: 大規模言語モデルから思考するシステムへ」）。optimization の「押さえどころ」に C++ によるヒューリスティック実装教材を、ai-agent の「押さえどころ」に人間とエージェントの役割分担指針を、nlp-llm-trends の「押さえどころ」に推論時計算と思考システムへの展開を、evaluation-validation の「押さえどころ」に AI ベンチマーク標準化サミットを反映
- 2026-10-24 ingest: WKN #358 → 新規 5 件（concepts/environment に Kaggle Notebook の R 言語サポート終了アナウンス / milestones.md の「称号分析」に Kaggle Grandmaster 分析レポート -2026年版- / concepts/nlp-llm-trends に UltraBERT 論文 / concepts/mindset に Think IT 連載「Kaggleは『データ人材を育てる』のに役立つ」 / solutions.md の The Pokémon Company - PTCG AI Battle Challenge Simulation div に銅メダル解法）。environment の「押さえどころ」に R 言語サポート終了と Python 環境への集約を、nlp-llm-trends の「押さえどころ」に ModernBERT や UltraBERT などエンコーダ事前学習の進化を反映。RSNA Knee Abnormality Detection の終了告知および Google Quantum AI の開始告知は時限性のためスキップ
- 2026-10-17 ingest: WKN #357 → 新規 1 件（concepts/code-competition にコンペ終了時刻の提出採点仕様の標準化に関する公式アナウンス）。code-competition の「押さえどころ」に締切時の推論完了ルールの標準化を反映。Kaggle の新 UI（黄色基調への更新）および Kaggriculture の最終結果判明は既掲載、Name That LLM の開始告知は時限性のためスキップ
- 2026-10-12 ingest: WKN #356 → 新規 6 件（solutions.md の The Pokémon Company - PTCG AI Battle Challenge Simulation div に 2 位解法スライド / concepts/tabular に Polars 2.0 リリース記事 / events.md の「沖縄 Kaggler 会」に第 2 回と発表資料「スマホでkaggle」・「その他」に Kaggler の海外経験を聞く会 #2 / concepts/nlp-llm-trends に EmbeddingGemma 2 の公開記事（Hugging Face 併記））。nlp-llm-trends の「押さえどころ」にマルチモーダル埋め込みモデルの動向を反映。NFL Big Data Bowl 2027 の開始告知、ノーベル物理学賞に伴う IceCube コンペへの言及は時限性のためスキップ
- 2026-10-02 lint: Issue #7（リンク切れ検査 2026-08）、Issue #14（同 2026-09）、Issue #19（同 2026-10）で報告された外部リンク切れおよび要手動確認 URL を精査。（1）移転先が確認できた 3 件の URL を更新（`docs/books.md` の『Kaggleコンペティション チャレンジブック』をマイナビ出版の削除済みページから Amazon ページへ、`concepts/image-recognition-trends.md` の CLIP 解説記事を旧 GitHub Pages から移転先の `deepschool.ai` へ、`concepts/nlp-llm.md` の O'Reilly『Natural Language Processing with Transformers』を廃止された早期プレビュー版 ISBN から正式版 URL へ差し替え）。（2）404 またはドメイン消滅（`NXDOMAIN`、ドメイン失効後の第三者取得を含む）や非公開化が確認された計 14 件のリンクを削除（`concepts/image-recognition-trends.md` 4 件、`docs/solutions.md` 3 件、`concepts/tabular.md` 2 件、`concepts/nlp-llm.md` 1 件、`concepts/evaluation-validation.md` 1 件、`concepts/pytorch.md` 1 件、`docs/platform.md` 1 件、`docs/service.md` 1 件）。（3）`tools/check_external_links.py` で `HEAD` リクエストが `404` を返した場合も `GET` で再確認するよう改善（`topcoder.com` のように `HEAD` のみ `404` を返しブラウザや `GET` では正常閲覧できるサイトの誤検知を防止）。Issue #7 のみで 404 となっていた `ai-shift.co.jp` の 9 件は一時的な応答不良で 9 月以降は全件復旧しているため維持
- 2026-10-02 restructure: Gemini 3.8 Flash により全 20 本の概念ページおよび一覧ページ 8 本（quickstart / recent / books / platform / service / milestones / events / solutions）・README.md の文章を見直し・推敲。`.gemini/skills/japanese-tech-writing/` の文章規範に従い、LLM 特有の空虚な強調表現（「重要なのは」「不可欠」「核心」「鍵となる」「〜において」「〜の観点から」「掘り下げる」「言語化する」など）や冗長な受動態・重複表現、地の文での並列中黒（・）を解消し、未注釈エントリの注釈バックフィルもあわせて実施（注釈カバレッジ 78% → 82%）
- 2026-10-02 ingest: WKN #355 → 新規 5 件（concepts/tabular に TabFM 論文、TabFM-Auto 論文、NVIDIA Kumo Tabular の公開記事 / solutions.md の The Pokémon Company - PTCG AI Battle Challenge Simulation div に銀メダル参加記 1 件 / concepts/mindset に Think IT 連載第 7 回）。tabular の「押さえどころ」に合成データ事前学習のゼロショット基盤モデル（TabFM、Kumo Tabular）と LLM エージェント併用枠組み（TabFM-Auto）の動向を反映。Biohub - Cell Tracking During Development の終了、Kaggriculture の提出締切、The Pokémon Company - PTCG AI Battle Challenge Playground の開始は時限性のためスキップ
- 2026-10-02 ingest: WKN #354 → 新規 5 件（concepts/environment に Google AI プランへの Colab 統合発表 / concepts/ai-agent と concepts/competition-evolution に Google - The Gemma 4 Developer Agent Competition（Paper Track 併記） / solutions.md の AI Agent Security div に 14 位金メダル解法資料 / concepts/nlp-llm-trends に意思決定特化モデル Jev の使い分け記事）。environment、ai-agent、competition-evolution、agent-competition の「押さえどころ」を更新。The Pokémon Company - PTCG AI Battle Challenge Strategy の第 1 ラウンド評価結果発表は時限性のためスキップ
- 2026-10-02 ingest: WKN #353 → 新規 2 件（solutions.md の The Pokémon Company - PTCG AI Battle Challenge Simulation div に 455 位銅メダル解法 / milestones.md の「Kaggle Expert 振り返り」に 1 件）。Enveda CASMI 2026 - Molecule ID From Mass Spectra の開催告知は時限性のためスキップ
- 2026-10-02 ingest: WKN #352 → 新規 3 件（concepts/evaluation-validation に ExtractBench / concepts/competition-hosting に YANS2026 の初学者向けハッカソン設計記事 / solutions.md の AI Agent Security div に 4 位金メダル解法）。evaluation-validation と competition-hosting の「押さえどころ」を更新
- 2026-09-05 ingest: WKN #351 → 新規 8 件（solutions.md の ROGII div に 1 件 / solutions.md に div 2 新設（AI Agent Security - Multi-Step Tool Attacks に 3 件・The Pokémon Company - PTCG AI Battle Challenge Simulation に 1 件）/ events.md の「その他」に解法共有会 1 件 / books.md に 1 件 / concepts/nlp-llm-trends に第 18 回最先端 NLP 勉強会 / concepts/competition-evolution・concepts/agent-competition に AI Agent Security のコンペページ）。competition-evolution の「押さえどころ」に 1 項目（エージェントを攻撃対象とする形式の登場と、Public/Private の評価差に対して失敗理由の異なる提出を用意する戦略）、ai-agent に 2 項目（方針決定と採否判定は人・実装と確認はエージェントという分担、および判定基準の設計と自己チェックの限界）、agent-competition に 3 項目（評価条件を固定しないと改善を見誤る点、ルールベースから探索・価値関数・行動クローン・自己対戦・相手推定へ積み上げる定番の順序、エージェントを攻撃対象に据える形式の登場）を追記。The Pokémon Company - PTCG AI Battle Challenge Simulation の最終結果判明と AI Agent Security の終了の報は時限性のためスキップ（両コンペのページは concepts/agent-competition・competition-evolution に既掲載、または今回追加）。コンペ URL は末尾スラッシュなしに揃えた（docs/competitions.json の表記と一致）。Substack へは GitHub Actions 環境から直接アクセスできず（Cloudflare のボット対策）、テキスト抽出プロキシ経由で号とアーカイブを取得した。なお WKN #350（2026-08-28 配信）は本ログに記録がなく未取り込みだった（今回の対象は最新号のため未着手。2026-09-11 の行で遡って取り込み済み）
- 2026-09-11 ingest: WKN #344（2026-07-17 配信。weekly-ingest が固定ブランチを上書きしていたため未取り込みだった分の遡及）→ 新規 5 件（events.md に Fields Model Day（AIMO 報告会）/ concepts/competition-hosting に Kaggle コンペ開催費用の記事 / concepts/ai-agent に「コーディングエージェント時代のKaggle」 / concepts/mindset に「Kaggleで成長するために意識したこと」 / concepts/competition-evolution に The 2026 NeuroGolf Championship のコンペページ）。ai-agent の「押さえどころ」に 1 項目（実装が容易になった分、勝負どころが勝敗の決まり方の見極め・CV 設計・データ解釈へ移る点）、mindset に 1 項目（目的が順位の最大化にすり替わることで停滞が起きる構図）を追記
- 2026-09-11 ingest: WKN #345（2026-07-24 配信。同上の遡及）→ 新規 5 件（concepts/nlp-llm-trends に Gemini 3.6 Flash ほかの追加発表と HAKARI-Bench / service.md に Kaggle AI Benchmarks / concepts/competition-hosting に「Measuring Progress Toward AGI」ハッカソンの受賞発表スレッド / concepts/competition-evolution に Kaggle Head of Product のインタビュー動画）。competition-hosting の「資料」に小見出し「審査・運営ルールの設計」を新設した
- 2026-09-11 ingest: WKN #346（2026-07-31 配信。同上の遡及）→ 新規 5 件（concepts/agent-competition と concepts/competition-evolution に Kaggriculture のコンペページ / concepts/competition-hosting にポケカコンペの公開ノートブック締切の告知 / concepts/nlp-llm-trends に Bekko Embedding / events.md に Kaggle x コーディングエージェント勉強会の録画と資料まとめ）。competition-evolution の「押さえどころ」に 1 項目（対戦・攻撃・モデルの小ささなど、競う対象そのものが多様化した点）を追記。3 号とも Substack の JSON API（/api/v1/posts/<slug>）から本文を取得し、コンペの概要と規模は Kaggle の内部 API（GetCompetition）で確認した
- 2026-09-11 ingest: WKN #350（2026-08-28 配信。#351 の取り込み時に飛ばしていた分を遡って対応）→ 新規 5 件（service.md に AIYSS Kaggle League / concepts/environment に P100 提供終了の公式アナウンス / concepts/ai-agent に KDD Cup 2026「Data Agents for Complex Data Analysis」の公式サイトと Presentation Archive / concepts/mindset に「Kaggler流のプロダクト開発入門！」）。environment の「押さえどころ」に 1 項目（アクセラレータの世代交代と T4x2 への一本化）、ai-agent に 1 項目（データ分析エージェント自体を競わせるコンペの登場と、単一スコアで測りにくい対象の評価）、mindset に 1 項目（コンペの 4 段階をプロダクト開発に対応づける整理と、最小構成を先に通す勘所）を追記。The Pokémon Company - PTCG AI Battle Challenge Simulation の振り返り会（10 月 15 日）は号の時点で詳細未公開のためスキップ。号の本文は Substack の JSON API（/api/v1/posts/<slug>）から取得した。dataagent.top と aiyss.org は JS 描画のため HTML からは本文を取得できず、配信されている JS バンドルと構造化データから内容を確認している
- 2026-08-22 ingest: WKN #349 → 新規 5 件（milestones.md の「称号分析」に 1 件 / concepts/competition-hosting に 4 件）。competition-hosting の「押さえどころ」に 3 項目（金融予測コンペの設計史、CZII の後継コンペ検討で分野側と参加者側の望む設計が食い違った件、学会の開催支援制度の広報面での効果）、competition-evolution の「押さえどころ」に 1 項目（upload 形式の縮小がメダルの情報価値を下げたという分析）を追記。「The Pokémon Company - PTCG AI Battle Challenge Simulation」の提出締切の報は時限性のためスキップ（コンペ自体は concepts/agent-competition と concepts/competition-evolution に既掲載）。CZII のコンペページは solutions.md に既掲載。人工知能学会の開催支援制度は旧 URL（www.ai-gakkai.or.jp 側）の募集案内が既掲載だが、今回の kikaku.ai-gakkai.or.jp 側は 2026 年度の条件（1 件あたり上限 50 万円）と過去の採択コンペ一覧を含む別ページのため、重複扱いせず併記した。Substack へは GitHub Actions 環境から直接アクセスできず（Cloudflare のボット対策）、テキスト抽出プロキシ経由で号を取得した。Nature Methods の CZII 論文も同様に認証リダイレクトで WebFetch が通らず、プロキシ経由で本文を確認している
- 2026-08-15 ingest: WKN #348 → 新規 5 件（solutions.md の ROGII - Wellbore Geology Prediction div に 2 件 / events.md の第 6 回関東 Kaggler 会に参加録 2 件 / concepts/tabular に XGBoost 原論文）。tabular の「押さえどころ」に XGBoost 原論文を起点とする GBDT の系譜を、time-series の「押さえどころ」に系列を 2 次元画像化して U-Net で解く定跡を追記。Kaggle「Head of AI Ecosystem」の求人情報は時限性のためスキップ。NVIDIA Nemotron Model Reasoning Challenge の優勝チーム配信は 8 月 26 日の配信予告で内容を確認できないためスキップ（コンペの div は既存）。Substack へは GitHub Actions 環境から直接アクセスできず（Cloudflare のボット対策）、テキスト抽出プロキシ経由で号を取得した。XGBoost 論文は ACM DL が bot 対策で取得できないため、arXiv 版（1603.02754）で内容を確認した上で号の記載どおり ACM DL の DOI URL を掲載している
- 2026-08-08 ingest: WKN #347 → 新規 6 件（books.md / solutions.md に div 1 新設（ROGII - Wellbore Geology Prediction）/ concepts/image-recognition, competition-hosting ×2, competition-evolution）。competition-hosting と competition-evolution の「押さえどころ」に各 1 項目を追記。「第 6 回関東 Kaggler 会」は events.md に既掲載のためイベント自体はスキップし、発表資料のみ competition-evolution に掲載。RSNA Knee Abnormality Detection の開催告知と ROGII の終了告知は時限性のためスキップ。Substack へは GitHub Actions 環境から直接アクセスできず（Cloudflare のボット対策）、テキスト抽出プロキシ経由で号を取得した。書籍『マルチモーダルモデル入門』は Amazon のページが 500 を返したため、号の記載（技術評論社・2026 年 9 月刊）に基づいて登録している
- 2026-07-31 restructure: 「[コンペ形式・技術動向の変遷](./concepts/competition-evolution.md)」のデータ種別図に 2026 年（進行中）を暫定値として追加（2015〜2025 → 2015〜2026）。2026 はコンペタグが未整備のため、メダル対象 24 件のうち内容が明確な 18 件を締切・タイトルから手作業で分類（データ種別に馴染まない 6 件＝Santa 最適化・RNA 3D Folding・ARC-AGI-2／3・NeuroGolf・Kaggriculture は除外）。他の年（タグ由来）と集計方法が異なる旨、および ARC・AIMO 等の推論・エージェント系が「データ種別」に収まらず 2026 のシフトを過小評価しうる旨を図の注記に明記。2026 の棒は淡色＋斜体の `'26*` ラベルで暫定と区別
- 2026-07-31 restructure: 管理者の依頼により概念ページ「[コンペ形式・技術動向の変遷](./concepts/competition-evolution.md)」を全体更新。Kaggle 公式 Meta Kaggle データセットから抽出したメダル対象コンペ（`CanQualifyTiers` が真の 461 件）を締切年で集計し、データ種別の年次構成（2015〜2025）を「構成比／件数」切り替え・ホバー付きのインタラクティブな積み上げ棒グラフとして新セクション「データで見る：メダル対象コンペのデータ種別構成」に埋め込み（`docs/calendar.md` と同じインライン SVG 方式。テンプレートは維持しつつ図を追加）。あわせて「押さえどころ」に定量的な裏づけ（表データの構成比が 2015 年の 8 割超から 2020 年代半ばに 1〜2 割へ低下、2019 年は画像が過半の 27 件中 14 件、2024 年はテキストが単年最大種別の 8 件など）を追記。図データは Meta Kaggle の 2026-07-31 取得時点のスナップショットを JS 内にハードコードしており、データ種別はコンペタグからの推定（タグ付き 245/326 件、カバー率 75%）である旨を図に注記。資料エントリは変更していない
- 2026-07-17 restructure: 管理者の依頼により一覧ページ「[コンペ開催カレンダー](../calendar.md)」を新設。Pages ビルド（jekyll-gh-pages ワークフロー、push 時に加えて毎日 06:00 JST に定期実行、`tools/fetch_competitions.py`）が Kaggle API から開催中のメダル対象コンペ（awardsPoints が真のもの）を取得して `docs/competitions.json` を生成し、`docs/calendar.md` がカテゴリ別の色分け・絞り込み・ツールチップ・表形式ビュー付きのタイムラインで表示する。締切が 400 日以上先のコンペは「常設・長期開催」として分離して表示。README.md の目次（「情報収集・コミュニティ」）と [最新情報の確認](../recent.md) の「コンペの開催情報」に導線を追加。稼働にはリポジトリシークレット KAGGLE_API_TOKEN（従来形式の KAGGLE_USERNAME / KAGGLE_KEY でも可）の設定が必要
- 2026-07-16 restructure: `docs/quickstart.md` に新セクション「話題別の学び方ガイド」を追加。表データ・画像認識・自然言語処理・LLM・時系列予測・音声・グラフ・推薦・数理最適化・エージェント対戦の9話題について、対応する概念ページと最初に読むべき入門資料1本を案内する導線を新設した。初学者が「Titanicの先」で興味のある話題を選んだ後、迷わず該当概念ページの「押さえどころ」「入門・基礎」に進めるようにする狙い。データ種別によらず共通する土台（実験管理・環境構築・性能評価と検証・コードコンペティション）と心構えページへの案内も追加。既存の「定番資料」節・他のセクションは変更していない
- 2026-07-14 ingest: 新規概念ページ「[コンペ形式・技術動向の変遷](./concepts/competition-evolution.md)」を新設（資料18件、4つの `###` 小見出しに整理）。表データ・GBDT 中心の時代から、画像・NLP の深層学習化とコード提出形式の定着、LLM・エージェントの主役化、対戦型コンペの評価基盤化までを横断する時系列の見取り図として作成。既存の[表データコンペ](./concepts/tabular.md)・[画像認識コンペ](./concepts/image-recognition.md)・[自然言語処理コンペ](./concepts/nlp-llm.md)・[コードコンペティション](./concepts/code-competition.md)・[エージェント対戦コンペ](./concepts/agent-competition.md)・[AI エージェント活用](./concepts/ai-agent.md)・[性能評価と検証](./concepts/evaluation-validation.md)の各ページから資料・洞察を再構成したもので、新規の資料発掘はしていない。上記7ページの「関連概念」に本ページへの相互リンクを追加。README.md の目次（「技術動向」見出し）・最近の更新を更新
- 2026-07-14 restructure: Weekly Kaggle News 全号（#1〜#343）のバックフィルが完了し資料が出揃ったことを受け、全19本の概念ページの「押さえどころ」を推敲。各ページの資料欄（タイトル・注釈）を通読し、資料が少なかった時期に書かれたまま更新されていなかった記述や、複数ソースを横断すれば読み取れるのに反映されていなかった時系列的な変化・定番パターンを補強した（例: tabular.md の GPU 高速化・Target Encoding の系譜、nlp-llm-trends.md の日本語モデルの担い手の変遷、pytorch.md の Optimizer 系譜、graph.md の学習リソース拡充など）。「資料」欄・「関連概念」欄・ページ構成（見出し）は一切変更していない。特定資料に強く依存する主張には資料へのリンクを付与し、事実の捏造は行っていない
- 2026-07-14 lint: サイト全体監査で見つかった 3 件に対応。(1) `.claude/skills/lint/SKILL.md` の検査項目リストが `tools/verify_wiki.py` に追加済みの検査6〜8（solutions.md 競技名重複・URL重複・未エスケープパイプ検出）を反映していなかったため追記。(2) `docs/service.md` が概念マップ上で孤立（接続数0）していたため、environment.md（開発ツール文脈）・ai-agent.md（コーディングエージェント向けプラグイン文脈）・mindset.md（コミュニティ文脈）の「関連概念」にリンクを追加。(3) `.github/workflows/monthly-linkcheck.yml` に job レベルの `timeout-minutes: 90` を追加（リンク総数の増加に伴う実行時間肥大化への備え）
- 2026-07-14 restructure: README.md の目次を再構成。「実践・定跡（コンペのタスク別）」と「一般的な研究・モデル動向」が同じ見出しに混在していた点を解消するため、[画像認識・視覚モデルの技術動向](./concepts/image-recognition-trends.md)・[LLM・自然言語処理の技術動向](./concepts/nlp-llm-trends.md) の 2 ページを「### データ種別・タスク」から独立した新見出し「### 技術動向」へ移動。また 1 ページのみで独立していた「### コンペの開催」見出しを廃止し、[コンペ開催](./concepts/competition-hosting.md) を「### 情報収集・コミュニティ」へ統合（開催側の知見はコンペ選定・エコシステムの情報という点で platform.md・events.md と性質が近いと判断）。ページ本体・エントリは変更していない。`docs/concept-map.md` の `GROUPS`／`COLORS` 配列を新しい見出し構成に合わせて更新（`docs/graph.json` はビルド時に `tools/build_graph_data.py` が README.md から再生成するため、スクリプト自体の変更は不要）。将来的に他ページ（tabular など）が分割された場合も「### 技術動向」を受け皿にできる
- 2026-07-14 restructure: 資料件数が突出していた nlp-llm.md（213件）と image-recognition.md（145件）を、実践・定跡ページと技術動向ページに分割。nlp-llm.md は「入門・基礎」「コンペの定跡」（92件）を維持し、「モデル・技術動向」「日本語モデル・リソース」「ライブラリ・ツール」「研究動向・サーベイ・イベント」（120件）を新設の [LLM・自然言語処理の技術動向](./concepts/nlp-llm-trends.md) へ移設。image-recognition.md は「入門・基礎」「コンペの定跡」（24件）を維持し、「Vision Transformer・Transformer動向」「CLIP・マルチモーダル」「自己教師あり学習」「国際会議サーベイ・参加報告」「モデル・技術動向」（120件）を新設の [画像認識・視覚モデルの技術動向](./concepts/image-recognition-trends.md) へ移設。既存の `###` 小見出しをそのまま新ページへ移すのみで、資料エントリの文言・URL・注釈は変更していない（移設前後で URL 集合の一致を確認）。両新ページとも README.md の「### データ種別・タスク」に追記（カテゴリ自体は変更していないため `docs/concept-map.md` の `GROUPS` 配列・`tools/build_graph_data.py` の変更は不要）。他の概念ページ（tabular・competition-hosting など）は各小見出しが 30 件以下に収まっており、今回は分割対象から除外
- 2026-07-14 restructure: 監査で判明した「資料 15 件超・見出しなし」の概念ページ 13 本（image-recognition・tabular・pytorch・environment・mindset・competition-hosting・evaluation-validation・time-series・agent-competition・optimization・recommendation・audio・experiment-management は既存見出しを維持）に `###` 小見出しを追加して整理（nlp-llm.md は別コミットで先行対応済み）。全て機械的な並べ替えのみで、既存の資料エントリの文言・URL・注釈は一切変更していない（各ページで整理前後の項目数を比較し一致を確認）。nlp-llm.md（212件→6見出し）と image-recognition.md（144件→7見出し）は依然として資料件数が多く、将来的に複数ページへの分割も検討の余地がある

- 2026-07-14 lint: 監査で見つかった重複を解消。solutions.md の「RecSys Challenge 2020」div を「RecSys Challenge」div に統合。ai-agent・audio・experiment-management・agent-competition・optimization・mindset の各概念ページに残っていた solutions.md との重複エントリ計 6 件を削除（解法・参加録は solutions.md に一元化）。competition-hosting.md の開催論文と重複していた G2Net の論文リンクを solutions.md 側から削除。`tools/verify_wiki.py` に検査を3件追加: solutions.md 内の競技名(h3)重複検出、solutions.md と他ページの URL 重複検出、リスト項目内の未エスケープパイプ文字検出（kramdown がテーブルと誤解釈する問題の再発防止）

- 2026-07-14 restructure: 概念ページ「学会コンペ」を廃止。解法・参加録 23 件は `docs/solutions.md` へ移設（既存の AI王 div に 4 件追記、新設した KDD Cup / HuMob Challenge / 2COOOL の各 div と既存の汎用「学会コンペ」div に集約）、コンペ開催論文・開催報告 3 件は [コンペ開催](./concepts/competition-hosting.md) へ、残る概説・プロジェクトページ・開催告知 11 件は [コンペプラットフォーム](../platform.md) の新設セクション「学会併設コンペ」へ統合。重複していたエントリ 1 件は除去。README.md の目次・関連概念のリンクを更新

- 2026-07-14 ingest: WKN #1〜#9（9 号、並列取得バッチ処理）→ 新規 33 件。solutions.md に div 1 新設（Santa's Workshop Tour 2019）、既存の WiDS Datathon 2020 div に追記。nlp-llm ×8、tabular ×7、pytorch ×4、image-recognition ×4、evaluation-validation ×2、milestones ×5、optimization ×2、mindset ×3、service.md ×2、events ×2、environment ×2、graph ×2、experiment-management ×1 に配分。これで WKN 全号（#1〜#343）のバックフィルが完了
- 2026-07-14 ingest: WKN #10〜#24（15 号、並列取得バッチ処理）→ 新規 78 件。solutions.md に div 2 新設（Google QUEST Q&A Labeling / WiDS Datathon 2020）、既存の 2019 Data Science Bowl・SIGNATE・Nishika 各 div に追記。nlp-llm ×14、tabular ×15、image-recognition ×5、pytorch ×3、evaluation-validation ×7、optimization ×5、milestones ×8、mindset ×5、events ×2、environment ×2、time-series ×3、agent-competition ×1、graph ×1、competition-hosting ×3、service.md ×2、experiment-management ×1 に配分
- 2026-07-14 ingest: WKN #25〜#39（15 号、並列取得バッチ処理）→ 新規 114 件。抽出時に発見した URL/注釈の不一致（旧形式パーサの段落誤対応）1 件は誤情報として除外。solutions.md に div 9 新設（SIIM-ISIC Melanoma Classification / 第4回FUJIFILM Brain(s)コンテスト / TReNDS Neuroimaging / NFL Big Data Bowl / M5 Forecasting - Uncertainty / Accuracy / Deepfake Detection Challenge / iMet Collection 2020 - FGVC7 / Open Images 2019 - Object Detection / University of Liverpool - Ion Switching）、既存の Tweet Sentiment Extraction・Basketball Behavior Challenge・Abstraction and Reasoning Challenge・PANDA Challenge・SIGNATE 各 div に追記。nlp-llm ×16、tabular ×16、pytorch ×10、events ×8、milestones ×7、mindset ×7、image-recognition ×9、evaluation-validation ×3、code-competition ×1、recommendation ×2、time-series ×3、books.md ×3、quickstart.md ×3、service.md ×6、environment ×8、agent-competition ×3、competition-hosting ×3、experiment-management ×3、audio ×1、platform.md ×1 に配分
- 2026-07-14 ingest: WKN #40〜#54（15 号、並列取得バッチ処理）→ 新規 139 件。号 #40 はスラッグが `weekly-kaggle-issue-40-20-09-18`（「news」を含まない）である点を確認。solutions.md に div 11 新設（CDP - Unlocking Climate Solutions / Black-Box Optimization Challenge / OSIC Pulmonary Fibrosis Progression / Bengali.AI Handwritten Grapheme Classification / Basketball Behavior Challenge: BBC2020 / RSNA STR Pulmonary Embolism Detection / 2019 Data Science Bowl / Abstraction and Reasoning Challenge / RecSys Challenge 2020 / Prostate cANcer graDe Assessment (PANDA) Challenge / Cornell Birdcall Identification）、既存の MoA・OpenVaccine・Tweet Sentiment Extraction・SIGNATE・atmaCup 各 div に追記。nlp-llm ×13、tabular ×21、pytorch ×19、image-recognition ×10、events ×10、milestones ×12、audio ×5、books.md ×5、service.md ×9、optimization ×6、mindset ×3、competition-hosting ×3、agent-competition ×7、academic-competition ×3、evaluation-validation ×3、environment ×9、recommendation ×2、experiment-management ×4、quickstart.md ×6、platform.md ×2、time-series ×1 に配分
- 2026-07-14 ingest: WKN #55〜#69（15 号、並列取得バッチ処理）→ 新規 133 件（同一告知の重複 2 件はスキップ）。solutions.md に div 6 つ新設（Rainforest Connection Species Audio Detection / Lyft Motion Prediction for Autonomous Vehicles / Riiid! Answer Correctness Prediction / NFL 1st and Future - Impact Detection / IEEE-CIS Fraud Detection / OpenVaccine: COVID-19 mRNA Vaccine Degradation Prediction）、既存の MoA・SIGNATE・ProbSpace・atmaCup 各 div に追記。nlp-llm ×16、tabular ×22、pytorch ×10、experiment-management ×9、events ×12、milestones ×10、environment ×8、image-recognition ×8、academic-competition ×2、competition-hosting ×4、recommendation ×2、optimization ×3、graph ×2、evaluation-validation ×2、books.md ×3、agent-competition ×1、mindset ×3、platform.md ×2、service.md ×2、quickstart.md ×1、time-series ×4 に配分
- 2026-07-14 ingest: WKN #70〜#84（15 号、並列取得バッチ処理）→ 新規 102 件（Kaggle 求人募集など資料性の低い告知 1 件はスキップ）。solutions.md に div 6 つ新設（BirdCLEF 2021 / Shopee - Price Match Guarantee / Bristol-Myers Squibb – Molecular Translation / Coleridge Initiative - Show US the Data / Indoor Location & Navigation / ProbSpace「論文の被引用数予測」）、既存の AI王・SIGNATE・MLB 各 div に追記。nlp-llm ×15、image-recognition ×12、pytorch ×12、events ×14、tabular ×7、milestones ×4、recommendation ×6、evaluation-validation ×3、academic-competition ×3、agent-competition ×2、mindset ×2、experiment-management ×2、graph ×2、audio ×1、environment ×1、service.md ×2、platform.md ×2、quickstart.md ×1 に配分
- 2026-07-14 ingest: WKN #85〜#99（15 号、並列取得バッチ処理）→ 新規 92 件（同一内容の重複告知・時限性の初心者向けコンペ開始告知など計 4 件はスキップ）。アーカイブ全体を確認し、WKN が号 #1（2019-12-20）まで遡れることを確認（号 #40 のみスラッグが `weekly-kaggle-issue-40-...` 形式で「news」を含まない）。solutions.md に div 10 新設（Google Landmark Retrieval 2021 / Google Landmark Recognition 2021 / G2Net Gravitational Wave Detection / SETI Breakthrough Listen / Google Smartphone Decimeter Challenge / CommonLit Readability Prize / SIIM-FISABIO-RSNA COVID-19 Detection / MLB Player Digital Engagement Forecasting / #SwipeToSuccess）、既存の Solafune・SIGNATE 各 div に追記。nlp-llm ×12、image-recognition ×10、events ×13、milestones ×7、mindset ×4、pytorch ×5、tabular ×7、evaluation-validation ×4、environment ×5、recommendation ×2、academic-competition ×3、competition-hosting ×3、agent-competition ×1、graph ×1、code-competition ×1、audio ×1、optimization ×1、experiment-management ×3、service.md ×1、books.md ×1 に配分
- 2026-07-14 ingest: WKN #100〜#112（13 号、並列取得バッチ処理）→ 新規 94 件（Kaggle との関連が薄いプログラミング教育調査記事 1 件はスキップ）。solutions.md に div 9 つ新設（G-Research Crypto Forecasting / Sartorius - Cell Instance Segmentation / PetFinder.my - Pawpularity Contest / NFL Health & Safety - Helmet Assignment / Google Brain - Ventilator Pressure Prediction / chaii - Hindi and Tamil Question Answering / Nishika 小説家になろう ブクマ数予測 / エンジニアの年収予測 / Facebook AI Image Similarity Challenge）、既存の atmaCup・Solafune 各 div に追記。nlp-llm ×20、image-recognition ×13、solutions.md（新設含む）×19、milestones ×9、environment ×9、tabular ×7、events ×6、agent-competition ×7、pytorch ×4、recommendation ×4、audio ×4、competition-hosting ×3、evaluation-validation ×2、optimization ×2、time-series ×2、experiment-management ×1、code-competition ×1、service.md ×2、quickstart.md ×2、graph ×1、mindset ×1 に配分。これで WKN #100 まで遡及し、バックフィルの目標範囲を完了
- 2026-07-14 ingest: WKN #113〜#126（14 号、並列取得バッチ処理）→ 新規 62 件（他媒体で同一内容と判断した対談記事 1 件、時限性の他プラットフォームコンペ告知・入門講義資料など計 3 件はスキップ）。solutions.md に div 3 つ新設（Feedback Prize - Evaluating Student Writing / Happywhale - Whale and Dolphin Identification）、既存の NBME・Jigsaw・JPX・ProbSpace・Solafune 各 div に追記。nlp-llm ×15、image-recognition ×10、tabular ×7、events ×7、mindset ×4、environment ×3、competition-hosting ×3、academic-competition ×1、recommendation ×2、pytorch ×3、audio ×1、optimization ×1、agent-competition ×1、time-series ×1 に配分
- 2026-07-14 ingest: WKN #127〜#141（15 号、並列取得バッチ処理）→ 新規 67 件（時限性のコンペ開始告知・登録締切案内・資本提携ニュース 6 件はスキップ）。solutions.md に div 3 つ新設（Foursquare - Location Matching / Image Matching Challenge 2022 / BirdCLEF 2022）、既存の NBME・USPPPM・H&M・JPX・Nishika 各 div に解法・参加録を追記。nlp-llm ×17、image-recognition ×13、milestones ×5、events ×3、academic-competition ×3、mindset ×2、competition-hosting ×2、optimization ×1、tabular ×2、time-series ×1、graph ×2、agent-competition ×1、service.md ×1 に配分
- 2026-07-14 ingest: WKN #142〜#156（15 号、並列取得バッチ処理）→ 新規 68 件。solutions.md に div 6 つ新設（Mayo Clinic STRIP AI / Feedback Prize Effectiveness / Great Barrier Reef / Nishika 生鮮野菜 / Nishika ボケてコンペ / TPS May 2022）、JPX に追記。nlp-llm ×11、milestones ×9、events ×10、image-recognition ×8、environment ×7、mindset ×5、academic-competition ×5、time-series ×3、tabular ×3、competition-hosting ×4、evaluation-validation ×2、recommendation ×1、optimization ×1、experiment-management ×1 に配分。この時期の号（#147 以前）は HTML が blockquote 形式でなくなるため、抽出スクリプトに旧形式（段落直下のリンク＋直後の段落説明）へのフォールバックを追加した

- 2026-07-14 ingest: WKN #157 → 新規 9 件（solutions.md ×1（div）/ concepts/nlp-llm ×4, recommendation ×2, optimization ×1, experiment-management ×1, tabular ×1, milestones ×1, academic-competition ×1）
- 2026-07-14 ingest: WKN #158 → 新規 5 件（solutions.md ×2（div 新設）/ concepts/tabular, optimization / concepts/competition-hosting）
- 2026-07-14 ingest: WKN #159 → 新規 3 件（concepts/tabular, image-recognition, time-series）
- 2026-07-14 ingest: WKN #160 → 新規 2 件（concepts/nlp-llm / milestones.md）
- 注: 号 #160 のスラッグが weekly-kaggle-news-issue-160-22-12-31 に変更されているのを確認（同名の号が 2 件存在するため slug が特殊化）

- 2026-07-14 ingest: WKN #161 → 新規 3 件（concepts/nlp-llm ×2 / milestones.md）
- 2026-07-14 ingest: WKN #162 → 新規 4 件（concepts/tabular, pytorch, mindset / events.md）
- 2026-07-14 ingest: WKN #163 → 新規 4 件（solutions.md / concepts/nlp-llm, academic-competition, tabular）

- 2026-07-14 ingest: WKN #164 → 新規 2 件（concepts/image-recognition, nlp-llm）
- 2026-07-14 ingest: WKN #165 → 新規 2 件（solutions.md / concepts/tabular）
- 2026-07-14 ingest: WKN #166 → 新規 4 件（concepts/nlp-llm ×2, mindset / events.md）

- 2026-07-14 ingest: WKN #167 → 新規 2 件（concepts/nlp-llm, environment）。ChatGPT チャレンジ開催告知は時限性のためスキップ
- 2026-07-14 ingest: WKN #168 → 新規 4 件（concepts/tabular, environment, recommendation / milestones.md）
- 2026-07-14 ingest: WKN #169 → 新規 3 件（concepts/tabular, optimization / events.md）

- 2026-07-13 ingest: WKN #170 → 新規 2 件（milestones.md / concepts/pytorch）。併設コンペの開催告知 1 件はスキップ
- 2026-07-13 ingest: WKN #171 → 新規 3 件（concepts/experiment-management, nlp-llm, environment）
- 2026-07-13 ingest: WKN #172 → 新規 3 件（solutions.md / concepts/recommendation, agent-competition）

- 2026-07-13 ingest: WKN #173 → 新規 3 件（concepts/image-recognition, competition-hosting, recommendation）
- 2026-07-13 ingest: WKN #174 → 新規 3 件（solutions.md ×2 / concepts/tabular）
- 2026-07-13 ingest: WKN #175 → 新規 2 件（events.md / concepts/nlp-llm）

- 2026-07-13 ingest: WKN #176 → 新規 3 件（solutions.md、Solafune 超解像の div 新設 / milestones.md / concepts/tabular）
- 2026-07-13 ingest: WKN #177 → 新規 4 件（solutions.md ×2、ASL / LECR の div 新設 / concepts/agent-competition）
- 2026-07-13 ingest: WKN #178 → 新規 4 件（concepts/environment, nlp-llm ×2, image-recognition）

- 2026-07-13 ingest: WKN #179 → 新規 3 件（solutions.md / concepts/nlp-llm ×2）
- 2026-07-13 ingest: WKN #180 → 新規 3 件（solutions.md、Stable Diffusion I2P の div 新設 / concepts/academic-competition, nlp-llm）
- 2026-07-13 ingest: WKN #181 → 新規 3 件（solutions.md / concepts/environment, pytorch）

- 2026-07-13 ingest: WKN #182 → 新規 6 件（solutions.md / milestones.md / concepts/image-recognition, pytorch, nlp-llm, tabular）
- 2026-07-13 ingest: WKN #183 → 新規 5 件（milestones.md / events.md / concepts/nlp-llm, image-recognition, environment）
- 2026-07-13 ingest: WKN #184 → 新規 1 件（concepts/tabular）。開催告知 2 件はスキップ

- 2026-07-13 ingest: WKN #185 → 新規 2 件（solutions.md、IMC2023 の div 新設 / concepts/environment）
- 2026-07-13 ingest: WKN #186 → 新規 3 件（solutions.md、PSP の div 新設 / concepts/nlp-llm, time-series）
- 2026-07-13 ingest: WKN #187 → 新規 7 件（recent.md / events.md / concepts/graph, nlp-llm ×3, pytorch）。Keras Core は後継の Keras 3.0 既掲載のためスキップ

- 2026-07-13 ingest: WKN #188 → 新規 4 件（solutions.md、Vesuvius Ink Detection の div 新設 / concepts/tabular, nlp-llm, image-recognition）
- 2026-07-13 ingest: WKN #189 → 新規 3 件（milestones.md / concepts/environment, experiment-management）。ドキュメント多言語化のニュース 1 件はスキップ
- 2026-07-13 ingest: WKN #190 → 新規 2 件（events.md / concepts/ai-agent）

- 2026-07-13 ingest: WKN #191 → 新規 4 件（solutions.md ×2、#15 atmaCup の div 新設 / platform.md / concepts/nlp-llm）
- 2026-07-13 ingest: WKN #192 → 新規 4 件（solutions.md ×2、ICR の div 新設 / milestones.md / concepts/nlp-llm）
- 2026-07-13 ingest: WKN #193 → 新規 2 件（concepts/environment, academic-competition）

- 2026-07-13 ingest: WKN #194 → 新規 1 件（concepts/nlp-llm）。既掲載書籍の URL 変種 1 件はスキップ
- 2026-07-13 ingest: WKN #195 → 新規 3 件（solutions.md / milestones.md / concepts/academic-competition）
- 2026-07-13 ingest: WKN #196 → 新規 4 件（solutions.md、飛行機雲コンペの div 新設 / concepts/tabular ×2, nlp-llm）

- 2026-07-13 ingest: WKN #197 → 新規 2 件（solutions.md / concepts/pytorch）
- 2026-07-13 ingest: WKN #198 → 新規 2 件（concepts/time-series, nlp-llm）
- 2026-07-13 ingest: WKN #199 → 新規 5 件（concepts/academic-competition ×2, competition-hosting, optimization, pytorch）

- 2026-07-13 ingest: WKN #200 → 新規 3 件（events.md / milestones.md / concepts/image-recognition）
- 2026-07-13 ingest: WKN #201 → 新規 5 件（solutions.md ×4 / concepts/competition-hosting）
- 2026-07-13 ingest: WKN #202 → 新規 3 件（solutions.md、RSNA 2023 Abdominal の div 新設 / concepts/evaluation-validation, competition-hosting）

- 2026-07-13 ingest: WKN #203 → 新規 1 件（concepts/audio）。既掲載シリーズの告知と初学者体験記はスキップ
- 2026-07-13 ingest: WKN #204 → 新規 2 件（concepts/nlp-llm, evaluation-validation）
- 2026-07-13 ingest: WKN #205 → 新規 2 件（concepts/image-recognition, nlp-llm）。既掲載シリーズの個別回はスキップ

- 2026-07-12 ingest: WKN #206 → 新規 1 件（concepts/tabular）。既掲載シリーズの個別回と書籍セール告知はスキップ
- 2026-07-12 ingest: WKN #207 → 新規 5 件（solutions.md / events.md / concepts/pytorch, agent-competition, academic-competition）
- 2026-07-12 ingest: WKN #208 → 新規 1 件（solutions.md）。既掲載書籍の URL 変種 1 件はスキップ

- 2026-07-12 ingest: WKN #209 → 新規 3 件（solutions.md / milestones.md / concepts/pytorch）
- 2026-07-12 ingest: WKN #210 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #211 → 新規 5 件（solutions.md ×2、Bengali.AI / Ribonanza の div 新設 / events.md / concepts/evaluation-validation, nlp-llm）。入門まとめの旧版 1 件は新版既掲載のためスキップ

- 2026-07-12 ingest: WKN #212 → 新規 2 件（concepts/nlp-llm, image-recognition）。書籍セールの告知 1 件は時限性のためスキップ
- 2026-07-12 ingest: WKN #213 → 新規 5 件（solutions.md / milestones.md / concepts/time-series, pytorch, nlp-llm）
- 2026-07-12 ingest: WKN #214 → 新規 1 件（concepts/tabular）
- 2026-07-12 ingest: WKN #215 → 新規 5 件（solutions.md ×4 / concepts/recommendation, nlp-llm ×2）。講演ページの URL 変種 1 件はスキップ

- 2026-07-12 ingest: WKN #216 → 新規 4 件（solutions.md / milestones.md / concepts/image-recognition ×2）
- 2026-07-12 ingest: WKN #217 → 新規 5 件（solutions.md ×2、DAIGT の div 新設 / events.md / concepts/experiment-management, image-recognition）
- 2026-07-12 ingest: WKN #218 → 新規 3 件（solutions.md、SenNet+HOA の div 新設 / concepts/image-recognition, academic-competition）

- 2026-07-12 ingest: WKN #219 → 新規 1 件（concepts/competition-hosting）
- 2026-07-12 ingest: WKN #220 → 新規 1 件（concepts/competition-hosting）
- 2026-07-12 ingest: WKN #221 → 新規 4 件（solutions.md、Solafune 太陽光パネルの div 新設 / concepts/mindset, nlp-llm, tabular）
- 2026-07-12 ingest: WKN #222 → 新規 4 件（milestones.md / events.md / concepts/audio, environment）。GPU 抽選企画の告知 1 件はスキップ

- 2026-07-12 ingest: WKN #223 → 新規 1 件（solutions.md、BirdCLEF 2023 の div 新設）
- 2026-07-12 ingest: WKN #224 → 新規 2 件（concepts/mindset, tabular）
- 2026-07-12 ingest: WKN #225 → 新規 2 件（concepts/tabular ×2）。日本代表募集の告知 1 件はスキップ

- 2026-07-12 ingest: WKN #226 → 新規 3 件（events.md / concepts/experiment-management, image-recognition）
- 2026-07-12 ingest: WKN #227 → 新規 3 件（milestones.md / concepts/audio, nlp-llm）
- 2026-07-12 ingest: WKN #228 → 新規 4 件（solutions.md / events.md / concepts/image-recognition, mindset）

- 2026-07-12 ingest: WKN #229 → 新規 3 件（events.md / concepts/nlp-llm, graph）
- 2026-07-12 ingest: WKN #230 → 新規 1 件（concepts/time-series）。イベント告知は #232 掲載分と重複のためスキップ
- 2026-07-12 ingest: WKN #231 → 新規 3 件（concepts/image-recognition, experiment-management, tabular）
- 2026-07-12 ingest: WKN #232 → 新規 5 件（solutions.md ×2、Optiver の div 新設 / events.md / concepts/nlp-llm, image-recognition）

- 2026-07-12 ingest: WKN #233 → 新規 3 件（concepts/ai-agent, environment, nlp-llm）
- 2026-07-12 ingest: WKN #234 → 新規 4 件（solutions.md / concepts/time-series, image-recognition, academic-competition）
- 2026-07-12 ingest: WKN #235 → 新規 0 件（2 件とも既掲載）

- 2026-07-12 ingest: WKN #236 → 新規 3 件（solutions.md、IMC2024 の div 新設 / concepts/pytorch ×2）。イベント URL 変種 1 件はスキップ
- 2026-07-12 ingest: WKN #237 → 新規 3 件（solutions.md ×2、Home Credit 2・DS Dojo #1 の div 新設 / service.md「GitHub Actions」新設）
- 2026-07-12 ingest: WKN #238 → 新規 3 件（milestones.md / concepts/nlp-llm, tabular）

- 2026-07-12 ingest: WKN #239 → 新規 6 件（solutions.md ×2、LLM Prompt Recovery の div 新設 / concepts/recommendation, competition-hosting, nlp-llm, time-series）
- 2026-07-12 ingest: WKN #240 → 新規 0 件（4 件すべて既掲載）
- 2026-07-12 ingest: WKN #241 → 新規 3 件（events.md / concepts/mindset, experiment-management）
- 2026-07-12 ingest: WKN #242 → 新規 3 件（milestones.md / events.md / concepts/time-series）

- 2026-07-12 ingest: WKN #243 → 新規 5 件（solutions.md ×4、HMS / USPTO / 睡眠 / Machine Unlearning の div 新設 / quickstart.md）
- 2026-07-12 ingest: WKN #244 → 新規 2 件（solutions.md、LMSYS の div 新設 / concepts/mindset）

- 2026-07-12 ingest: WKN #245 → 新規 0 件（3 件すべて既掲載）
- 2026-07-12 ingest: WKN #246 → 新規 1 件（solutions.md）
- 2026-07-12 ingest: WKN #247 → 新規 2 件（solutions.md / events.md）
- 2026-07-12 ingest: WKN #248 → 新規 4 件（milestones.md / solutions.md / concepts/image-recognition）。YouTube プレイリストの URL 変種 1 件はスキップ

- 2026-07-12 ingest: WKN #249 → 新規 3 件（solutions.md ×3）
- 2026-07-12 ingest: WKN #250 → 新規 0 件（2 件とも既掲載）
- 2026-07-12 ingest: WKN #251 → 新規 2 件（solutions.md、ISIC 2024 の div 新設 / concepts/nlp-llm）
- 2026-07-12 ingest: WKN #252 → 新規 4 件（events.md ×2 / concepts/image-recognition, mindset）。ho.lc の URL 変種 1 件は既掲載のためスキップ

- 2026-07-12 ingest: WKN #253 → 新規 5 件（solutions.md ×2 / concepts/ai-agent, mindset ×2）
- 2026-07-12 ingest: WKN #254 → 新規 5 件（solutions.md ×4、atmaCup #17 の div 新設 / concepts/environment）
- 2026-07-12 ingest: WKN #255 → 新規 1 件（events.md）
- 2026-07-12 ingest: WKN #256 → 新規 3 件（solutions.md ×3）
- 2026-07-12 ingest: WKN #257 → 新規 2 件（concepts/evaluation-validation, nlp-llm）
- 2026-07-12 ingest: WKN #258 → 新規 3 件（concepts/tabular, nlp-llm, image-recognition）
- 2026-07-12 ingest: WKN #259 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #260 → 新規 2 件（solutions.md / events.md）。開催中コンペの告知 1 件はスキップ
- 2026-07-12 ingest: WKN #261 → 新規 3 件（concepts/image-recognition, academic-competition ×2）。運営メンバー募集の告知 1 件はスキップ
- 2026-07-12 ingest: WKN #262 → 新規 2 件（solutions.md / concepts/image-recognition）

- 2026-07-12 ingest: WKN #263 → 新規 3 件（milestones.md ×2 / concepts/image-recognition）
- 2026-07-12 ingest: WKN #264 → 新規 1 件（milestones.md）。終了済みコンペの告知 1 件はスキップ
- 2026-07-12 ingest: WKN #265 → 新規 1 件（concepts/tabular）。既掲載書籍の URL 変種 1 件はスキップ
- 2026-07-12 ingest: WKN #266 → 新規 2 件（solutions.md）

- 2026-07-12 ingest: WKN #267 → 新規 2 件（concepts/nlp-llm, graph）
- 2026-07-12 ingest: WKN #268 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #269 → 新規 0 件（3 件すべて既掲載）
- 2026-07-12 ingest: WKN #270 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #271 → 新規 1 件（concepts/evaluation-validation）
- 2026-07-12 ingest: WKN #272 → 新規 1 件（events.md）

- 2026-07-12 ingest: WKN #273 → 新規 1 件（solutions.md）。GPU プレゼント企画の告知 1 件は時限性のためスキップ
- 2026-07-12 ingest: WKN #274 → 新規 1 件（concepts/experiment-management）
- 2026-07-12 ingest: WKN #275 → 新規 2 件（events.md / concepts/experiment-management）
- 2026-07-12 ingest: WKN #276 → 新規 1 件（concepts/experiment-management）。資料が 15 件を超えたため「考え方・体制」「ツール・テンプレート」「コード品質・高速化」の小見出しで整理
- 2026-07-12 ingest: WKN #277 → 新規 1 件（solutions.md）
- 2026-07-12 ingest: WKN #278 → 新規 1 件（concepts/nlp-llm）

- 2026-07-12 ingest: WKN #279 → 新規 0 件（7 件すべて既掲載）
- 2026-07-12 ingest: WKN #280 → 新規 2 件（solutions.md / events.md）
- 2026-07-12 ingest: WKN #281 → 新規 2 件（concepts/evaluation-validation, mindset）
- 2026-07-12 ingest: WKN #282 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #283 → 新規 3 件（concepts/competition-hosting, environment, tabular）
- 2026-07-12 ingest: WKN #284 → 新規 1 件（concepts/tabular）

- 2026-07-12 ingest: WKN #285 → 新規 1 件（concepts/academic-competition）
- 2026-07-12 ingest: WKN #286 → 新規 1 件（milestones.md）
- 2026-07-12 ingest: WKN #287 → 新規 0 件（2 件とも既掲載）
- 2026-07-12 ingest: WKN #288 → 新規 1 件（concepts/image-recognition）。ho.lc の URL 変種 1 件は既掲載のためスキップ
- 2026-07-12 ingest: WKN #289 → 新規 0 件（3 件すべて既掲載）
- 2026-07-12 ingest: WKN #290 → 新規 1 件（concepts/agent-competition）
- 2026-07-12 ingest: WKN #291 → 新規 1 件（concepts/nlp-llm）
- 2026-07-12 ingest: WKN #292 → 新規 8 件（concepts/image-recognition, mindset, experiment-management ×2, nlp-llm, evaluation-validation, tabular, ai-agent）。開催告知 2 件は既掲載イベントと重複のためスキップ
- 2026-07-12 ingest: WKN #293 → 新規 1 件（solutions.md。ho.lc の URL は現行のハイフン形式で掲載）
- 2026-07-12 ingest: WKN #294 → 新規 1 件（concepts/experiment-management）
- 2026-07-12 ingest: WKN #295 → 新規 1 件（events.md）
- 2026-07-12 ingest: WKN #296 → 新規 3 件（events.md / concepts/tabular, image-recognition）
- 2026-07-12 ingest: WKN #297 → 新規 3 件（quickstart.md / concepts/experiment-management, nlp-llm）
- 2026-07-12 ingest: WKN #298 → 新規 7 件（第 4 回関東 Kaggler 会の発表資料: milestones.md / events.md / concepts/image-recognition, experiment-management, nlp-llm, ai-agent, mindset）
- 2026-07-12 ingest: WKN #299 → 新規 1 件（solutions.md）
- 2026-07-12 ingest: WKN #300 → 新規 2 件（events.md / concepts/experiment-management）。既掲載論文の URL 変種 1 件はスキップ
- 2026-07-12 ingest: WKN #301 → 新規 1 件（concepts/pytorch）
- 2026-07-12 ingest: WKN #302 → 新規 1 件（concepts/nlp-llm）

- 2026-07-11 ingest: WKN #303 → 新規 3 件（solutions.md / concepts/academic-competition, image-recognition）
- 2026-07-11 ingest: WKN #304 → 新規 2 件（concepts/audio, nlp-llm）。学生プログラムの募集告知 1 件は時限性のためスキップ
- 2026-07-11 ingest: WKN #305 → 新規 2 件（concepts/nlp-llm ×2）
- 2026-07-11 ingest: WKN #306 → 新規 3 件（events.md「沖縄 Kaggler 会」新設 / concepts/environment, nlp-llm）
- 2026-07-11 ingest: WKN #307 → 新規 0 件（2 件とも既掲載）
- 2026-07-11 ingest: WKN #308 → 新規 2 件（events.md）

- 2026-07-11 restructure: 概念マップページ（docs/concept-map.md）を新設。ページ間の相互リンクを力学レイアウトで可視化（データはビルド時に tools/build_graph_data.py が生成）。共通ナビと README 目次から導線を追加

- 2026-07-11 restructure: 文章規約を CLAUDE.md に新設（日本語の地の文は全角括弧。リンクタイトル・URL・コード・HTML は原文のまま）し、全ページの地の文の半角括弧を全角に一括変換（168 行）

- 2026-07-11 restructure: 目次をトップページ（README.md）に統合し docs/materials.md を廃止。ナビ・quickstart・スキーマ（CLAUDE.md の管理境界: README の「目次」「最近の更新」セクションを LLM 管理に）・スキル・検証ツールの参照を更新

- 2026-07-11 restructure: サイト改善を実施。（1） 全リンク横断のサイト内検索（search.md、ビルド時に search.json 生成） （2） 共通ナビゲーション（_layouts/default.html） （3） materials.md に「最近の更新」 （4） 整合性検査を tools/verify_wiki.py に昇格し CI 化、注釈カバレッジ表示を追加 （5） 月次リンク切れ検査ワークフロー（Issue 起票） （6） nlp-llm・image-recognition の資料を小見出しで整理し、15 件超で小見出し整理の規約を CLAUDE.md に追加

- 2026-07-11 ingest: WKN #309 → 新規 3 件（concepts/nlp-llm, experiment-management, environment）
- 2026-07-11 ingest: WKN #310 → 新規 4 件（events.md / concepts/image-recognition ×2, evaluation-validation）
- 2026-07-11 ingest: WKN #311 → 新規 2 件（events.md / concepts/agent-competition）。既掲載イベントの資料公開告知 1 件はスキップ
- 2026-07-11 ingest: WKN #312 → 新規 4 件（solutions.md / concepts/environment, academic-competition, nlp-llm）
- 2026-07-11 ingest: WKN #313 → 新規 3 件（solutions.md / concepts/time-series, mindset）
- 2026-07-11 ingest: WKN #314 → 新規 5 件（solutions.md / concepts/image-recognition ×2, evaluation-validation, audio）
- 2026-07-11 restructure: 最新動向の調査（mlcontests 年次レポート、Kaggle Game Arena 公式発表）を踏まえ、概念ページ「エージェント対戦コンペ」（agent-competition）を新設。ai-agent を「道具としての活用」に位置づけ直し、evaluation-validation に Kaggle のベンチマーク基盤化、nlp-llm に 2025 年のデコーダ型 LLM への移行・テスト時学習の潮流を追記
- 2026-07-11 ingest: WKN #315 → 新規 1 件（concepts/mindset）。他 4 件は既掲載
- 2026-07-11 ingest: WKN #316 → 新規 3 件（concepts/optimization, image-recognition, tabular）
- 2026-07-11 ingest: WKN #317 → 新規 3 件（events.md / concepts/tabular, nlp-llm）
- 2026-07-11 ingest: WKN #318 → 新規 0 件（3 件すべて既掲載）
- 2026-07-11 ingest: WKN #319 → 新規 0 件（4 件すべて既掲載）
- 2026-07-11 ingest: WKN #320 → 新規 4 件（solutions.md ×3 / concepts/environment, experiment-management）
- 2026-07-11 ingest: WKN #321 → 新規 4 件（solutions.md / events.md / concepts/competition-hosting, experiment-management）
- 2026-07-11 ingest: WKN #322 → 新規 2 件（solutions.md / events.md）
- 2026-07-11 ingest: WKN #323 → 新規 2 件（solutions.md）
- 2026-07-11 ingest: WKN #324 → 新規 7 件（solutions.md ×4 / platform.md / concepts/optimization, academic-competition, competition-hosting）。解法動画公開のニュース 2 件はスキップ
- 2026-07-10 ingest: WKN #343 → 新規 3 件（books.md / events.md / concepts/competition-hosting）。Orbit Wars の結果公開ニュースと SIGNATE NEDO Challenge コンテスト2 の開催告知は時限性・資料なしのためスキップ
- 2026-07-10 ingest: WKN #325 → 新規 5 件（solutions.md / events.md / concepts/mindset, nlp-llm, academic-competition）
- 2026-07-10 ingest: WKN #326 → 新規 2 件（milestones.md）
- 2026-07-10 ingest: WKN #327 → 新規 1 件（solutions.md、concepts/ai-agent にも掲載）
- 2026-07-10 ingest: WKN #328 → 新規 6 件（solutions.md ×2 / events.md / concepts/environment, ai-agent, academic-competition）
- 2026-07-10 ingest: WKN #329 → 新規 4 件（solutions.md ×2 / milestones.md / concepts/time-series）。Nishika のコンペサービス終了を platform.md に反映
- 2026-07-10 ingest: WKN #330 → 新規 2 件（solutions.md / events.md）
- 2026-07-10 ingest: WKN #331 → 新規 3 件（events.md / concepts/ai-agent, academic-competition）
- 2026-07-10 ingest: WKN #332 → 新規 2 件（events.md / concepts/competition-hosting）。開催中コンペの告知 1 件はスキップ
- 2026-07-10 ingest: WKN #333 → 新規 1 件（concepts/ai-agent）。終了済み講座の告知 1 件はスキップ
- 2026-07-10 ingest: WKN #334 → 新規 1 件（solutions.md）。行政事業の告知 1 件は時限性のためスキップ
- 2026-07-10 ingest: WKN #335 → 新規 2 件（events.md / concepts/image-recognition）
- 2026-07-10 ingest: WKN #336 → 新規 3 件（solutions.md / concepts/ai-agent, mindset）
- 2026-07-10 ingest: WKN #337 → 新規 4 件（solutions.md ×2 / concepts/image-recognition, mindset）
- 2026-07-10 ingest: WKN #338 → 新規 2 件（solutions.md / events.md）
- 2026-07-10 ingest: WKN #339 → 新規 3 件（solutions.md「Kaggle 公式」/ concepts/nlp-llm, mindset）
- 2026-07-10 ingest: WKN #340 → 新規 2 件（solutions.md / events.md）。学生コンペの開催告知 1 件は時限性のためスキップ
- 2026-07-10 ingest: WKN #341 → 新規 1 件（concepts/nlp-llm）。ハッカソン支援・コンペ開催の告知 2 件は時限性のためスキップ
- 2026-07-10 ingest: WKN #342 → 新規 8 件（solutions.md / books.md / events.md / quickstart.md / service.md / concepts: competition-hosting, audio, academic-competition, mindset, ai-agent）。TabFM は既掲載のためスキップ

- 2026-07-10 restructure: 概念ページ getting-started を quickstart.md（入門者・初学者向けガイド）に統合し削除（定番資料を「定番資料」セクションとして移設）。Q&A（Query ページの資産化機構）を廃止し、materials.md・CLAUDE.md・query / lint スキルから関連記述を除去

- 2026-07-10 restructure: materials.md の目次を単一の話題分類に統合（「用途別一覧」セクションを解消し、一覧ページ 8 本を「学び方」「情報収集・コミュニティ」「データ種別・タスク」の各見出しに配置）。README 冒頭に Kaggler Ja Wiki と比べた特徴（LLM Wiki 運用、Weekly Kaggle News がソース、PR レビューでの反映）を追記し、サイト案内を目次中心に一本化
- 2026-07-10 restructure: 管理境界を変更し用途別一覧ページ 8 本を LLM 管理に移行（CLAUDE.md）。materials.md を「目次」としてサイト全体の入口に再定義し用途別一覧セクションを追加。README のサイト案内を話題別 Wiki 中心に再構成
- 2026-07-10 lint: 概念ページ改名（入門者向け / 自然言語処理コンペ / 音声コンペ / 数理最適化コンペ / 性能評価と検証）に合わせて materials.md の目次と参照ラベルを同期。CLAUDE.md の data-datatype タクソノミーを solutions.md のフィルタ UI と一致する 9 値に修正。相対リンク・孤立ページ・目次同期・solutions.md 形式・URL 重複の検査はすべて問題なし
- 2026-07-10 restructure: 話題別 Wiki と話題別一覧を統合（1 話題 1 ページ化）。概念ページ 8 本を新設（getting-started / pytorch / graph / recommendation / mindset / environment / academic-competition / competition-hosting）し全リンクを概念ページに集約、materials.md を目次化、wiki/index.md を廃止。Weekly Kaggle News 周年記事は recent.md へ移設
- 2026-07-10 fix: ho.lc の URL 形式変更（アンダースコア→ハイフン）に伴うリンク切れを修正（materials.md / solutions.md / milestones.md / service.md / concepts/code-competition.md / concepts/evaluation-validation.md）
- 2026-07-10 ingest: https://research.google/blog/introducing-tabfm-a-zero-shot-foundation-model-for-tabular-data/ → materials.md（表）、concepts/tabular.md
- 2026-07-10 seed: 概念ページ 10 本（tabular / image-recognition / nlp-llm / time-series / audio / optimization / code-competition / experiment-management / ai-agent / evaluation-validation）と index.md を初期構築
