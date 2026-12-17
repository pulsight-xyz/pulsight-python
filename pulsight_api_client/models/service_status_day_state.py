from enum import StrEnum


class ServiceStatusDayState(StrEnum):
    DEGRADED = "degraded"
    NO_DATA = "no_data"
    OPERATIONAL = "operational"
    OUTAGE = "outage"

    def __str__(self) -> str:
        return str(self.value)
