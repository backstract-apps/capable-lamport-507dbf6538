from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyWords(BaseModel):
    word: str
    game_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadDailyWords(BaseModel):
    word: str
    game_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Friendships(BaseModel):
    requester_player_id: int
    addressee_player_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadFriendships(BaseModel):
    requester_player_id: int
    addressee_player_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameSessions(BaseModel):
    player_id: int
    daily_word_id: int
    room_code: Optional[str]=None
    guesses: Optional[str]=None
    status: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGameSessions(BaseModel):
    player_id: int
    daily_word_id: int
    room_code: Optional[str]=None
    guesses: Optional[str]=None
    status: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MultiplayerRooms(BaseModel):
    room_code: str
    host_player_id: int
    daily_word_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMultiplayerRooms(BaseModel):
    room_code: str
    host_player_id: int
    daily_word_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Players(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    current_streak: Optional[Union[int, float]]=None
    best_streak: Optional[Union[int, float]]=None
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPlayers(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    current_streak: Optional[Union[int, float]]=None
    best_streak: Optional[Union[int, float]]=None
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    guess_distribution: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RoomParticipants(BaseModel):
    room_id: int
    player_id: int
    guess_count: Optional[Union[int, float]]=None
    status: Optional[str]=None
    joined_at_dt: Optional[Any]=None


class ReadRoomParticipants(BaseModel):
    room_id: int
    player_id: int
    guess_count: Optional[Union[int, float]]=None
    status: Optional[str]=None
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlayers(BaseModel):
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    current_streak: Optional[int]=None
    best_streak: Optional[int]=None
    total_games_played: Optional[int]=None
    total_games_won: Optional[int]=None
    guess_distribution: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyWords(BaseModel):
    word: str = Field(..., max_length=5)
    game_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameSessions(BaseModel):
    player_id: int = Field(...)
    daily_word_id: int = Field(...)
    room_code: Optional[str]=None
    guesses: Optional[str]=None
    status: Optional[str]=None
    completed_at_dt: Optional[str]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    player_id: int = Field(...)
    daily_word_id: int = Field(...)
    room_code: Optional[str]=None
    guesses: Optional[str]=None
    status: Optional[str]=None
    completed_at_dt: Optional[str]=None
    share_token: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyWordsId(BaseModel):
    id: str = Field(..., max_length=100)
    word: str = Field(..., max_length=5)
    game_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    current_streak: Optional[int]=None
    best_streak: Optional[int]=None
    total_games_played: Optional[int]=None
    total_games_won: Optional[int]=None
    guess_distribution: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMultiplayerRooms(BaseModel):
    room_code: str = Field(..., max_length=6)
    host_player_id: Union[int, float] = Field(...)
    daily_word_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMultiplayerRoomsId(BaseModel):
    id: str = Field(..., max_length=100)
    room_code: str = Field(..., max_length=6)
    host_player_id: Union[int, float] = Field(...)
    daily_word_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFriendships(BaseModel):
    requester_player_id: Union[int, float] = Field(...)
    addressee_player_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFriendshipsId(BaseModel):
    id: str = Field(..., max_length=100)
    requester_player_id: Union[int, float] = Field(...)
    addressee_player_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostRoomParticipants(BaseModel):
    room_id: Union[int, float] = Field(...)
    player_id: Union[int, float] = Field(...)
    guess_count: Optional[Union[int, float]]=None
    status: Optional[str]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRoomParticipantsId(BaseModel):
    id: str = Field(..., max_length=100)
    room_id: Union[int, float] = Field(...)
    player_id: Union[int, float] = Field(...)
    guess_count: Optional[Union[int, float]]=None
    status: Optional[str]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRoomParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for get_room_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayersIdQueryParams(BaseModel):
    """Query parameter validation for get_players_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyWordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayersIdQueryParams(BaseModel):
    """Query parameter validation for delete_players_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMultiplayerRoomsIdQueryParams(BaseModel):
    """Query parameter validation for get_multiplayer_rooms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMultiplayerRoomsIdQueryParams(BaseModel):
    """Query parameter validation for delete_multiplayer_rooms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFriendshipsIdQueryParams(BaseModel):
    """Query parameter validation for get_friendships_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFriendshipsIdQueryParams(BaseModel):
    """Query parameter validation for delete_friendships_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRoomParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_room_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
