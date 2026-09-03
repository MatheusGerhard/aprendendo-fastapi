from fastapi import FastAPI
from http import HTTPStatus
from fastapicourse.schemas import Message
from fastapicourse.routers import auth, users, todo
from contextlib import asynccontextmanager
from fastapicourse.dbschemas import engine, registro
import asyncio
import sys

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Conecta no banco e manda executar o create_all de forma assíncrona
    async with engine.begin() as conn:
        await conn.run_sync(registro.metadata.create_all)
    yield

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


app = FastAPI(title='Tutorial', lifespan=lifespan)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(todo.router)


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def index():
    return Message(message="Hello World")
