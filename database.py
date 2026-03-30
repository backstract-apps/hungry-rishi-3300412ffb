

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-352f36098050411796dce8e8abcfa7c0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NTU3NDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZGE1LTRiMDEtN2Y0Mi1hOTA4LWRlODA0MzA0MzBhMCJdfSwicnciOnsibnMiOlsiMDE5ZDNkYTUtNGIwMS03ZjQyLWE5MDgtZGU4MDQzMDQzMGEwIl19fSwicmlkIjoiYTNjNGE2NTUtMWZlZS00ZTQ2LWI5MmEtZGVkYThjYTEzMWVlIn0.lRlVNaDK1exAnwZajTu8N3tVa18g85keSW_kXzW2WcVfEtAPX2KGZKmpW4ZG7viBQbXGDiaB7WruKtwyzlDgBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

