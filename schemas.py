from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ScanResults(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    risk_score: Optional[float]=None
    severity: Optional[str]=None
    scanned_at_dt: Optional[Any]=None


class ReadScanResults(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    risk_score: Optional[float]=None
    severity: Optional[str]=None
    scanned_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ThreatPatterns(BaseModel):
    name: Optional[str]=None
    channel: Optional[str]=None
    severity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadThreatPatterns(BaseModel):
    name: Optional[str]=None
    channel: Optional[str]=None
    severity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    score_threshold: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    score_threshold: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostThreatPatterns(BaseModel):
    name: Optional[str]=None
    channel: Optional[str]=None
    severity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutThreatPatternsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    channel: Optional[str]=None
    severity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostScanResults(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    risk_score: Optional[Any]=None
    severity: Optional[str]=None
    scanned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutScanResultsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    risk_score: Optional[Any]=None
    severity: Optional[str]=None
    scanned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    score_threshold: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertRulesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    channel: Optional[str]=None
    score_threshold: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetThreatPatternsIdQueryParams(BaseModel):
    """Query parameter validation for get_threat_patterns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteThreatPatternsIdQueryParams(BaseModel):
    """Query parameter validation for delete_threat_patterns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetScanResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_scan_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteScanResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_scan_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_alert_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_alert_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
