from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    dietary_preference: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    dietary_preference: Optional[str]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    ingredients: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    ingredients: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[Any]=None
    plan_data: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[Any]=None
    plan_data: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[Any]=None
    calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[Any]=None
    calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    goal: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    dietary_preference: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    week_start_date_dt: Optional[str]=None
    plan_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    week_start_date_dt: Optional[str]=None
    plan_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    dietary_preference: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    ingredients: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories_per_serving: Optional[Union[int, float]]=None
    ingredients: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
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


class GetFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
