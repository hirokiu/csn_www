# オントロジー公開手順

地震オントロジーの原本は `earthquake-ontology/ontology/jp-earthquake.ttl` です。`csn_www` では原本を変更せず、公開用TTLとWIDOCO生成文書を作成します。

## 前提

- `csn_www` と `earthquake-ontology` を同じ親ディレクトリにcloneする
- Dockerを利用できるようにする
- WIDOCOイメージ `ghcr.io/dgarijo/widoco:v1.4.25` を使用する
- 公式イメージはARM64を提供していないため、既定では `linux/amd64` として実行する
- WIDOCOには日本語UIリソースがないため、UI文言は英語へフォールバックする。TTL内の日本語ラベルは掲載される

## 生成

```bash
./scripts/build-ontology-docs.sh
```

別の場所にある原本を使う場合は次のように指定します。

```bash
EARTHQUAKE_ONTOLOGY_REPOSITORY=/path/to/earthquake-ontology \
  ./scripts/build-ontology-docs.sh
```

実行プラットフォームを変更する場合は `WIDOCO_PLATFORM` を指定します。

生成後は、次を確認します。

```bash
cmp ../earthquake-ontology/ontology/jp-earthquake.ttl \
  htdocs/ontology/jp-earthquake.ttl

python3 -m http.server --directory htdocs 8080
```

ブラウザーで `http://localhost:8080/ontology/docs/` を開きます。PHPページの確認にはPHPまたはnginx/PHP-FPMのローカル環境を使用してください。

## 公開URL

- オントロジー案内: `https://seismic.balog.jp/ontology/`
- WIDOCO仕様書: `https://seismic.balog.jp/ontology/docs/`
- Turtle: `https://seismic.balog.jp/ontology/jp-earthquake.ttl`
- SPARQL: `https://seismic.balog.jp/sparql`

WIDOCOのApache向け `-htaccess` は使用しません。URL制御とVirtuosoへのプロキシは本番nginx設定で管理します。

## Zenodo v2.0

公開済みの8月版と区別するため、12月版の仕様書は `htdocs/ontology/v2/docs/` に配置します。名前空間は共通です。入力の `htdocs/ontology/v2/jp-earthquake.ttl` は [Zenodo 2.0](https://doi.org/10.5281/zenodo.25324364) の ontology/jp-earthquake.ttl と同一です。実験用の record.ttl は含めません。

[WIDOCO 1.4.26](https://github.com/dgarijo/Widoco/releases/tag/v1.4.26) の JDK 17 版を用意し、リポジトリ直下で次を実行します。

    WIDOCO_JAR=/path/to/widoco-1.4.26-jar-with-dependencies_JDK-17.jar sh scripts/build-ontology-v2.sh

生成処理はJARのSHA-256を検証し、一時コピーで英語UIラベルを日本語版の代替として使います。日英の定義をHTMLに埋め込みます。WebVOWL用の data/ontology.json も必要です。案内ページは module/tmpl/ontologyPage.html です。
