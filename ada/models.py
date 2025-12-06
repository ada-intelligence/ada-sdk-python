"""Data models for Ada SDK"""

from typing import List, Optional, Any, Dict
from pydantic import BaseModel


class Pattern(BaseModel):
    """Automation pattern"""
    id: str
    domain: str
    actions: List[str]


class AnalyzeResult(BaseModel):
    """Result from analyzing a webpage"""
    patterns: List[str]
    intent: Optional[str] = None
    suggestions: List[str]


class AutomateResult(BaseModel):
    """Result from executing automation"""
    success: bool
    result: Optional[Dict[str, Any]] = None
