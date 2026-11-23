# skills

コーディングエージェント向けのスキル（`SKILL.md`）を置くリポジトリです。書式は [mattpocock/skills](https://github.com/mattpocock/skills) に合わせています。

## スキル一覧

| スキル | 内容 |
| --- | --- |
| [state-transition-verification](skills/state-transition-verification/SKILL.md) | 状態遷移が入る処理のロジックを、Python での全探索または TLA+ で形式証明する。実装とコードレビューの両方で使う |
| [read-for-task](skills/read-for-task/SKILL.md) | 実装やレビューの前に読む仕様・資料について、最初に開く節と読み終える目安を示し、原文に照らした問題で理解を確かめる。原文を読むのは利用者自身 |
| [grilling](skills/grilling/SKILL.md) | 計画や判断について、利用者に質問を重ねて前提を明らかにする。mattpocock/skills の `grilling` と同じもの（下の「ライセンスと出典」を参照） |

## 導入

```sh
npx skills@latest add motxx/skills
```

手作業で入れる場合は、`skills/<スキル名>/` を、プロジェクトの `.claude/skills/` または `~/.claude/skills/` にコピーします。

## 前提

- `state-transition-verification` は、仕様にない前提を利用者に質問するときに `grilling` スキルを呼びます。両方を導入してください。
- Python の全探索には Python 3 が必要です。TLA+ を使う場合は Java と `tla2tools.jar` が必要です。

## ライセンスと出典

MIT ライセンスです。[mattpocock/skills](https://github.com/mattpocock/skills) のライセンスを引き継いでいます。全文は [LICENSE](LICENSE) にあります。

`skills/grilling/` は、mattpocock/skills の `grilling` スキルと同じものを、変更せずに同梱しています。著作権は Matt Pocock 氏にあります。取得元と取得時のコミットは [skills/grilling/CREDITS.md](skills/grilling/CREDITS.md) に記載しています。
