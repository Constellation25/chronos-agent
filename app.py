from fastapi import FastAPI
app=FastAPI(title='chronos-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'chronos-agent'}
