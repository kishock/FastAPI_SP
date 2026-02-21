from database import Base, engine
from models import Item  # noqa: F401 - 모델 로드용

# 테이블 생성 스크립트 (개발용)
if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
