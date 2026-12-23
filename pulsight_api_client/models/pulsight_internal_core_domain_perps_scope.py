from enum import StrEnum


class PulsightInternalCoreDomainPerpsScope(StrEnum):
    SCOPE_ALL = "all"
    SCOPE_AUTO = ""
    SCOPE_KNOWN = "known"

    def __str__(self) -> str:
        return str(self.value)
