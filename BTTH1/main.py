from sqlalchemy.orm import Session
from parking_services import create_parking, show_parking, get_parking_slots
from fastapi import FastAPI, HTTPException, status, Depends, Request
from pydantic import BaseModel, Field
from typing import Optional, Any
from database import get_db, engine
from models import Base
from datetime import datetime
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError

app = FastAPI()

Base.metadata.create_all(bind=engine)

class BaseRequest(BaseModel):
    statusCode: int
    message: str
    error: Optional[Any]
    data: Optional[Any]
    timestamp: str
    path: str

def create_response(request, status_code: int, message: str, data = None, error = None):
    return BaseRequest(
        statusCode=status_code,
        message=message,
        error=error,
        data=data,
        timestamp= datetime.now().isoformat(),
        path= request.url.path
    )

class CreateParking(BaseModel):
    slot_code: str
    zone_name: str = Field(min_length=3)
    max_weight: int = Field(gt=0)

@app.post('/parking-slots', status_code=status.HTTP_201_CREATED)
def create_prkg(request: Request, parking: CreateParking, db: Session = Depends(get_db)):
    add_parking = create_parking(db=db, slot_code=parking.slot_code,zone_name=parking.zone_name, max_weight=parking.max_weight)

    response_parking = create_response(request=request, status_code=status.HTTP_201_CREATED, message="Thêm vị trí đỗ xe thành công", data=jsonable_encoder(add_parking))

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content=response_parking.model_dump()
    )

@app.get('/parking-slots', status_code=status.HTTP_200_OK)
def get_parking(request: Request, db: Session = Depends(get_db)):
    parking = show_parking(db=db)

    response = create_response(request=request, status_code=status.HTTP_200_OK, message="Danh sach bai do xe", data=jsonable_encoder(parking))
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=response.model_dump()
    )

@app.get('/parking-slots/{slot_id}', status_code=status.HTTP_200_OK)
def get_parking_slots_slot_id(request: Request,slot_id: int, db: Session = Depends(get_db)):
    get_parking_id = get_parking_slots(db=db, id = slot_id)

    response = create_response(request=request, status_code=status.HTTP_200_OK, message="Lấy thông tin vị trí đỗ xe thành công", data=jsonable_encoder(get_parking_id))

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=response.model_dump()
    )

@app.exception_handler(HTTPException)
def exc_handler(request: Request, exc:HTTPException):
    response = create_response(request=request, status_code=exc.status_code, message=exc.detail, error="Not found" if exc.status_code == 404 else exc.detail)

    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump()
    )

@app.exception_handler(Exception)
def exc_handler(request: Request, exc:Exception):
    response = create_response(request=request, status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, message='fail', error=str(exc))

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=response.model_dump()
    )

@app.exception_handler(RequestValidationError)
def exc_handler(request: Request, exc:RequestValidationError):
    response = create_response(request=request, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, message='fail', error=str(exc))

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=response.model_dump()
    )