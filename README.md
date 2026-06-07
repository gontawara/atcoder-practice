# atcoder-practice

AtCoder の練習記録。問題文・公式解説の取得は
[atcoder-review-fetcher](https://github.com/gontawara/atcoder-review-fetcher) が自動で行う。

## 何が push され、何がローカルのみか

| 内容 | 由来 | git |
|---|---|---|
| `main.py` などのコード | 自分が書く（acc 雛形含む） | **push される** |
| `problem.md` / `editorial.md` / `contest.md` | fetcher が自動取得 | ローカルのみ |
| `review/` 配下 | Claude の復習資料 | ローカルのみ |
| `test/` テストケース | acc / oj が取得 | ローカルのみ |

問題文・解説・テストケースは AtCoder の著作物のため公開リポジトリに含めない。
復習資料は学習過程のメモのため公開しない。いずれも `.gitignore` で制御している。

## 運用の流れ

1. コンテスト開始: `contests/` で `acc new abc461` などで雛形生成（手動レイアウトでも可）
2. コンテスト中: `contests/abc461/{a..g}/main.py` にコードを書く
3. 土曜 23:30（自動）: fetcher が問題文・解説を取得し、コードを commit / push
4. 朝: Claude と復習。復習ログは `プログラミング/logs/`、
   問題単位の生成物は `contests/abc461/{letter}/review/` に置く
5. 復習が終わったら `contest.md` の「復習」列にチェック

## レイアウト

```
contests/
└── abc461/
    ├── contest.md       # 自動生成: サマリ・復習チェックリスト（ローカルのみ）
    ├── a/
    │   ├── main.py      # 自分のコード（push対象）
    │   ├── test/        # acc/oj のサンプルケース（ローカルのみ）
    │   ├── problem.md   # 自動生成: 問題文（ローカルのみ）
    │   ├── editorial.md # 自動生成: 公式解説（ローカルのみ）
    │   └── review/      # Claude の復習資料（ローカルのみ）
    └── ...
```

過去に解いた分（旧 ~/Documents/AtCoder）も同じ `contests/{id}/{letter}/` 形式に移行する。
