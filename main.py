import uvicorn


if __name__ == "__main__":
    print("Starting Convergyx Series Solver API...")
    print("Interactive Swagger API Docs available at: http://127.0.0.1:8000/docs")
    uvicorn.run("app.api.routes:app", host="127.0.0.1", port=8000, reload=True)
