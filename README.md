# FastAPI_SP

FastAPI + PostgreSQL (SQLAlchemy, psycopg) 예제 프로젝트입니다.

## 실행 순서

1. 가상환경 활성화
```powershell
.\.venv\Scripts\Activate.ps1
```

2. 패키지 설치
```powershell
pip install -r requirements.txt
```

3. 환경변수 설정
```powershell
Copy-Item .env.example .env
```
`.env`의 `DATABASE_URL`을 실제 값으로 수정하세요.

예시:
```
DATABASE_URL=postgresql+psycopg://fastapi_user:.digital@localhost:5432/fastapi_sp
```

4. 테이블 생성
```powershell
python create_tables.py
```

5. 서버 실행
```powershell
.\.venv\Scripts\uvicorn.exe main:app --host 127.0.0.1 --port 8000 --reload
```

Swagger 문서:
```
http://127.0.0.1:8000/docs
```

## Docker PostgreSQL 사용 시

Docker 컨테이너에서 PostgreSQL을 사용한다면 `localhost:5432` 포트가 Docker 컨테이너로 매핑되어 있어야 합니다.
로컬에 PostgreSQL 서비스가 5432 포트를 사용 중이면 충돌이 나므로, 다음 중 하나를 선택하세요.

- 로컬 PostgreSQL 서비스 중지
- Docker 컨테이너를 5433 등 다른 포트로 바인딩하고 `.env` 포트를 수정

## 엔드포인트

- `GET /` : 헬스 체크
- `GET /items` : 목록 조회
- `POST /items?item=apple` : 생성
- `GET /items/{id}` : 단건 조회
- `PUT /items/{id}?item=banana` : 수정
- `DELETE /items/{id}` : 삭제
