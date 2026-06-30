"""REST API serializers for the Circuit Cost Tracking plugin."""

from nautobot.apps.api import NautobotModelSerializer
from nautobot_circuit_cost.models import CircuitCost


class CircuitCostSerializer(NautobotModelSerializer):
    """Serializer for CircuitCost model."""

    class Meta:
        model = CircuitCost
        fields = [
            "id",
            "url",
            "circuit",
            "monthly_cost",
            "currency",
            "bandwidth",
            "contract_start",
            "contract_end",
            "sla_uptime",
            "notes",
            "tags",
            "created",
            "last_updated",
        ]
