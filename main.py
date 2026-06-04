import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "src.main.app:app",
        host="0.0.0.0",
        port=8080,
        reload=True,  # 코드 변경 시 자동 재시작 (개발 환경에서만)
    )
