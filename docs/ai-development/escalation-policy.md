# Escalation Policy

次に該当する場合、人間承認を必須化:
- 認可/認証の変更
- 重大なDBマイグレーション
- 破壊的API変更
- 秘密情報・鍵管理まわりの変更
- リスクレベル high 判定

## high-risk運用
- high-risk変更は AI-only auto-merge 不可。
- high-risk変更は人間が確認し、必要なら `risk-accepted` ラベルを付与する。
- `risk-accepted` は「安全」を意味しない。
- `risk-accepted` は「リスクを理解した上で承認済み」を意味する。
