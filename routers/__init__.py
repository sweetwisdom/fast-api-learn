
from fastapi import APIRouter

 
from routers.test_router import test

router = APIRouter(prefix="/api")

router.include_router(test)
