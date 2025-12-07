from abc import ABC, abstractmethod
from payouts.models import Payouts


class PayoutManager(ABC):
    @abstractmethod
    def process_payout(self, payout: Payouts) -> None:
        """Process payout"""
        raise NotImplementedError()
