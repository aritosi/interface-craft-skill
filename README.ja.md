<p align="center">
  <img src="assets/readme-cover.svg" alt="Interface Craft — より使いやすいインターフェースのために" width="100%">
</p>

<p align="center">
  <strong>画面に一貫性を、操作に自然な流れを。</strong><br>
  AI コーディングアシスタントと一緒に、UI・モーション・デザインシステムを改善するためのスキルです。
</p>

<p align="center">
  <a href="#はじめ方">はじめ方</a> &nbsp;·&nbsp; <a href="#できること">できること</a> &nbsp;·&nbsp; <a href="#ツール">ツール</a> &nbsp;·&nbsp; <a href="#ドキュメント">ドキュメント</a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/project-interface--craft-4285F4?style=flat-square" alt="Project: Interface Craft"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.9 or newer"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-0-34A853?style=flat-square" alt="No third-party dependencies"></a>
  <a href="#対応プラットフォーム"><img src="https://img.shields.io/badge/platforms-Web%20%7C%20Mobile%20%7C%20Desktop-5F6368?style=flat-square" alt="Web, mobile and desktop"></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <strong>日本語</strong>
</p>

---

## 使い心地は、細部から生まれる

押したときに反応するボタン、途切れのない画面遷移、ダークモードでも読みやすい文字。こうした細部が、プロダクトの使い心地をつくります。

**Interface Craft** は、既存の画面を改善するためのガイドとローカルツールを AI コーディングアシスタントに提供します。見た目や操作を整え、重複したスタイルをまとめ、プロジェクトに合った実装方法を選ぶのに役立ちます。

Web・デスクトップアプリのほか、iOS・Android・Flutter のプロジェクトに使えます。自然な言葉で依頼することも、Python ツールを単独で使うこともできます。

<p align="center">
  <img src="assets/readme-journey.svg" alt="プロジェクトを理解し、細部を整え、実際の画面で確かめる" width="100%">
</p>

## はじめ方

### 1. スキルをインストールする

リポジトリをクローンし、アシスタントが使う skills ディレクトリにリンクします。以下は `~/.agents/skills` を使う例です。

```bash
git clone https://github.com/aritosi/interface-craft-skill.git
cd interface-craft-skill
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/ui-engineering
```

別のディレクトリを使うアシスタントでは、最後のコマンドのリンク先を変更してください。たとえば Claude Code では `~/.claude/skills/ui-engineering` を使えます。先に親ディレクトリが存在することを確認し、新しいセッションを開いてください。プロジェクト名は Interface Craft ですが、スキル名は `ui-engineering` のままです。

> [!TIP]
> 同じ名前のディレクトリやリンクがすでにある場合は、置き換える前に内容を確認してください。

### 2. 改善したいことを伝える

プロジェクトで skills 対応のコーディングアシスタントを開き、依頼を伝えます。たとえば：

> Interface Craft（ui-engineering）を使って、このページのレイアウトと情報の見せ方を改善してください。既存の機能と全体の雰囲気は保ってください。

具体的な問題から始めることもできます。

- 「画面切り替えをもっと自然にしてください」
- 「色、角丸、余白をプロジェクト全体で統一してください」
- 「ダークモードで文字が読みにくい場所を直してください」
- 「まずはこのページの改善案を出してください」

アシスタントは既存のコードやデザインを踏まえて作業します。全体のデザイン方針、ナビゲーション、依存関係を変更する場合は、先に案を提示するよう定めています。

### 3. 実際の画面で確かめる

プロジェクトを起動し、レイアウトや操作、動きがどう変わったか確認します。変更したファイル、確認方法、残っている課題をアシスタントに尋ねることもできます。

## できること

| | 機能 | 使いどころ |
|---|---|---|
| ◇ | **既存画面の改善** | レイアウトや情報の優先順位、部品の細部を整えます。 |
| ↗ | **モーションと画面遷移** | 画面切り替え、カードの展開、リスト、ジェスチャーを改善します。 |
| ◈ | **スタイルの整理** | 色、余白、角丸、アニメーションの設定をまとめます。 |
| ◐ | **さまざまな利用場面への対応** | ダークモード、キーボード操作、コントラスト、視差効果を減らす設定を確認します。 |
| ⌘ | **参考資料を探す** | 目的やプラットフォームに合ったデザイン資料や公式ガイドを探します。 |

### 既存プロジェクトのために

このスキルは、すでにある画面の改善を主な目的としています。プロジェクトのコンポーネント、テーマ、機能を踏まえて作業します。新しいページのビジュアルを一から検討するときは `frontend-design` との併用もできます。

## ツール

5 つのツールは Python 3.9 以降で動作し、外部の Python パッケージは不要です。アシスタントに任せるほか、自分で実行することもできます。

