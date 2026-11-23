# skills

コーディングエージェント向けのスキル（`SKILL.md`）を置くリポジトリです。書式は [mattpocock/skills](https://github.com/mattpocock/skills) に合わせています。

## スキル一覧

| スキル | 内容 |
| --- | --- |
| [state-transition-verification](skills/state-transition-verification/SKILL.md) | 状態遷移が入る処理のロジックを、Python での全探索または TLA+ で形式証明する。実装とコードレビューの両方で使う |

## 導入

```sh
npx skills@latest add motxx/skills
```

手作業で入れる場合は、`skills/<スキル名>/` を、プロジェクトの `.claude/skills/` または `~/.claude/skills/` にコピーします。

## 前提

- `state-transition-verification` は、仕様にない前提を利用者に質問するときに [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) スキルを呼びます。先に導入してください。
- Python の全探索には Python 3 が必要です。TLA+ を使う場合は Java と `tla2tools.jar` が必要です。
