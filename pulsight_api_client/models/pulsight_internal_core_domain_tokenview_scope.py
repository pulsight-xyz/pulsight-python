from enum import StrEnum


class PulsightInternalCoreDomainTokenviewScope(StrEnum):
    SCOPE_LISTING = "listing"
    SCOPE_PULSE_FINAL = "pulse_final"
    SCOPE_PULSE_MIGRATED = "pulse_migrated"
    SCOPE_PULSE_NEW = "pulse_new"

    def __str__(self) -> str:
        return str(self.value)
