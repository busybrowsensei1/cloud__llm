from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.post("/")
def mock_model(data: dict):
    prompt = data.get("prompt", "")

    if "capital of france" in prompt.lower():
        return {"response": "Paris"}

    if "2+2" in prompt:
        return {"response": "4"}

    if "summarize" in prompt.lower():
        return {"response": "FastAPI is used to build APIs in Python."}
    
    if "sum of 2 and 3" in prompt.lower():
        return {"response": "print(2+3)"}

    return {"response": "unknown"}

if __name__ == "__main__":
    uvicorn.run(app, port=9000)