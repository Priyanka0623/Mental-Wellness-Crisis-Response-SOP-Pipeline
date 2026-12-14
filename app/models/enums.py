from enum import Enum


class RiskCategory(str, Enum):
    ROUTINE = "routine"
    ELEVATED = "elevated"
    URGENT = "urgent"
    IMMEDIATE = "potential_immediate_emergency"


class ProviderType(str, Enum):
    MOCK = "mock"
    REAL = "real"


class HumanReviewStatus(str, Enum):
    REQUIRED = "required"
    APPROVED = "approved"
    REJECTED = "rejected"
