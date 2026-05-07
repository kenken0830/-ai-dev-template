# risk-check

## Purpose
変更リスクを定量/定性で判定し、必要なら人間承認へ昇格する。

## Checklist
- `scripts/ai/risk_gate.py` 実行
- risk_level と根拠を記録
- high-riskならマージ禁止ではなく承認フローへ昇格