以下のコマンドは **interface-craft-skill のリポジトリディレクトリ**で実行してください。プロジェクトのパスは実際の場所に置き換えます。

| ツール | 用途 | 実行例 |
|---|---|---|
| [`audit_ui.py`](scripts/audit_ui.py) | スタイル、動き、アクセシビリティに関するコードを確認 | `python3 scripts/audit_ui.py /path/to/project` |
| [`check_contrast.py`](scripts/check_contrast.py) | 文字と背景のコントラストを確認 | `python3 scripts/check_contrast.py "#111111:#ffffff"` |
| [`motion_tool.py`](scripts/motion_tool.py) | モーションの設定を生成・確認 | `python3 scripts/motion_tool.py tokens` |
| [`design_resources.py`](scripts/design_resources.py) | 目的やプラットフォームに合う参考資料を検索 | `python3 scripts/design_resources.py --task page-transition --platform web` |
| [`init_design_docs.py`](scripts/init_design_docs.py) | プロジェクト用のデザイン文書を作成 | `python3 scripts/init_design_docs.py --project /path/to/project --stack react` |

ツールの結果や参考値は、プロジェクトの状況と実際の画面を見ながら判断してください。各ツールの詳細は `--help` で確認できます。

<details>
<summary><strong>その他の実行例</strong></summary>

```bash
# コントラストが不足する色の代替案を表示
python3 scripts/check_contrast.py "#6b7280:#ffffff" --suggest

# Web の画面遷移に関する参考資料を探す
python3 scripts/design_resources.py --task page-transition --platform web --limit 5

# ファイルを書き込まずに作成予定の文書を確認
python3 scripts/init_design_docs.py --project /path/to/project --dry-run
```

`init_design_docs.py` は通常、既存ファイルを上書きしません。置き換えたい場合にのみ `--force` を使ってください。

</details>

## 対応プラットフォーム

| プラットフォーム | 対応する内容 |
|---|---|
| Web / React / Vue / Svelte | 画面遷移、リストの動き、コンポーネントの状態 |
| iOS / SwiftUI / UIKit | ネイティブの画面遷移、ジェスチャー、アニメーション |
| Android / Compose | 共有要素、リストの動き、戻るジェスチャー |
| Flutter | 画面遷移、共有要素、リストの動き |
| Electron / Tauri | Web UI の実装とデスクトップウィンドウの操作 |

API や実装上の注意点は [プラットフォームガイド](references/platforms.md) を参照してください。コードのチェックは Swift・Kotlin・Dart の一部にも対応していますが、範囲はルールごとに異なります。

## ドキュメント

| ガイド | 内容 |
|---|---|
| [スキルガイド](SKILL.md) | アシスタント向けの作業ガイドとツールの説明 |
| [デザインシステム](references/design-system.md) | 色、余白、コンポーネントの状態、テーマ |
| [モーション](references/motion.md) | 画面遷移、ジェスチャー、タイミング、性能 |
| [プラットフォーム](references/platforms.md) | 各プラットフォームの実装方法と注意点 |
| [画面のチェック](references/audit.md) | 既存画面を確認するためのチェックリスト |
| [デザイン資料](data/design_resources.json) | 目的やプラットフォーム別の参考資料 |

ガイド本文は現在、中国語で記載されています。

## よくある質問

<details>
<summary><strong>コードを書けなくても使えますか？</strong></summary>

はい。インストール後は、コーディングアシスタントに自然な言葉で依頼できます。コマンドはツールを自分で実行したい人向けです。

</details>

<details>
<summary><strong>既存の機能は変更されますか？</strong></summary>

スキルは、既存の機能・業務ロジック・データ構造を保ち、可能な限りプロジェクトのコンポーネントやテーマを使うよう指示します。作業後は、実際の画面で主要な操作を確認してください。

</details>

<details>
<summary><strong>コードはアップロードされますか？</strong></summary>

付属の Python スクリプトはローカルでファイルを処理し、ネットワーク接続を必要としません。資料集の外部リンクは必要に応じて開けます。

</details>

<details>
<summary><strong>アンインストールするには？</strong></summary>

インストール時に作成した `ui-engineering` のシンボリックリンクを削除してください。生成したプロジェクト文書が不要なら、それらも削除できます。コードの変更はバージョン管理やバックアップから戻してください。

</details>

---

<p align="center">
  <a href="https://x.com/arito_si"><img src="https://img.shields.io/badge/X-%40arito__si-0B1220?style=flat-square&amp;logo=x&amp;logoColor=white" height="26" alt="X / Twitter: @arito_si"></a>
</p>

<p align="center">
  <sub>Built for agents, reviewed by humans. · <a href="https://x.com/arito_si">@arito_si</a> · 2026</sub>
</p>
