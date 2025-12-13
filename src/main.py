from fastapi import FastAPI


app = FastAPI(
    title='FastAPI template'
)


@app.get('/')
async def initial_check():
    return {'status': 'works'}
