import pandas as pd
import pyarrow as pa
from pyiceberg.catalog import load_catalog

# 1. 연결 설정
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

# 2. 테스트용 데이터 생성
data = pd.DataFrame({
    "id": [1, 2, 3],
    "item": ["Data Engineering", "Iceberg", "Lakehouse"],
    "status": ["Ongoing", "Success", "Wait"]
})
table_data = pa.Table.from_pandas(data)

# 3. Iceberg 테이블 생성 (이미 있으면 삭제 후 재생성)
identifier = "demo.project_status"
if "demo" not in catalog.list_namespaces():
    catalog.create_namespace("demo")

try:
    catalog.drop_table(identifier)
except:
    pass

table = catalog.create_table(identifier, schema=table_data.schema)

# 4. 데이터 적재
table.append(table_data)

print(f"✅ {identifier} 테이블 생성 및 데이터 적재 완료!")