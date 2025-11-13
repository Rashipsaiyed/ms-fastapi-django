import pathlib
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

Base_DIR = pathlib.Path(__file__).parent
app = FastAPI()
templates = Jinja2Templates(directory=str(Base_DIR /"templates"))
# Rest API

@app.get("/", response_class=HTMLResponse) # http get
def read_view(request: Request):
    print(request)
    return templates.TemplateResponse("home.html", {"request" : request, "abc" : 123})

@app.post("/") #http post
def read_detail_view():
    return {"Hello": "World"}


