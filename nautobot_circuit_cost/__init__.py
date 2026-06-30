"""Circuit Cost Tracking Plugin for Nautobot."""

from nautobot.apps import NautobotAppConfig


class CircuitCostConfig(NautobotAppConfig):
    """Plugin configuration for Circuit Cost Tracking."""

    name = "nautobot_circuit_cost"
    verbose_name = "Circuit Cost Tracking"
    version = "1.0.0"
    author = "Techademy Training Lab"
    description = "Track monthly costs, contracts, and SLAs for circuits. Syncs with Circuit Cost Dashboard app."
    base_url = "circuit-cost"
    required_settings = []
    default_settings = {
        "default_currency": "USD",
        "dashboard_url": "http://localhost:5050",
    }
    docs_view_name = "plugins:nautobot_circuit_cost:docs"


config = CircuitCostConfig
