from typing import Any
from rest_framework import viewsets, permissions
from .models import Payouts
from .serializers import PayoutsSerializer
from .core.payout.celery import CeleryPayoutManager


class PayoutsViewSet(viewsets.ModelViewSet):
    queryset = Payouts.objects.all()
    serializer_class = PayoutsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer: PayoutsSerializer) -> Any:
        instance = serializer.save()
        manager = CeleryPayoutManager()
        manager.process_payout(instance)
