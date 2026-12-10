from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestTipSubmission(StrEnum):
    TIP_SUBMISSION_FAILOVER = "failover"
    TIP_SUBMISSION_SPAM = "spam"

    def __str__(self) -> str:
        return str(self.value)
