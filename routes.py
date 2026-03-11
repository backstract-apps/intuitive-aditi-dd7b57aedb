from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

from middleware.application_middleware import platform_auth_platform_auth_middleware_group_dependency, default_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.get('/emp1/')
async def get_emp1(request: Request, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.get_emp1(request, db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/emp1/id/')
async def get_emp1_id(request: Request, query: schemas.GetEmp1IdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.get_emp1_id(request, db, resources, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/emp1/')
async def post_emp1(request: Request, raw_data: schemas.PostEmp1, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.post_emp1(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/emp1/id/')
async def put_emp1_id(request: Request, raw_data: schemas.PutEmp1Id, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.put_emp1_id(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/emp1/id/')
async def delete_emp1_id(request: Request, query: schemas.DeleteEmp1IdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.delete_emp1_id(request, db, resources, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/platform_auth_package/mayson/auth/2fa/email/register')
async def post_platform_auth_package_mayson_auth_2fa_email_register(request: Request, raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailRegister, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.post_platform_auth_package_mayson_auth_2fa_email_register(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/platform_auth_package/mayson/auth/2fa/email/login')
async def post_platform_auth_package_mayson_auth_2fa_email_login(request: Request, raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailLogin, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.post_platform_auth_package_mayson_auth_2fa_email_login(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/platform_auth_package/mayson/auth/2fa/email/verify')
async def post_platform_auth_package_mayson_auth_2fa_email_verify(request: Request, raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailVerify, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(platform_auth_platform_auth_middleware_group_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.post_platform_auth_package_mayson_auth_2fa_email_verify(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/image')
async def post_image(request: Request, image: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_image(request, db, resources, image)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

