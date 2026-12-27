# skills

コーディングエージェント向けのスキル（`SKILL.md`）を置くリポジトリです。書式は [mattpocock/skills](https://github.com/mattpocock/skills) に合わせています。

## スキル一覧

| スキル | 内容 |
| --- | --- |
| [safe-restack](skills/safe-restack/SKILL.md) | 親子関係のある複数の PR をリベースしたりコミットをまとめたりするとき、各ブランチのファイル内容が操作前後で一致することを確認する |
| [read-for-task](skills/read-for-task/SKILL.md) | 実装やレビューの前に読む仕様・資料について、最初に開く節と読み終える目安を示し、原文に照らした問題で理解を確かめる。原文を読むのは利用者自身 |
| [grilling](skills/grilling/SKILL.md) | 計画や判断について、利用者に質問を重ねて前提を明らかにする。Codex では質問 UI を優先する |
| [ja-text-communication](skills/ja-text-communication/SKILL.md) | 日本語で文章を書くときの規範（用語の導入、訳語、根拠の示し方、作業報告など）。mathbullet/skills の `ja-text-communication` と同じもの（下の「ライセンスと出典」を参照） |
| [write-a-skill](skills/write-a-skill/SKILL.md) | Codex スキルを作成・更新し、実際の依頼例で動作を確認する |
| [write-issue-description](skills/write-issue-description/SKILL.md) | 目的と対応範囲を整理し、GitHub Issue の本文を書く |
| [write-pr-description](skills/write-pr-description/SKILL.md) | 差分とコミット履歴をもとに PR のタイトルと本文を書く |
| [write-pomo](skills/write-pomo/SKILL.md) | 障害や未遂事例の記録からポストモーテムを書く |
| [my-open-work](skills/my-open-work/SKILL.md) | 自分の PR、レビュー依頼、担当 Issue を確認し、次の作業を選ぶ |
| [implement-and-review](skills/implement-and-review/SKILL.md) | 実装から独立レビュー、Draft PR 作成、セルフレビューまで進める |

## 導入

```sh
npx skills@latest add motxx/skills
```

手作業で入れる場合は、`skills/<スキル名>/` を、プロジェクトの `.claude/skills/` または `~/.claude/skills/` にコピーします。

### Codex で作業前に grilling を使う（任意）

作業依頼のたびに `grilling` を使い、単発の事実確認には直接答えてほしい場合に設定します。`/usr/bin/printf` が使える環境が対象です。

1. Codex で `grilling` を使えるようにします。ユーザー全体に設定する場合は、スキルもグローバルに導入してください。
2. [grilling.toml](hooks/codex/grilling.toml) の内容を `~/.codex/config.toml` に一度だけ追記します。
3. Codex の「Settings → Hooks」または CLI の `/hooks` で、追加した `UserPromptSubmit` の内容を確認して承認します。

## ライセンスと出典

MIT ライセンスです。[mattpocock/skills](https://github.com/mattpocock/skills) と [mathbullet/skills](https://github.com/mathbullet/skills) のライセンスを引き継いでいます。全文は [LICENSE](LICENSE) にあります。

`skills/grilling/` は、mattpocock/skills の `grilling` をもとに、Codex の質問 UI での選択肢の提示と回答待ちの手順を追加しています。原作の著作権は Matt Pocock 氏にあります。取得元と取得時のコミットは [skills/grilling/CREDITS.md](skills/grilling/CREDITS.md) に記載しています。

`skills/ja-text-communication/` は、mathbullet/skills の `ja-text-communication` スキルと同じものを、変更せずに同梱しています。著作権は mathbullet 氏にあります。取得元と取得時のコミットは [skills/ja-text-communication/CREDITS.md](skills/ja-text-communication/CREDITS.md) に記載しています。
