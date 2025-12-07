import time
from celery import shared_task
from payouts.models import Payouts
from payouts.logger import logger
from .abc import PayoutManager


class CeleryPayoutManager(PayoutManager):
    def process_payout(self, payout: Payouts) -> None:
        logger.info(f'Queueing payout {payout.id}')
        process_payout.delay_on_commit(payout.id)


@shared_task  # type: ignore[untyped-decorator]
def process_payout(payout_id: int) -> None:
    try:
        payout = Payouts.objects.get(id=payout_id)
        logger.info(f'Starting payout {payout.id}')
        payout.status = 'processing'
        logger.info(f'Processing payout {payout.id}')
        payout.save()
        time.sleep(2)
        logger.info(f'Payout {payout.id} processed')
        payout.status = 'done'
        payout.save()
    except Payouts.DoesNotExist:
        logger.info(f'Cannot find payout {payout_id}')
