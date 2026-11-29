# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：`search_materials`（app.agent）、`glossary_search_glossary`（app.mcp_agent）
- STEP 2 の [tool call]：`glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`、`glossary_search_glossary({'query': 'MCP'})`
- STEP 4 の [tool call]：`aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})`、`aws_aws___search_documentation({'search_phrase': 'What is S3 Versioning'})`
- 気づき・疑問：STEP 3 では fetch でページを取得したあと、用語集でも MCP を確認していた。STEP 4 の AWS サーバーは URL で接続し、同じサーバーの検索ツールを2回呼び出していた。


## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` に `server.tool()(tools.get_lecture_summary)` を追加し、各回の要点を返す関数を用語集 MCP サーバーのツールとして公開した。
- 結果：`--list-tools` に `glossary_get_lecture_summary` が表示された。第2回について質問すると、`glossary_get_lecture_summary({'lecture': 2})` が呼び出され、第2回の要点が返った。
- 気づき・疑問：エージェント側のコードや設定を変えなくても、MCP サーバーが公開するツールを増やせば、エージェントの起動時にそのツールが一覧へ追加される。
