"""Forms for the Circuit Cost Tracking plugin."""

from django import forms
from nautobot.apps.forms import NautobotModelForm, NautobotBulkEditForm, NautobotFilterForm
from nautobot.circuits.models import Circuit
from nautobot_circuit_cost.models import CircuitCost


class CircuitCostForm(NautobotModelForm):
    """Form for creating/editing a CircuitCost."""

    class Meta:
        model = CircuitCost
        fields = [
            "circuit",
            "monthly_cost",
            "currency",
            "bandwidth",
            "contract_start",
            "contract_end",
            "sla_uptime",
            "notes",
            "tags",
        ]


class CircuitCostBulkEditForm(NautobotBulkEditForm):
    """Bulk edit form for CircuitCost."""

    pk = forms.ModelMultipleChoiceField(
        queryset=CircuitCost.objects.all(),
        widget=forms.MultipleHiddenInput,
    )
    currency = forms.CharField(max_length=3, required=False)
    sla_uptime = forms.DecimalField(
        max_digits=5, decimal_places=2, required=False
    )

    class Meta:
        nullable_fields = ["sla_uptime", "contract_start", "contract_end"]


class CircuitCostFilterForm(NautobotFilterForm):
    """Filter form for CircuitCost list view."""

    model = CircuitCost

    currency = forms.CharField(required=False)
    circuit = forms.ModelChoiceField(
        queryset=Circuit.objects.all(),
        required=False,
    )
