

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bc7eb153f528483dae318da71aea2484-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc4OTAyNDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMjg0LTE5MDEtNzY0Ny1iMjY0LTg0MDEwMmFhNDE4OCJdfSwicnciOnsibnMiOlsiMDE5ZGYyODQtMTkwMS03NjQ3LWIyNjQtODQwMTAyYWE0MTg4Il19fSwicmlkIjoiNWFiMWM4YzYtZjA0Yi00ZDE4LWIzZmMtMmE1MmNhZDhjMWU3In0.BEWlY0yJIH5UvJbCxvor0PyzmZJ2ssDFouzTxvbAtUir4kvpbSlU6mpRtewdD8kdRfNsfYSX3R4oHBlcVb1hCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

