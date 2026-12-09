import httpx
from pydantic import BaseModel
from rich import print

class Config(BaseModel):
    service_name: str = "uv-app"

def run():
    print(f"Running service {Config().service_name}")

if __name__ == "__main__":
    run()
