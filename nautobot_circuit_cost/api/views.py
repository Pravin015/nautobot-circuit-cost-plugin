"""REST API views for the Circuit Cost Tracking plugin."""

from nautobot.apps.api import NautobotModelViewSet
from nautobot_circuit_cost.models import CircuitCost
from nautobot_circuit_cost.filters import CircuitCostFilterSet
from nautobot_circuit_cost.api.serializers import CircuitCostSerializer


class CircuitCostViewSet(NautobotModelViewSet):
    """REST API viewset for CircuitCost.

    Provides full CRUD:
      GET    /api/plugins/circuit-cost/circuit-costs/
      POST   /api/plugins/circuit-cost/circuit-costs/
      GET    /api/plugins/circuit-cost/circuit-costs/{id}/
      PATCH  /api/plugins/circuit-cost/circuit-costs/{id}/
      DELETE /api/plugins/circuit-cost/circuit-costs/{id}/
    """

    queryset = CircuitCost.objects.all()
    serializer_class = CircuitCostSerializer
    filterset_class = CircuitCostFilterSet
