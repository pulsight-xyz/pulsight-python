from enum import StrEnum


class ServiceIncidentImpact(StrEnum):
    DEGRADED = "degraded"
    OUTAGE = "outage"

    def __str__(self) -> str:
        return str(self.value)
