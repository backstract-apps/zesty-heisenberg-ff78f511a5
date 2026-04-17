from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_mayson_platform_auth(request: Request, db: Session):

    query = db.query(models.MaysonPlatformAuth)

    mayson_platform_auth_all = query.all()
    mayson_platform_auth_all = (
        [new_data.to_dict() for new_data in mayson_platform_auth_all]
        if mayson_platform_auth_all
        else mayson_platform_auth_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_all": mayson_platform_auth_all},
    }
    return res


async def get_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    mayson_platform_auth_one = query.first()

    mayson_platform_auth_one = (
        (
            mayson_platform_auth_one.to_dict()
            if hasattr(mayson_platform_auth_one, "to_dict")
            else vars(mayson_platform_auth_one)
        )
        if mayson_platform_auth_one
        else mayson_platform_auth_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_one": mayson_platform_auth_one},
    }
    return res


async def post_mayson_platform_auth(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonPlatformAuth,
):
    email: str = raw_data.email
    password: str = raw_data.password
    is_verified: str = raw_data.is_verified
    created_at: datetime.time = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at": created_at,
        "is_verified": is_verified,
    }
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    db.refresh(new_mayson_platform_auth)
    mayson_platform_auth_inserted_record = new_mayson_platform_auth.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_inserted_record": mayson_platform_auth_inserted_record
        },
    }
    return res


async def put_mayson_platform_auth_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonPlatformAuthId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    is_verified: str = raw_data.is_verified
    created_at: datetime.time = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))
    mayson_platform_auth_edited_record = query.first()

    if mayson_platform_auth_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at": created_at,
            "is_verified": is_verified,
        }.items():
            setattr(mayson_platform_auth_edited_record, key, value)

        db.commit()

        db.refresh(mayson_platform_auth_edited_record)

        mayson_platform_auth_edited_record = (
            mayson_platform_auth_edited_record.to_dict()
            if hasattr(mayson_platform_auth_edited_record, "to_dict")
            else vars(mayson_platform_auth_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_edited_record": mayson_platform_auth_edited_record
        },
    }
    return res


async def get_mayson_platform_auth_otp(request: Request, db: Session):

    query = db.query(models.MaysonPlatformAuthOtp)

    mayson_platform_auth_otp_all = query.all()
    mayson_platform_auth_otp_all = (
        [new_data.to_dict() for new_data in mayson_platform_auth_otp_all]
        if mayson_platform_auth_otp_all
        else mayson_platform_auth_otp_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_all": mayson_platform_auth_otp_all},
    }
    return res


async def get_mayson_platform_auth_otp_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))

    mayson_platform_auth_otp_one = query.first()

    mayson_platform_auth_otp_one = (
        (
            mayson_platform_auth_otp_one.to_dict()
            if hasattr(mayson_platform_auth_otp_one, "to_dict")
            else vars(mayson_platform_auth_otp_one)
        )
        if mayson_platform_auth_otp_one
        else mayson_platform_auth_otp_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_one": mayson_platform_auth_otp_one},
    }
    return res


async def post_mayson_platform_auth_otp(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonPlatformAuthOtp,
):
    email: str = raw_data.email
    otp: str = raw_data.otp
    validity: str = raw_data.validity
    created_at: datetime.time = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "otp": otp,
        "email": email,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    mayson_platform_auth_otp_inserted_record = new_mayson_platform_auth_otp.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_otp_inserted_record": mayson_platform_auth_otp_inserted_record
        },
    }
    return res


async def put_mayson_platform_auth_otp_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonPlatformAuthOtpId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    otp: str = raw_data.otp
    validity: str = raw_data.validity
    created_at: datetime.time = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))
    mayson_platform_auth_otp_edited_record = query.first()

    if mayson_platform_auth_otp_edited_record:
        for key, value in {
            "id": id,
            "otp": otp,
            "email": email,
            "validity": validity,
            "created_at": created_at,
        }.items():
            setattr(mayson_platform_auth_otp_edited_record, key, value)

        db.commit()

        db.refresh(mayson_platform_auth_otp_edited_record)

        mayson_platform_auth_otp_edited_record = (
            mayson_platform_auth_otp_edited_record.to_dict()
            if hasattr(mayson_platform_auth_otp_edited_record, "to_dict")
            else vars(mayson_platform_auth_otp_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_otp_edited_record": mayson_platform_auth_otp_edited_record
        },
    }
    return res


async def delete_mayson_platform_auth_otp_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_platform_auth_otp_deleted = record_to_delete.to_dict()
    else:
        mayson_platform_auth_otp_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_deleted": mayson_platform_auth_otp_deleted},
    }
    return res


async def delete_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_platform_auth_deleted = record_to_delete.to_dict()
    else:
        mayson_platform_auth_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_deleted": mayson_platform_auth_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    phone: str = raw_data.phone
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "password": password,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    phone: str = raw_data.phone
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "password": password,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
