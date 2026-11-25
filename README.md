# skills

コーディングエージェント向けのスキル（`SKILL.md`）を置くリポジトリです。書式は [mattpocock/skills](https://github.com/mattpocock/skills) に合わせています。

## スキル一覧

| スキル | 内容 |
| --- | --- |
| [state-transition-verification](skills/state-transition-verification/SKILL.md) | 並行更新や再試行で業務ルールが破れないか、実装時とレビュー時に Python または TLA+ で有限モデルを全探索する |
| [safe-restack](skills/safe-restack/SKILL.md) | 親子関係のある複数の PR をリベースしたりコミットをまとめたりするとき、各ブランチのファイル内容が操作前後で一致することを確認する |
| [read-for-task](skills/read-for-task/SKILL.md) | 実装やレビューの前に読む仕様・資料について、最初に開く節と読み終える目安を示し、原文に照らした問題で理解を確かめる。原文を読むのは利用者自身 |
| [grilling](skills/grilling/SKILL.md) | 計画や判断について、利用者に質問を重ねて前提を明らかにする。mattpocock/skills の `grilling` と同じもの（下の「ライセンスと出典」を参照） |
| [ja-text-communication](skills/ja-text-communication/SKILL.md) | 日本語で文章を書くときの規範（用語の導入、訳語、根拠の示し方、作業報告など）。mathbullet/skills の `ja-text-communication` と同じもの（下の「ライセンスと出典」を参照） |

## 導入

```sh
npx skills@latest add motxx/skills
```

手作業で入れる場合は、`skills/<スキル名>/` を、プロジェクトの `.claude/skills/` または `~/.claude/skills/` にコピーします。

## 前提

- `state-transition-verification` は単独で使えます。仕様にない前提を質問するとき、導入済みなら `grilling` を使います。
- Python の全探索には Python 3 が必要です。TLA+ を使う場合は Java と `tla2tools.jar` が必要です。

## ライセンスと出典

MIT ライセンスです。[mattpocock/skills](https://github.com/mattpocock/skills) と [mathbullet/skills](https://github.com/mathbullet/skills) のライセンスを引き継いでいます。全文は [LICENSE](LICENSE) にあります。

`skills/grilling/` は、mattpocock/skills の `grilling` スキルと同じものを、変更せずに同梱しています。著作権は Matt Pocock 氏にあります。取得元と取得時のコミットは [skills/grilling/CREDITS.md](skills/grilling/CREDITS.md) に記載しています。

`skills/ja-text-communication/` は、mathbullet/skills の `ja-text-communication` スキルと同じものを、変更せずに同梱しています。著作権は mathbullet 氏にあります。取得元と取得時のコミットは [skills/ja-text-communication/CREDITS.md](skills/ja-text-communication/CREDITS.md) に記載しています。
