from typing import Literal

from pydantic import BaseModel, Field


class LocalizationContent(BaseModel):
    locale: str = Field(pattern=r"^[a-z]{2}(-[A-Z]{2})?$")
    title: str
    message: str


class AccessibilitySettings(BaseModel):
    large_text: bool = False
    screen_reader: bool = False
    high_contrast: bool = False
