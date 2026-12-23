from fastapi import FastAPI

app=FastAPI()

@app.get('/')
def root_url():
    return {'message':'welcome to fastapi'}

@app.get('/sub')
def internal_url():
    return {'message':'welcome to fastapi internal page'}