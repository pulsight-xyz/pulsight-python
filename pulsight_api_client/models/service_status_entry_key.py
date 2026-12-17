from enum import StrEnum


class ServiceStatusEntryKey(StrEnum):
    API = "api"
    BACKTESTS = "backtests"
    DATA = "data"
    DATASTREAM = "datastream"
    MCP = "mcp"
    WEBSITE = "website"

    def __str__(self) -> str:
        return str(self.value)
