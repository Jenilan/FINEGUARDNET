Set-Content src\finguardnet\api\app.py @' 
from fastapi import FastAPI 
from fastapi.responses import HTMLResponse 
 
app = FastAPI() 
 
@app.get(\" "/\, response_class=HTMLResponse) 
async def root(): 
