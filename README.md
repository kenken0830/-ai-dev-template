# AI Development Template Repository

このリポジトリは、アプリ本体コードを含まないAI開発テンプレートです。

## 含まれるもの
- Codex / Claude Code / 専門エージェント運用雛形
- CI（lint/typecheck/test）雛形
- Risk Gate（高リスク変更の検出）
- Issue / PR テンプレート
- 開発ドキュメント雛形（PRD/SPEC/DESIGN/TASKS）

## AI Review Workflow（初期は任意）
- `.github/workflows/ai-review.yml` は **placeholder** です。
- 将来の接続先として Codex review / Claude review のhookを置いています。
- Secrets は `OPENAI_API_KEY` と `ANTHROPIC_API_KEY` を前提にし、値は直書きしません。
- 初期は optional check として運用し、安定後に required check へ昇格してください。

## Risk Gate運用
- low / medium risk: 通常CIとして pass（exit 0）。
- high risk + `risk-accepted` なし: fail（exit 2）。
- high risk + `risk-accepted` あり: pass（exit 0）ただし「人間承認済みリスク」として扱う。
- required checkにする場合は、`risk-accepted` ラベル運用を必ず使ってください。
- `risk-accepted` は「安全」ではなく「リスクを理解して承認済み」の意味です。

## Risk Gate仕様（スクリプト）
- `scripts/ai/risk_gate.py` は差分を評価し `risk_level` を出力します。
- high-risk検出時、デフォルトは終了コード `2`。
- ただし `ALLOW_HIGH_RISK=true` または `--allow-high-risk` 指定時は high-riskでも終了コード `0`。
- high-risk時は常に `HIGH RISK DETECTED - human approval required/accepted` 系メッセージを出力します。

## 使い方（最短）
1. このテンプレートから新規Repoを作成
2. CIコマンドを `.github/workflows/ci.yml` に設定
3. `ai-review.yml` を任意チェックとして有効化
4. docsテンプレートでPRD/SPEC/DESIGN/TASKSを作成
5. `scripts/ai/risk_gate.py` の閾値・パターンを調整
6. `.github/CODEOWNERS` のコメントを実オーナーに置換
