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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJqYW1lc2pvc2lhaDM5N0BnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI5NTdiNmVjMTEwMzQ0NTE2YmI3OGQ3YzMwNzVjYmE5ZCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI5NTdiNmVjMTEwMzQ0NTE2YmI3OGQ3YzMwNzVjYmE5ZCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODQ5NTA1OSwgImV4cGlyeV90aW1lIjogMTc3ODQ5NTA1OX1Qa2hbimgVe5R3WH9d888ykGXkw4lWImK_jr9rZZIi6ZvRBKzIk5LQ0juZ3uPZNFKwSvWLGOLMB18fcVD3Y1sJ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_bc7eb153f528483dae318da71aea2484",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """RmLaaIYp9zBY5IJ8DIOCD-7bXX__6yjaghwHFjMbPL8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_threat_patterns(request: Request, db: Session):

    query = db.query(models.ThreatPatterns)

    threat_patterns_all = query.all()
    threat_patterns_all = (
        [new_data.to_dict() for new_data in threat_patterns_all]
        if threat_patterns_all
        else threat_patterns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"threat_patterns_all": threat_patterns_all},
    }
    return res


async def get_threat_patterns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ThreatPatterns)
    query = query.filter(and_(models.ThreatPatterns.id == id))

    threat_patterns_one = query.first()

    threat_patterns_one = (
        (
            threat_patterns_one.to_dict()
            if hasattr(threat_patterns_one, "to_dict")
            else vars(threat_patterns_one)
        )
        if threat_patterns_one
        else threat_patterns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"threat_patterns_one": threat_patterns_one},
    }
    return res


async def post_threat_patterns(
    request: Request,
    db: Session,
    raw_data: schemas.PostThreatPatterns,
):
    name: str = raw_data.name
    channel: str = raw_data.channel
    severity_level: str = raw_data.severity_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "channel": channel,
        "created_at_dt": created_at_dt,
        "severity_level": severity_level,
    }
    new_threat_patterns = models.ThreatPatterns(**record_to_be_added)
    db.add(new_threat_patterns)
    db.commit()
    db.refresh(new_threat_patterns)
    threat_patterns_inserted_record = new_threat_patterns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"threat_patterns_inserted_record": threat_patterns_inserted_record},
    }
    return res


async def put_threat_patterns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutThreatPatternsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    channel: str = raw_data.channel
    severity_level: str = raw_data.severity_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ThreatPatterns)
    query = query.filter(and_(models.ThreatPatterns.id == id))
    threat_patterns_edited_record = query.first()

    if threat_patterns_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "channel": channel,
            "created_at_dt": created_at_dt,
            "severity_level": severity_level,
        }.items():
            setattr(threat_patterns_edited_record, key, value)

        db.commit()

        db.refresh(threat_patterns_edited_record)

        threat_patterns_edited_record = (
            threat_patterns_edited_record.to_dict()
            if hasattr(threat_patterns_edited_record, "to_dict")
            else vars(threat_patterns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"threat_patterns_edited_record": threat_patterns_edited_record},
    }
    return res


async def delete_threat_patterns_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ThreatPatterns)
    query = query.filter(and_(models.ThreatPatterns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        threat_patterns_deleted = record_to_delete.to_dict()
    else:
        threat_patterns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"threat_patterns_deleted": threat_patterns_deleted},
    }
    return res


async def get_scan_results(request: Request, db: Session):

    query = db.query(models.ScanResults)

    scan_results_all = query.all()
    scan_results_all = (
        [new_data.to_dict() for new_data in scan_results_all]
        if scan_results_all
        else scan_results_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scan_results_all": scan_results_all},
    }
    return res


async def get_scan_results_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ScanResults)
    query = query.filter(and_(models.ScanResults.id == id))

    scan_results_one = query.first()

    scan_results_one = (
        (
            scan_results_one.to_dict()
            if hasattr(scan_results_one, "to_dict")
            else vars(scan_results_one)
        )
        if scan_results_one
        else scan_results_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scan_results_one": scan_results_one},
    }
    return res


