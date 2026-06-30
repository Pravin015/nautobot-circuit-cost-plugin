"""Navigation menu items for the Circuit Cost Tracking plugin."""

from nautobot.apps.ui import NavMenuAddButton, NavMenuGroup, NavMenuItem, NavMenuTab


menu_items = (
    NavMenuTab(
        name="Circuits",
        groups=(
            NavMenuGroup(
                name="Cost Tracking",
                weight=500,
                items=(
                    NavMenuItem(
                        link="plugins:nautobot_circuit_cost:circuitcost_list",
                        name="Circuit Costs",
                        permissions=["nautobot_circuit_cost.view_circuitcost"],
                        buttons=(
                            NavMenuAddButton(
                                link="plugins:nautobot_circuit_cost:circuitcost_add",
                                permissions=["nautobot_circuit_cost.add_circuitcost"],
                            ),
                        ),
                    ),
                ),
            ),
        ),
    ),
)
