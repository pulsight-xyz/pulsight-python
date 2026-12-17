from enum import StrEnum


class ServiceStatusState(StrEnum):
    DEGRADED = "degraded"
    OPERATIONAL = "operational"
    OUTAGE = "outage"

    def __str__(self) -> str:
        return str(self.value)
