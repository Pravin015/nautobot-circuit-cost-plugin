"""UI Views for the Circuit Cost Tracking plugin."""

from nautobot.apps.views import (
    ObjectListView,
    ObjectView,
    ObjectEditView,
    ObjectDeleteView,
    BulkDeleteView,
)
from nautobot_circuit_cost.models import CircuitCost
from nautobot_circuit_cost.forms import CircuitCostForm, CircuitCostFilterForm
from nautobot_circuit_cost.filters import CircuitCostFilterSet
from nautobot_circuit_cost.tables import CircuitCostTable


class CircuitCostListView(ObjectListView):
    queryset = CircuitCost.objects.all()
    filterset = CircuitCostFilterSet
    filterset_form = CircuitCostFilterForm
    table = CircuitCostTable
    action_buttons = ("add",)


class CircuitCostDetailView(ObjectView):
    queryset = CircuitCost.objects.all()


class CircuitCostEditView(ObjectEditView):
    queryset = CircuitCost.objects.all()
    model_form = CircuitCostForm


class CircuitCostDeleteView(ObjectDeleteView):
    queryset = CircuitCost.objects.all()


class CircuitCostBulkDeleteView(BulkDeleteView):
    queryset = CircuitCost.objects.all()
    table = CircuitCostTable
