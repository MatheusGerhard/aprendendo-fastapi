from fastapi import FastAPI
from http import HTTPStatus
from fastapicourse.schemas import Message
from fastapicourse.routers import auth, users
from contextlib import asynccontextmanager
from fastapicourse.dbschemas import engine, registro
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Conecta no banco e manda executar o create_all de forma assíncrona
    async with engine.begin() as conn:
        await conn.run_sync(registro.metadata.create_all)
    yield

app = FastAPI(title='Tutorial', lifespan=lifespan)
app.include_router(users.router)
app.include_router(auth.router)


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def index():
    return Message(message="Hello World")
