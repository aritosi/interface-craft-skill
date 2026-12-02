<p align="center">
  <img src="assets/banner.svg" alt="UI Engineering — design systems, motion continuity, cross-platform implementation" width="100%">
</p>

<p align="center">
  <strong>すべての UI 変更を、計測でき・再現でき・巻き戻せるものに。</strong><br>
  <sub>フロントエンド / アプリ / ソフトウェア開発のための、AI エージェント向け設計エンジニアリング skill。</sub>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/skill-ui--engineering-5B8CFF?style=flat-square" alt="skill"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="python"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-3ED6C4?style=flat-square" alt="zero dependencies"></a>
  <a href="#クロスプラットフォーム実装"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20iOS%20%7C%20Android%20%7C%20Desktop-8A94A6?style=flat-square" alt="platforms"></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <strong>日本語</strong>
</p>

---

> **ひとことで**：「UI を良くする」を **監査 → 調査 → 実装 → 検証** の再現可能なループに変えます。スクリプトで測れるものはスクリプトに、プロダクト文脈が要る判断はモデルに。

| はじめに | さらに詳しく |
|---|---|
| [概要](#概要) · [なぜ必要か](#なぜ必要か) · [ワークフロー](#ワークフロー) | [スクリプトリファレンス](#スクリプトリファレンス) · [モーションパラメータ](#モーションパラメータ) · [クロスプラットフォーム](#クロスプラットフォーム実装) |
| [インストール](#インストール) · [クイックスタート](#クイックスタート) | [リソースライブラリ](#デザインリソースライブラリ) · [できないこと](#できないこと) · [FAQ](#faq) |

## 概要

`ui-engineering` は、エージェントの skills ディレクトリにそのまま置ける工程規範とツール群です。新しいデザイン言語を作るわけでも、美意識を代行するわけでもありません。やることは 3 つです。

1. **現状を測る** — デザインシステムの揺れ、モーションのアンチパターン、描画コスト、アクセシビリティの穴を、ファイルと行番号付きで洗い出します。
2. **変更を縛る** — 業務ロジックと既存コンポーネント体系を保持し、まずトークンを収束させ、1 項目ずつ実画面で検証します。
3. **記録を残す** — 設計判断・参照元・検証証跡をプロジェクト文書に残し、同じ議論と回帰を防ぎます。

対象は **Web アプリ、SaaS、デスクトップ、iOS / Android / Flutter** の UI 改善、モーション実装、インタラクション監査、デザインシステム保守です。

| やること | やらないこと |
|---|---|
| 画面の跳び・ちらつき・カクつき・重なりの不具合を監査 | 確認なしに UI フレームワークを交換・依存追加 |
| 色・余白・角丸・レイヤー・モーションのトークンを整備 | 見た目のために業務ロジックやデータ構造を変える |
| 共有要素・リスト並べ替え・オーバーレイ・ジェスチャーの実装案を提示 | 他製品のブランド資産やデザイン全体をコピー |
| コントラスト・再生時間の範囲・トークン参照を検証 | 美的判断や実機検証をスクリプトで代替 |
| タスクごとに少数の良質な参考を引く | 100 件超のリソースを丸ごとコンテキストへ投入 |

## なぜ必要か

UI の問題は「部品が足りない」ことではなく、たいてい 3 つが同時に崩れています。

- **空間の不連続** — 要素がいったん消えて再び現れ、戻ると位置が飛び、展開したカードがレイヤーを突き抜ける。
- **パラメータの散在** — 各コンポーネントが `200ms`、`#8b5cf6`、`border-radius: 7px` を直書きし、テーマ変更が漏れる。
- **感覚での受け入れ** — 開発機で一度触っただけで、連打・ジェスチャー中断・ダークモード・視差効果の低減を試していない。

スクリプトは「何箇所・どこで・どれだけ外れているか」を返せます。モデルは「どれを直すか・何に変えるか・リスクは何か」を判断します。この skill は両者を分け、記憶から監査結果を捏造しないようにします。

> [!NOTE]
> スクリプトはすべて決定的かつローカルです。ネットワーク・アップロード・サードパーティ依存はありません。監査結果は事実の一覧であり、最終案ではありません。

## ワークフロー

<p align="center">
  <img src="assets/workflow.svg" alt="Workflow: audit, research, implement, verify" width="100%">
</p>

| 段階 | 入力 | 成果物 | 終了条件 |
|---|---|---|---|
| **01<br>監&#8288;査** | コード、`DESIGN.md`、既存トークン | 最大 10 件の優先改善項目：位置・原因・案・コスト・リスク | 再現できる問題リスト |
| **02<br>調&#8288;査** | 問題の種類、プラットフォーム | 2〜4 の参照元、3〜5 の実製品、適合案 | 現行スタックに落とせる案 |
| **03<br>実&#8288;装** | 承認済みの案 | トークン収束と 1 項目ずつの変更・検証 | 各項目が視覚・操作チェックを通過 |
| **04<br>検&#8288;証** | 実動作環境 | 受け入れチェック、証跡、残課題 | 機能・モーション・代替動作・回帰がすべて通過 |

全段階の共通ルール：**目的のない全ページ走査をしない、全体の視覚方向を確認前に変えない、「次の一手」を自動実行しない。**

## インストール

リポジトリ自体が skill ディレクトリです。クローンして、エージェントの skills ルートにリンクします（ここでは `~/.agents/skills` と `~/.claude/skills`。他のエージェントは対応するパスへ）：

```bash
git clone https://github.com/aritosi/ui-engineering.git
cd ui-engineering

mkdir -p ~/.agents/skills
ln -sfn "$PWD" ~/.agents/skills/ui-engineering
ln -sfn "$PWD" ~/.claude/skills/ui-engineering
```

新しいセッションを開くと、`ui-engineering` という名前で利用できます。

```text
ui-engineering/
├── SKILL.md                     # 入口：制約、フロー、パラメータ、スクリプト
├── references/
│   ├── design-system.md         # トークン階層、スケール、ダークモード、a11y
│   ├── motion.md                # 空間の連続性、コンテンツ遷移、ジェスチャー、性能
│   ├── platforms.md             # プラットフォーム別 API と落とし穴
│   └── audit.md                 # 監査観点、提案フォーマット、受け入れ項目
├── scripts/                     # 依存ゼロのスクリプト 5 本
├── data/design_resources.json   # 116 件の参照先 × 28 タスク
├── assets/                      # 文書テンプレートと画像
└── README*.md
```

## クイックスタート

```bash
# 1. プロジェクトを走査し、重大度順に問題を出す
python scripts/audit_ui.py . --fail-on high

# 2. テキストと背景のコントラストを検証
python scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# 3. 統一されたモーショントークンを生成
python scripts/motion_tool.py tokens > src/tokens.css
```

エージェントにはこう伝えます。

```text
このページの遷移とスクロール性能を監査して。まず10項目以内の改善案を出して、コードはまだ変えないで。
カード展開を共有要素トランジションにして。既存のコンポーネント体系は維持して。
このダークテーマは本文のコントラストが足りない。WCAG AA に合わせて配色を整理して。
```

> [!TIP]
> コードを触る前に、エージェントへ `SKILL.md` とプロジェクトの `DESIGN.md` を読ませてください。`DESIGN.md` が無ければ `init_design_docs.py` で生成してから埋めます。

## スクリプトリファレンス

### 1. UI 監査 — `audit_ui.py`

デザインシステムの揺れ、モーションのアンチパターン、描画コスト、a11y の穴を一度に走査します。

```bash
python scripts/audit_ui.py . --fail-on high
python scripts/audit_ui.py src --json > audit.json
python scripts/audit_ui.py . --include 'src/**/*.css' --exclude '**/*.test.tsx'
```

| 引数 | 説明 |
|---|---|
| `paths...` | ファイルまたはディレクトリ。既定は `.` |
| `--json` | 構造化出力（`rule / severity / title / fix / count / occurrences`） |
| `--include GLOB` | 一致するファイルのみ対象。複数指定可 |
| `--exclude GLOB` | 一致するファイルを除外。複数指定可 |
| `--fail-on high\|medium\|low` | 指定以上の指摘があれば終了コード 1（CI 向け） |

検出項目：

| 分類 | 内容 |
|---|---|
| モーション | レイアウト特性の遷移、`transition: all`、影・フィルタの遷移、600ms 超、無限アニメーション |
| デザインシステム | ハードコード色、未定義 CSS 変数、角丸・余白・z-index の散在、`!important`、Tailwind 任意値 |
| 描画コスト | `backdrop-filter` / `blur`、常時 `will-change`、大きな z-index |
| アクセシビリティ | `prefers-reduced-motion` 不在、`:focus-visible` 不在、`:focus` のみ |
| 構造 | インラインスタイル、曲線未指定の Swift `withAnimation` |

出力例：

```text
# UI audit
35 ファイルを走査 | high 2 / medium 4 / low 4

| sev    | rule                    | count | 説明                                 |
|--------|-------------------------|-------|--------------------------------------|
| high   | transition-layout       | 2     | レイアウト特性の遷移                 |
| high   | missing-reduced-motion  | 1     | 視差効果の低減に対応していない       |
| medium | duration-slow           | 21    | 600ms 超の再生時間が 21 箇所         |
```

### 2. コントラスト検証 — `check_contrast.py`

WCAG 2 のコントラスト計算。アルファ合成と合格色の提案に対応します。

```bash
python scripts/check_contrast.py "#111111:#ffffff"
python scripts/check_contrast.py --pair "#6b7280:#ffffff" --pair "#3b82f6:#0b1220" --suggest
python scripts/check_contrast.py --palette src/tokens.css --on "#ffffff" --include-name text
```

| 引数 | 説明 |
|---|---|
| `FG BG` または `FG:BG` | 位置引数で 1 組 |
| `--pair FG:BG` | 追加の組。複数指定可 |
| `--palette FILE` | JSON / CSS の色トークンを一括検証 |
| `--on BG` | `--palette` の背景。複数指定可 |
| `--include-name / --exclude-name` | トークン名で絞り込み |
| `--level aa\|aaa\|ui` | しきい値 4.5 / 7 / 3 |
| `--suggest` | 不合格時に同色相で合格する色を提案 |
| `--json` / `--no-fail` | 構造化出力 / 常に終了コード 0 |

入力：`#rgb`、`#rgba`、`#rrggbb`、`#rrggbbaa`、`rgb()`、`rgba()`、`hsl()`、`hsla()`、主要な名前付き色。

### 3. モーション — `motion_tool.py`

```bash
# 再生時間・イージング・スタッガーのトークンを生成（CSS / JSON）
python scripts/motion_tool.py tokens
python scripts/motion_tool.py tokens --format json --prefix motion-

# バネ定数からオーバーシュートと整定時間を算出し、各プラットフォームのコードを出力
python scripts/motion_tool.py spring --preset snappy --format css
python scripts/motion_tool.py spring --stiffness 400 --damping 22 --format swift

# トークンが参考範囲に収まっているか検証
python scripts/motion_tool.py check --tokens src/tokens.css
```

- プリセット：`snappy`、`gentle`、`playful`、`bouncy`
- 出力形式：`css`（サンプリングした `linear()`）、`js`（Motion）、`swift`（SwiftUI）、`compose`、`flutter`
- `check` は変数名から種類を推定し、範囲外の時間と重複イージングを報告します

実際の出力（`snappy`）：

```text
zeta (damping ratio) : 0.783
omega_n              : 22.36 rad/s
overshoot            : 1.9%
settle 2%            : 224ms
suggested duration   : 224ms
```

### 4. 参照検索 — `design_resources.py`

116 件のライブラリをタスク・プラットフォーム・キーワードで切り出します。

```bash
python scripts/design_resources.py --task page-transition --platform web
python scripts/design_resources.py --task icons --limit 5
python scripts/design_resources.py --search shadcn
python scripts/design_resources.py --list-tasks
python scripts/design_resources.py --agent-only --task prompts
```

中国語の別名（`转场`、`配色`、`AI 味`、`iOS`、`深色` など）にも対応。`--category` で絞り込み、`--json` で出力できます。

### 5. 文書の雛形 — `init_design_docs.py`

```bash
python scripts/init_design_docs.py --project . --stack react
python scripts/init_design_docs.py --project . --stack swiftui --platform ios
python scripts/init_design_docs.py --project . --dry-run
```

`DESIGN.md`、`docs/motion-guidelines.md`、`docs/design-resources.md`、`docs/design-decisions.md` を生成します。`AGENTS.md` は存在しない場合のみ作成。既存ファイルは `--force` なしでは上書きしません。

## モーションパラメータ

グローバルに 1 セット。コンポーネントはトークンを参照し、直書きしません。

| 種類 | 時間 | 種類 | 時間 |
|---|---|---|---|
| タップのフィードバック | 80–150ms | メニュー / モーダル / ドロワー | 250–400ms |
| フェード | 120–200ms | 画面遷移 | 300–450ms |
| 局所状態の切替 | 150–250ms | 共有要素の展開 | 400–600ms |
| リスト並べ替え | 200–350ms | リストのスタッガー | 20–40ms |
| タブ切替 | 200–350ms | | |

- 展開 / 収納：`cubic-bezier(.32, .72, 0, 1)`。プラットフォーム標準のバネを優先。
- コンテンツ：古い内容は移動の 25%〜35% で退場、新しい内容は 45%〜55% 以降に入場。
- デスクトップはモバイルの 60%〜80%。ウィンドウリサイズやブレークポイント切替には遷移を付けない。

> [!WARNING]
> `transition: all` と、`width / height / top / left / margin` の遷移は禁止です。レイアウト再計算を誘発し、モバイルでは即座にフレーム落ちします。

## クロスプラットフォーム実装

| プラットフォーム | 第一候補 | 補足 |
|---|---|---|
| Web | View Transitions API、FLIP | 非対応時は FLIP。`transform` / `opacity` のみ動かす |
| React | Motion：`layout`、`layoutId`、`AnimatePresence` | リスト key を安定させる。`useReducedMotion()` |
| Vue | `<Transition>`、`<TransitionGroup>` + `move` | key を安定させる。`mode="out-in"` は直列化に注意 |
| Svelte | `flip`、`crossfade` | アニメーション key と要素の同一性を一致させる |
| SwiftUI | `matchedGeometryEffect`、`.navigationTransition(.zoom(...))` | iOS 18+。Reduce Motion を尊重 |
| UIKit | `UIViewPropertyAnimator` + `UIPercentDrivenInteractiveTransition` | ジェスチャー駆動。システムの戻る操作は維持 |
| Android | `SharedTransitionLayout`、`Modifier.animateItem()` | Predictive Back に対応 |
| Flutter | `Hero`、`OpenContainer`、`AnimatedList` | tag は全体で一意。`MediaQuery.disableAnimations` |
| Electron / Tauri | Web の手法 + 実行環境ごとの代替 | ドラッグ領域、枠なしウィンドウ、WebView の版に注意 |

詳しい API と落とし穴、ジェスチャー中断の扱いは [`references/platforms.md`](references/platforms.md) にあります。

## デザインリソースライブラリ

| 分類 | 件数 | 代表例 |
|---|---|---|
| 実製品とフロー | 17 | Mobbin、Page Flows、Refero、60fps |
| ビジュアルと創意 | 17 | Awwwards、Recent、Land-book、Minimal Gallery |
| モーションと操作部品 | 14 | Motion Primitives、Magic UI、React Bits、Kinetics |
| アイコン / 配色 / 書体 | 13 | Iconify、Radix Colors、Coolors、Typewolf |
| エージェント向けプロンプト | 11 | 21st.dev、Kage、DESIGNmd、Refero Styles |
| 基本コンポーネント | 8 | shadcn/ui、Base UI、Radix UI、HeroUI |
| アニメーションエンジン | 8 | Motion、GSAP、Rive、Lottie |
| ページブロック | 6 | Tailark、shadcnblocks、blocks.so |
| 公式ガイドライン | 5 | Apple HIG、Material 3、Fluent 2 |
| UX | 3 | Laws of UX、Checklist Design、Growth.design |

使い方：

- 1 つの問題につき 2〜4 の参照元、3〜5 の実製品だけを見る。
- 公式ドキュメント、`llms.txt`、`DESIGN.md`、コピー可能なソースを優先。
- 原理とパラメータを抽出し、ブランド資産はコピーしない。閲覧できない場合はその事実を書き、API を捏造しない。
- 採用・不採用は `docs/design-decisions.md` に記録する。

## できないこと

以下は意図的に**スクリプト化していません**。プロダクト文脈を持つモデルの判断が必要です。

- 美的方向、視覚階層、ブランドの性格、「テンプレート的な AI デザインかどうか」。
- 参考事例の取捨選択と、製品への適合度。
- 遷移が自然か、ジェスチャーの手触り、モーションの最終的なリズム。
- 依存追加の是非、リファクタのリスク、優先順位の決定。
- 実機での見た目とフレームレートの確認（スクリプトは計測値のみ提供）。

スクリプトは事実を出します。結論には根拠を明記します。

## プロジェクト文書

skill は導入先プロジェクトに最小限の文書セットを維持します。

| ファイル | 役割 |
|---|---|
| `AGENTS.md` | エージェントの入口と作業ルール |
| `DESIGN.md` | 視覚システム：トークン、コンポーネント、状態、禁止事項 |
| `docs/motion-guidelines.md` | モーションの値、実装マップ、受け入れ項目 |
| `docs/design-resources.md` | リソースライブラリのスナップショット（再生成可） |
| `docs/design-decisions.md` | 採用 / 不採用の事例と理由 |

## FAQ

<details>
<summary><strong><code>frontend-design</code> などの skill との違いは？</strong></summary>
<br>
<code>frontend-design</code> は新しいページの視覚方向を作り、差別化された美意識を重視します。<code>ui-engineering</code> は既存プロジェクトの改善：監査、収束、実装、検証です。新規ページの純粋な見た目は前者、既存 UI の改修・モーション・一貫性は後者を使います。
</details>

<details>
<summary><strong>業務ロジックは変更されますか？</strong></summary>
<br>
いいえ。機能・業務ロジック・データ構造の保持がハード制約です。視覚・操作・性能に関わるコードだけを扱い、全体の視覚方向・ナビゲーション・新しい依存の変更前には必ず案を提示します。
</details>

<details>
<summary><strong>Node、ブラウザ、Playwright は必要ですか？</strong></summary>
<br>
不要です。5 本のスクリプトは Python 3.9+ の標準ライブラリのみで動作します。視覚的な受け入れは、実際の実行環境でエージェントが行います。
</details>

<details>
<summary><strong>ネイティブアプリでも使えますか？</strong></summary>
<br>
はい。監査は Swift / Kotlin / Dart の一部パターン（アニメーション時間、<code>withAnimation</code> など）を走査し、プラットフォーム固有の注意点は <code>references/platforms.md</code> にあります。<code>motion_tool.py spring</code> は SwiftUI・Compose・Flutter のコードを直接出力します。
</details>

<details>
<summary><strong>ネットワーク通信やコード送信はありますか？</strong></summary>
<br>
ありません。すべてローカルで完結し、リクエスト・テレメトリ・サードパーティ依存はゼロです。リソースライブラリはローカル JSON で、リンクを開くかどうかは利用者が決めます。
</details>

<details>
<summary><strong>アンインストールや巻き戻しは？</strong></summary>
<br>
skills ディレクトリのシンボリックリンクを削除します。プロジェクト側は文書ファイルを追加するだけなので、削除すれば元に戻ります。
</details>

## 動作環境と安全性

- Python 3.9+、サードパーティ依存なし。macOS / Linux / Windows で動作。
- すべてのスクリプトは `--help` で全引数を説明します。
- プロジェクトのコードを実行せず、ファイルも変更しません（`init_design_docs.py` を除く。既定では上書きしません）。
- サードパーティのデザインリソース・フォント・アイコン・コードは、それぞれのライセンスに従ってください。

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&logo=x&logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
