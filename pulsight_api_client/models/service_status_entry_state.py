from enum import StrEnum


class ServiceStatusEntryState(StrEnum):
    DEGRADED = "degraded"
    OPERATIONAL = "operational"
    OUTAGE = "outage"

    def __str__(self) -> str:
        return str(self.value)
