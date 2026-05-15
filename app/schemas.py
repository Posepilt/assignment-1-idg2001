"""Pydantic schemas for request/response validation"""
from typing import Optional
from pydantic import BaseModel


class UserCreate(BaseModel):
    """Holds the email and password the user submits when creating an account"""
    email: str
    password: str


class UserUpdate(BaseModel):
    """What a user can update on their account"""
    email: Optional[str] = None
    password: Optional[str] = None


class UserResponse(BaseModel):
    """What gets sent back to the user after a successful request"""
    id: str
    email: str
    tokens: int

    model_config = {"from_attributes": True}


class TokenAdd(BaseModel):
    """User id, and how many tokens to add to their account"""
    user_id: str
    amount: int


class TokenResponse(BaseModel):
    """What gets sent back after tokens are added"""
    user_id: str
    tokens: int
    message: str


class OlympicEventCreate(BaseModel):
    """Data needed to create a new Olympic event entry. name, noc and sport are required"""
    name: str
    noc: str
    sport: str
    event: Optional[str] = None
    sex: Optional[str] = None
    age: Optional[float] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    team: Optional[str] = None
    games: Optional[str] = None
    year: Optional[int] = None
    season: Optional[str] = None
    city: Optional[str] = None
    medal: Optional[str] = None
