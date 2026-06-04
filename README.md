# axora-api

Paperclip에서 영감을 받아 만드는 **멀티 에이전트 오케스트레이션 플랫폼**.
가상 이커머스 회사 **axora**를 AI 에이전트들이 직접 운영하는 시스템.

```
Layer 2 (axora)   — 상품등록봇, CS응답봇, 리포트봇 등 9개 에이전트
Layer 1 (AX Platform) — 에이전트 오케스트레이션 인프라 (이슈/예산/승인/Heartbeat)
```

## Tech Stack

- **Backend** : Python 3.13, FastAPI, SQLAlchemy 2.0 (async), Alembic
- **AI** : LangGraph, LangChain, Claude / Codex
- **Infra** : PostgreSQL + pgvector, Redis
- **Package Manager** : uv

## 실행 방법

### 1. 환경변수 설정

```bash
cp .env.example .env
# .env 파일을 열어 필요한 값 입력
```

### 2. DB / Redis 실행

```bash
docker compose up -d
```

### 3. 의존성 설치 & 마이그레이션

```bash
uv sync
uv run alembic upgrade head
```

### 4. 서버 실행

```bash
uv run python main.py
# http://localhost:8080
# API 문서: http://localhost:8080/docs
```
