from enum import StrEnum


class GetTokenFiltersScope(StrEnum):
    LISTING = "listing"
    PULSE_FINAL = "pulse_final"
    PULSE_MIGRATED = "pulse_migrated"
    PULSE_NEW = "pulse_new"

    def __str__(self) -> str:
        return str(self.value)
