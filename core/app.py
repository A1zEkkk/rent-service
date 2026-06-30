from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database.db import get_db, async_engine
from models import Base
from .rabbit.producer import rabbit_producer


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await rabbit_producer.connect()
    await rabbit_producer.channel.channel.declare_queue(
        "reserved_name_space",
        durable=True
    )


    try:
        yield
    finally:
        await rabbit_producer.close()
        async with async_engine.begin() as conn:
            await conn.close()


    yield
    await async_engine.dispose()



def create_app()->FastAPI:
    app = FastAPI(
        title="Сервис бронирования неймспейса в кубере",
        lifespan=lifespan
    )


    return app