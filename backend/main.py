from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
import uvicorn
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.views.userview import router as userRouter
from app.views.storeview import router as storeRouter
from app.views.orderview import router as orderRouter
from app.views.cartview import router as cartRouter


app = FastAPI()
load_dotenv()

origins = [
    "http://localhost:3000",
    # f"http://{settings.LOCAL_HOST}",
    # f"https://{settings.LOCAL_HOST}"
    
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print("❌ VALIDATION ERROR")
    print("URL:", request.url)
    print("RAW BODY:", await request.body())
    print("ERRORS:", exc.errors())

    return JSONResponse(
        status_code=422,
        content={
            "detail": exc.errors(),
        },
    )

@app.get("/health")
async def health():
    return {"mesasge": "ok"}


app.include_router(userRouter, prefix="/auth", tags=["Auth"])
app.include_router(storeRouter, prefix="/store", tags=["Store"])
app.include_router(orderRouter, prefix="/orders", tags=["Order"])
app.include_router(cartRouter, prefix="/cart", tags=["Cart"])

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)