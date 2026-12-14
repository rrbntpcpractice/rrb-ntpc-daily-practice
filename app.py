import os, random
from datetime import date
from fastapi import FastAPI, HTTPException, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from supabase import create_client

app = FastAPI(title="RRB NTPC Daily Practice")
url=os.getenv("SUPABASE_URL",""); key=os.getenv("SUPABASE_SERVICE_ROLE_KEY","")
db=create_client(url,key) if url and key else None
admin=os.getenv("ADMIN_PASSWORD","")
def client():
    if not db: raise HTTPException(503,"Supabase is not configured")
    return db
def check(p):
    if not admin or p != admin: raise HTTPException(401,"Invalid admin password")
class Q(BaseModel):
    subject:str; question_hi:str; question_en:str
    options_hi:list[str]; options_en:list[str]; answer_index:int
    explanation_hi:str=""; explanation_en:str=""; source:str="Practice"
    exam_date:str|None=None
class Attempt(BaseModel):
    total:int; correct:int; wrong:int; skipped:int; score:float
@app.get("/api/health")
def health(): return {"ok":True,"database_configured":bool(db)}
@app.get("/api/questions")
def questions(limit:int=100):
    return client().table("questions").select("*").order("created_at",desc=True).limit(min(limit,500)).execute().data
@app.get("/api/daily")

@app.get("/api/daily")
def daily():
    today = date.today().isoformat()

    rows = client().table("questions").select("*").eq(
        "exam_date", today
    ).execute().data or []

    if len(rows) < 20:
        more = client().table("questions").select("*").order(
            "created_at", desc=True
        ).limit(100).execute().data or []

        seen = {q["id"] for q in rows}
        rows += [q for q in more if q["id"] not in seen]

    random.shuffle(rows)

    return {
        "date": today,
        "fresh_count": sum(
            q.get("exam_date") == today for q in rows
        ),
        "questions": rows[:20]
    }

@app.post("/api/admin/questions")
def add_questions(items:list[Q],x_admin_password:str=Header(default="")):
    check(x_admin_password)
    data=[q.model_dump() for q in items]
    return {"inserted":len(client().table("questions").insert(data).execute().data)}
@app.post("/api/admin/updates")
def add_update(item:dict,x_admin_password:str=Header(default="")):
    check(x_admin_password)
    row={"title":item.get("title",""),"details":item.get("details",""),"source_url":item.get("source_url",""),"published_on":item.get("published_on") or date.today().isoformat()}
    return {"saved":len(client().table("rrb_updates").insert(row).execute().data)}
@app.get("/api/updates")
def updates(): return client().table("rrb_updates").select("*").order("published_on",desc=True).limit(30).execute().data
@app.post("/api/attempts")
def attempts(a:Attempt): return {"saved":bool(client().table("attempts").insert(a.model_dump()).execute().data)}
app.mount("/static",StaticFiles(directory="static"),name="static")
@app.get("/")
def home(): return FileResponse("static/index.html")
