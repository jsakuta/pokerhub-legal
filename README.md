# pokerhub-legal

POKERHUB のプライバシーポリシー (法務文書) を GitHub Pages で公開するためのリポジトリです。POKERHUB 本体リポジトリ (private) とは物理的に分離しています (WHYBUY の `whybuy-legal` 先例に揃えた構成)。

## 公開 URL (GitHub Pages 公開後)

- ランディング (言語選択): https://jsakuta.github.io/pokerhub-legal/
- 日本語版 (APPI 準拠): https://jsakuta.github.io/pokerhub-legal/ja/
- 英語版 (GDPR 準拠): https://jsakuta.github.io/pokerhub-legal/en/
- 改訂履歴: https://jsakuta.github.io/pokerhub-legal/CHANGELOG.html

## ファイル構成

```
pokerhub-legal/
├── _config.yml                  # Jekyll 設定 (theme: jekyll-theme-primer)
├── index.html                   # 言語選択ランディング
├── ja/index.md                  # 日本語版プライバシーポリシー (APPI 準拠)
├── en/index.md                  # 英語版プライバシーポリシー (GDPR 準拠)
├── CHANGELOG.md                 # 改訂履歴 (公開対象)
├── assets/styles.css            # スタイル
├── Gemfile                      # Jekyll 依存
├── README.md                    # このファイル (運用者向け、Jekyll ビルドからは除外)
└── .github/workflows/pages.yml  # GitHub Pages 自動デプロイ
```

## ローカルプレビュー (任意)

Ruby 環境がある場合:

```bash
bundle install            # 初回のみ
bundle exec jekyll serve  # → http://127.0.0.1:4000/pokerhub-legal/
```

## 公開手順 (オーナーが手動で実施)

このリポジトリは現時点で **ローカルにファイルが作成されているだけ** です。git init / GitHub への push / GitHub Pages 公開は **まだ行われていません**。公開する際は以下を実施してください。

1. `git init` → `git add -A` → 初回コミット
2. `gh repo create pokerhub-legal --public --source . --remote origin` (または GitHub Web で空リポジトリ作成後 `git remote add`)
3. `git push -u origin main`
4. GitHub リポジトリ Settings → Pages → Source を **GitHub Actions** に設定 (`.github/workflows/pages.yml` が自動デプロイ)
5. 数分後、上記「公開 URL」で表示を確認

## 更新時の運用

- ポリシー本文を更新したら、`ja/index.md` と `en/index.md` を**両方**修正し、情報量を揃える (片方だけ詳しい不均衡を作らない)。
- 各ファイル先頭の Front Matter `last_updated` と本文の「最終更新日 / Last updated」を更新する。
- `CHANGELOG.md` に変更内容を追記する。
- `main` ブランチに push すると GitHub Actions が自動で再デプロイする。

## 重要事項 (法務正確性)

- **データ保存先**: Supabase の本番プロジェクト (`yysenecoasikaejrmsbx`) は **オーストラリア (シドニー、`ap-southeast-2`)** リージョン。事業者 Supabase Inc. は米国法人だが、データの所在地はオーストラリア。日本ユーザーから見て越境転送あり (APPI 第28条該当)。GDPR では豪州に EU adequacy decision がないため SCC を法的根拠とする。
- **認証手段**: アカウント連携は **Apple / Google のみ**。直接メール認証 (magic link 等) は 2026-05-21 に廃止済み。
- **連絡先 / 著作権**: 事業者 `POKERHUB 運営者` (個人開発者。氏名・住所は本人からの請求時に遅滞なく開示)、問い合わせは専用フォーム運用（メール非公開）。
- 利用規約 (terms-of-service) は **2026-06-03 に追加済み** (ja: `/ja/terms/` / en: `/en/terms/`)。本文更新時は `ja/terms.md` と `en/terms.md` を両方修正し情報量を揃える。
- 特定商取引法 (tokushoho) は**含まない** (POKERHUB は完全無料・課金無しで特商法の対象外)。

---

Copyright © 2026 POKERHUB. All rights reserved.
