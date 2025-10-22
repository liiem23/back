import uvicorn
from fastapi import FastAPI

from function import send_data

app = FastAPI()

@app.get("/")
def index():
    return "im alive"

@app.get("/test")
def test():
    return send_data()


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8080)