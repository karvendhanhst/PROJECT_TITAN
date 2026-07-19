"""
Project Titan

Module: Quality Scores
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class QualityScores:

    piotroski_f: Optional[float] = None

    altman_z: Optional[float] = None

    beneish_m: Optional[float] = None