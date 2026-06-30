"""Tables for the Circuit Cost Tracking plugin."""

import django_tables2 as tables
from nautobot.apps.tables import BaseTable
from nautobot_circuit_cost.models import CircuitCost


class CircuitCostTable(BaseTable):
    """Table for listing CircuitCost records."""

    circuit = tables.LinkColumn()
    monthly_cost = tables.Column()
    currency = tables.Column()
    bandwidth = tables.Column()
    sla_uptime = tables.Column(verbose_name="SLA %")
    contract_start = tables.Column()
    contract_end = tables.Column()

    class Meta(BaseTable.Meta):
        model = CircuitCost
        fields = [
            "circuit",
            "monthly_cost",
            "currency",
            "bandwidth",
            "sla_uptime",
            "contract_start",
            "contract_end",
        ]
        default_columns = [
            "circuit",
            "monthly_cost",
            "currency",
            "bandwidth",
            "sla_uptime",
            "contract_end",
        ]
