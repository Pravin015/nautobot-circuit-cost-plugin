"""Filters for the Circuit Cost Tracking plugin."""

import django_filters
from nautobot.apps.filters import NautobotFilterSet
from nautobot.circuits.models import Circuit
from nautobot_circuit_cost.models import CircuitCost


class CircuitCostFilterSet(NautobotFilterSet):
    """FilterSet for CircuitCost."""

    circuit = django_filters.ModelChoiceFilter(
        queryset=Circuit.objects.all(),
    )
    currency = django_filters.CharFilter(lookup_expr="iexact")
    monthly_cost__gte = django_filters.NumberFilter(
        field_name="monthly_cost", lookup_expr="gte"
    )
    monthly_cost__lte = django_filters.NumberFilter(
        field_name="monthly_cost", lookup_expr="lte"
    )

    class Meta:
        model = CircuitCost
        fields = ["circuit", "currency", "sla_uptime"]
