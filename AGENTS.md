# AGENTS.md

## Scope
このrepoはアプリ本体ではなく、AI開発運用テンプレートを提供する。

## Skills
Codexは以下のskillを使える前提で動くこと。
- `.agents/skills/ai-feature/SKILL.md`
- `.agents/skills/ai-review/SKILL.md`
- `.agents/skills/risk-check/SKILL.md`

## Codex Agent Definitions
Codex custom agentsは `.codex/agents/*.toml` を主ファイルとして使用する。

## 必須チェック
- CI（lint/typecheck/test）
- risk gate実行結果をPRに記載
- high-riskは人間承認へ昇格
