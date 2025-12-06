"""Ada client implementation"""

import os
from typing import Dict, List, Optional, Any
import requests
from pydantic import BaseModel

from .models import Pattern, AnalyzeResult, AutomateResult


class AdaConfig(BaseModel):
    """Configuration for Ada client"""
    api_url: str = "http://localhost:8080"
    api_key: Optional[str] = None


class Ada:
    """Ada Intelligence API client"""

    def __init__(self, config: Optional[AdaConfig] = None):
        """Initialize Ada client

        Args:
            config: Optional configuration. If not provided, uses environment variables.
        """
        if config is None:
            config = AdaConfig(
                api_url=os.getenv("ADA_API_URL", "http://localhost:8080"),
                api_key=os.getenv("ADA_API_KEY")
            )

        self.config = config
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

        if config.api_key:
            self.session.headers.update({
                "Authorization": f"Bearer {config.api_key}"
            })

    def analyze(self, url: str, html: Optional[str] = None) -> AnalyzeResult:
        """Analyze a webpage for patterns

        Args:
            url: URL to analyze
            html: Optional HTML content

        Returns:
            Analysis results with patterns and intent
        """
        response = self.session.post(
            f"{self.config.api_url}/api/analyze",
            json={"url": url, "html": html}
        )
        response.raise_for_status()
        return AnalyzeResult(**response.json())

    def get_patterns(self) -> List[Pattern]:
        """Get all saved patterns

        Returns:
            List of saved automation patterns
        """
        response = self.session.get(f"{self.config.api_url}/api/patterns")
        response.raise_for_status()
        return [Pattern(**p) for p in response.json()]

    def save_pattern(self, pattern: Pattern) -> None:
        """Save a new pattern

        Args:
            pattern: Pattern to save
        """
        response = self.session.post(
            f"{self.config.api_url}/api/patterns",
            json=pattern.model_dump()
        )
        response.raise_for_status()

    def automate(
        self,
        pattern_id: str,
        params: Optional[Dict[str, Any]] = None
    ) -> AutomateResult:
        """Execute automation with a saved pattern

        Args:
            pattern_id: ID of pattern to execute
            params: Optional parameters for automation

        Returns:
            Automation execution result
        """
        response = self.session.post(
            f"{self.config.api_url}/api/automate",
            json={
                "pattern_id": pattern_id,
                "params": params or {}
            }
        )
        response.raise_for_status()
        return AutomateResult(**response.json())

    def health(self) -> Dict[str, str]:
        """Check API health

        Returns:
            Health status and version
        """
        response = self.session.get(f"{self.config.api_url}/health")
        response.raise_for_status()
        return response.json()
