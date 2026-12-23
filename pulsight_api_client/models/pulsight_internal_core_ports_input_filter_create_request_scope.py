from enum import StrEnum


class PulsightInternalCorePortsInputFilterCreateRequestScope(StrEnum):
    PERPS = "perps"
    SPOT = "spot"

    def __str__(self) -> str:
        return str(self.value)
