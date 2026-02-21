import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# .env 로딩 (로컬 개발용)
load_dotenv()

# DATABASE_URL 예시:
# postgresql+psycopg://user:password@host:5432/dbname
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL 환경변수가 설정되어 있지 않습니다.")

# 동기 엔진/세션 생성
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# ORM 베이스 클래스
Base = declarative_base()


# 요청마다 DB 세션을 열고 닫는 의존성
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
