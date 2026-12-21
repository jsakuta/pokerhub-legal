# pokerhub-legal

POKERHUB の法務ページ（プライバシーポリシー・利用規約・サポート。日英）。GitHub Actions で Jekyll を組み、`https://jsakuta.github.io/pokerhub-legal/` に公開している。

- 作業の前に、4アプリ共通の決まり `~/.agents/shared/personal-apps.md` を読む（置くページと URL・章の並び・問い合わせ・個人情報）
- 日本語は `privacy.md`・`terms.md`・`support.md`、英語は `en/` の下に同じ名前で置く。入口は `/`（日本語）と `/en/`（英語）。古い URL（`/ja/`・`/ja/terms/`・`/en/terms/`）は `jekyll-redirect-from` の `redirect_from` で転送している。App Store の版がすべて新しい URL になるまで消さない
- 問い合わせのリンクは、1ページに1か所だけ置く。宛先は「POKERHUB お問い合わせ」の Google フォーム（日英兼用）で、メールアドレスは書かない
- このリポジトリは公開なので、氏名・メールアドレス・住所を、ページにもコミットにも入れない
- 文書を変えたら `CHANGELOG.md` に日付と変更点を足す