async def post_scan_results(
    request: Request,
    db: Session,
    raw_data: schemas.PostScanResults,
):
    user_id: Union[int, float] = raw_data.user_id
    channel: str = raw_data.channel
    risk_score: float = raw_data.risk_score
    severity: str = raw_data.severity
    scanned_at_dt: str = convert_to_datetime(raw_data.scanned_at_dt)

    record_to_be_added = {
        "channel": channel,
        "user_id": user_id,
        "severity": severity,
        "risk_score": risk_score,
        "scanned_at_dt": scanned_at_dt,
    }
    new_scan_results = models.ScanResults(**record_to_be_added)
    db.add(new_scan_results)
    db.commit()
    db.refresh(new_scan_results)
    scan_results_inserted_record = new_scan_results.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scan_results_inserted_record": scan_results_inserted_record},
    }
    return res


async def put_scan_results_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutScanResultsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    channel: str = raw_data.channel
    risk_score: float = raw_data.risk_score
    severity: str = raw_data.severity
    scanned_at_dt: str = convert_to_datetime(raw_data.scanned_at_dt)

    query = db.query(models.ScanResults)
    query = query.filter(and_(models.ScanResults.id == id))
    scan_results_edited_record = query.first()

    if scan_results_edited_record:
        for key, value in {
            "id": id,
            "channel": channel,
            "user_id": user_id,
            "severity": severity,
            "risk_score": risk_score,
            "scanned_at_dt": scanned_at_dt,
        }.items():
            setattr(scan_results_edited_record, key, value)

        db.commit()

        db.refresh(scan_results_edited_record)

        scan_results_edited_record = (
            scan_results_edited_record.to_dict()
            if hasattr(scan_results_edited_record, "to_dict")
            else vars(scan_results_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scan_results_edited_record": scan_results_edited_record},
    }
    return res


async def delete_scan_results_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ScanResults)
    query = query.filter(and_(models.ScanResults.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        scan_results_deleted = record_to_delete.to_dict()
    else:
        scan_results_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scan_results_deleted": scan_results_deleted},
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def get_alert_rules(request: Request, db: Session):

    query = db.query(models.AlertRules)

    alert_rules_all = query.all()
    alert_rules_all = (
        [new_data.to_dict() for new_data in alert_rules_all]
        if alert_rules_all
        else alert_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_all": alert_rules_all},
    }
    return res


async def get_alert_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))

    alert_rules_one = query.first()

    alert_rules_one = (
        (
            alert_rules_one.to_dict()
            if hasattr(alert_rules_one, "to_dict")
            else vars(alert_rules_one)
        )
        if alert_rules_one
        else alert_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_one": alert_rules_one},
    }
    return res


async def post_alert_rules(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlertRules,
):
    user_id: Union[int, float] = raw_data.user_id
    channel: str = raw_data.channel
    score_threshold: float = raw_data.score_threshold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "channel": channel,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "score_threshold": score_threshold,
    }
    new_alert_rules = models.AlertRules(**record_to_be_added)
    db.add(new_alert_rules)
    db.commit()
    db.refresh(new_alert_rules)
    alert_rules_inserted_record = new_alert_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_inserted_record": alert_rules_inserted_record},
    }
    return res


async def put_alert_rules_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertRulesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    channel: str = raw_data.channel
    score_threshold: float = raw_data.score_threshold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))
    alert_rules_edited_record = query.first()

    if alert_rules_edited_record:
        for key, value in {
            "id": id,
            "channel": channel,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "score_threshold": score_threshold,
        }.items():
            setattr(alert_rules_edited_record, key, value)

        db.commit()

        db.refresh(alert_rules_edited_record)

        alert_rules_edited_record = (
            alert_rules_edited_record.to_dict()
            if hasattr(alert_rules_edited_record, "to_dict")
            else vars(alert_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_edited_record": alert_rules_edited_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_alert_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alert_rules_deleted = record_to_delete.to_dict()
    else:
        alert_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_deleted": alert_rules_deleted},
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


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """RmLaaIYp9zBY5IJ8DIOCD-7bXX__6yjaghwHFjMbPL8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """RmLaaIYp9zBY5IJ8DIOCD-7bXX__6yjaghwHFjMbPL8=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res
