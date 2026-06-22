"""mtd_eval - a unified evaluation toolkit for music-to-dance generation.

Open-source reference implementations of the metrics formalised in the survey
*"Music-to-dance generation: A survey"* (Computational Visual Media), Section 5.

Metric map
----------
Temporal alignment   : :func:`beat_alignment_score` (BAS)
Distributional       : :func:`frechet_distance` (FID_g / FID_k), :func:`diversity`
Physical plausibility: :func:`physical_foot_contact` (PFC),
                       :func:`foot_skating_ratio` (FSR)
Group coordination   : :func:`group_motion_realism` (GMR),
                       :func:`group_motion_correlation` (GMC),
                       :func:`trajectory_intersection_frequency` (TIF)

Each function's docstring cites the corresponding equation number and states
the "higher/lower is better" direction.
"""

from .temporal import beat_alignment_score, motion_beats
from .distributional import frechet_distance, diversity
from .physical import (
    physical_foot_contact, foot_skating_ratio, ground_penetration_rate,
)
from .group import (
    group_motion_realism, group_motion_correlation,
    trajectory_intersection_frequency, group_feature,
)
from .features import geometric_features, kinematic_features, feature_matrix

__version__ = "0.1.0"

__all__ = [
    "beat_alignment_score", "motion_beats",
    "frechet_distance", "diversity",
    "physical_foot_contact", "foot_skating_ratio", "ground_penetration_rate",
    "group_motion_realism", "group_motion_correlation",
    "trajectory_intersection_frequency", "group_feature",
    "geometric_features", "kinematic_features", "feature_matrix",
]
