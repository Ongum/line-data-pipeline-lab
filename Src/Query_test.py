import duckdb
from pyiceberg.catalog import load_catalog

# 1. Iceberg 카탈로그 연결 (아까와 동일)
catalog = load_catalog(
    "default",
    **{
        "uri": "http://localhost:8181",
        "s3.endpoint": "http://localhost:9000",
        "s3.access-key-id": "admin",
        "s3.secret-access-key": "password",
        "s3.path-style-access": "true",
    }
)

# 2. 테이블 불러오기
table = catalog.load_table("demo.project_status")

# 3. 데이터를 Arrow 형식으로 가져오기 (메모리 효율적)
# .scan()은 전체 데이터를 훑는다는 뜻입니다.
arrow_table = table.scan().to_arrow()

# 4. DuckDB로 SQL 쿼리 날리기
# 별도의 DB 연결 없이 arrow_table 변수명을 테이블 이름처럼 쓸 수 있습니다.
print("--- [DuckDB SQL Query Result] ---")
result = duckdb.query("SELECT item, status FROM arrow_table WHERE id >= 2").to_df()

print(result)