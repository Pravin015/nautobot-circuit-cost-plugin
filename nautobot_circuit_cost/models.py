"""Models for the Circuit Cost Tracking plugin."""

from django.db import models
from nautobot.apps.models import PrimaryModel
from nautobot.circuits.models import Circuit


class CircuitCost(PrimaryModel):
    """Track the cost and contract details for a circuit.

    Links to Nautobot's built-in Circuit model and adds financial
    tracking fields: monthly cost, currency, contract dates, SLA.
    """

    circuit = models.ForeignKey(
        Circuit,
        on_delete=models.CASCADE,
        related_name="costs",
        help_text="The circuit this cost record belongs to",
    )
    monthly_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Monthly recurring cost",
    )
    currency = models.CharField(
        max_length=3,
        default="USD",
        help_text="ISO 4217 currency code (e.g., USD, EUR, GBP, INR)",
    )
    contract_start = models.DateField(
        null=True,
        blank=True,
        help_text="Contract start date",
    )
    contract_end = models.DateField(
        null=True,
        blank=True,
        help_text="Contract end date",
    )
    sla_uptime = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="SLA uptime percentage (e.g., 99.99)",
    )
    bandwidth = models.CharField(
        max_length=50,
        blank=True,
        default="",
        help_text="Circuit bandwidth (e.g., 1 Gbps, 500 Mbps)",
    )
    notes = models.TextField(
        blank=True,
        default="",
        help_text="Additional notes about the contract",
    )

    class Meta:
        ordering = ["-monthly_cost"]
        verbose_name = "Circuit Cost"
        verbose_name_plural = "Circuit Costs"

    def __str__(self):
        return f"{self.circuit} - {self.currency} {self.monthly_cost}/mo"

    @property
    def annual_cost(self):
        """Calculate annual cost from monthly."""
        return self.monthly_cost * 12

    @property
    def is_expired(self):
        """Check if the contract has expired."""
        if self.contract_end:
            from datetime import date
            return date.today() > self.contract_end
        return False
