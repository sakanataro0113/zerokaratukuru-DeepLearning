
1. 環境構築を行う。

VS code+dockerコンテナを用いる。

ディレクトリ構造

ゼロから作るDeepLearning/
├── .devcontainer/
│   ├── devcontainer.json
│   └── Dockerfile
└── requirements.txt

devcontainer.jsonはvscodeに対してのコンテナの取扱説明書である。
Dockerで作った環境をvscodeでどう扱うかを指定している。

```json
{
    "name": "Zerotsuku Python Env",  // ① コンテナの名前
    "build": {
        "dockerfile": "Dockerfile"   // ② どの設計図を使うか
    },
    "customizations": {
        "vscode": {
            "extensions": [
                "ms-python.python"   // ③ 拡張機能の自動インストール
            ]
        }
    }
}
```

③でコンテナが立ち上がった瞬間にvscodeのpython拡張機能をコンテナの中に自動でインストールする。
これがないと、コンテナ内でコードを書くときに予測変換やエラーチェックが効かない。

Dockerfileは環境の組み立て手順書

```dockerfile
FROM python:3.10                       # ① ベースとなるOSとPythonを決める

WORKDIR /workspace                     # ② 作業するフォルダ（ディレクトリ）を決める

COPY requirements.txt .                # ③ ホスト（あなたのPC）からファイルをコピーする
RUN pip install --no-cache-dir -r requirements.txt # ④ ライブラリをインストールする
```

②でコンテナの中に入ったとき、最初に開かれるデフォルトのフォルダを /workspace という名前に設定している。
③でパソコンにある requirements.txt を、コンテナの中（/workspace 内）にコピーして持ち込む。

2. pythonの基本再確認、numpy,matplotlibは飛ばす


