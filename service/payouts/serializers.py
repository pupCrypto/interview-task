from rest_framework import serializers
from .models import Payouts


class PayoutsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payouts
        fields = '__all__'
        read_only_fields = ['status']
        not_editable_fields = ['created_at', 'updated_at', 'id', 'amount', 'currency']

    def get_fields(self):
        fields = super().get_fields()

        request = self.context.get('request', None)
        if request and request.method in ['PUT', 'PATCH']:
            for field_name in self.Meta.not_editable_fields:
                fields[field_name].read_only = True
        return fields
