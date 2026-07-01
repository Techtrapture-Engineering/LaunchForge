from pydantic import BaseModel, Field
from typing import List

class FinalLaunchPackage(BaseModel):
    launch_readiness_score: int = Field(default=0, description="Score from 0 to 100 indicating readiness.")
    missing_assets: List[str] = Field(default_factory=list, description="List of missing asset names.")
    recommended_next_actions: List[str] = Field(default_factory=list, description="Recommended actions based on readiness.")
