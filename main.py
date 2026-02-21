from fastapi import FastAPI
from controller import items

# FastAPI 애플리케이션 인스턴스
app = FastAPI()

app.include_router(items.router)

# 간단한 홈/헬스 체크 엔드포인트
# 브라우저에서 '/'로 접근 시 JSON 메시지 반환
@app.get("/")
def home():
    return {"message": "Hello"}

