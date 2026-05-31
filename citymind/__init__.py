"""CITYMIND: Urban Human Systems Intelligence Framework.

Independent Subsystem Modeling with AI-Enhanced Aggregation.
Urban Health Index (UHI) composite metric for city governance.
"""

__version__ = "1.0.0"
__author__ = "Samir Baladi"
__email__ = "gitdeeper@gmail.com"
__license__ = "MIT"
__doi__ = "10.5281/zenodo.20444647"

from citymind.pipeline import CityMindAssessor
from citymind.uhi import UrbanHealthIndex

__all__ = ["CityMindAssessor", "UrbanHealthIndex"]
