from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session

import models
import schemas
import service

from database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI()


# CREATE WAREHOUSE
@app.post(
    "/warehouses",
    response_model=schemas.WarehouseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(
        warehouse: schemas.WarehouseCreate,
        db: Session = Depends(get_db)
):
    return service.create_warehouse(db, warehouse)


# GET WAREHOUSE DETAIL
@app.get(
    "/warehouses/{warehouse_id}",
    response_model=schemas.WarehouseDetailResponse
)
def get_warehouse(
        warehouse_id: int,
        db: Session = Depends(get_db)
):
    return service.get_warehouse(db, warehouse_id)


# PATCH PACKAGE
@app.patch(
    "/packages/{package_id}",
    response_model=schemas.PackageResponse
)
def update_package(
        package_id: int,
        package: schemas.PackageUpdate,
        db: Session = Depends(get_db)
):
    return service.update_package(db, package_id, package)


# DELETE WAYBILL
@app.delete("/waybills/{waybill_id}")
def delete_waybill(
        waybill_id: int,
        db: Session = Depends(get_db)
):
    return service.delete_waybill(db, waybill_id)