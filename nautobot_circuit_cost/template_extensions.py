"""Template extensions for the Circuit Cost plugin.

Adds a "Cost Info" tab to the Circuit detail page so users
can see cost data without leaving the circuit view.
"""

from nautobot.apps.ui import TemplateExtension


class CircuitCostTab(TemplateExtension):
    """Add a cost info tab to the Circuit detail page."""

    model = "circuits.circuit"

    def detail_tabs(self):
        return [
            {
                "title": "Cost Info",
                "url": f"/api/plugins/circuit-cost/circuit-costs/?circuit={self.context['object'].pk}&format=json",
            },
        ]

    def right_page(self):
        circuit = self.context["object"]
        costs = circuit.costs.all() if hasattr(circuit, "costs") else []

        if not costs:
            return ""

        total_monthly = sum(c.monthly_cost for c in costs)
        rows = ""
        for cost in costs:
            expired_badge = ' <span style="color: #ef5350;">(Expired)</span>' if cost.is_expired else ""
            rows += f"""
            <tr>
                <td>{cost.currency} {cost.monthly_cost:,.2f}</td>
                <td>{cost.sla_uptime or 'N/A'}%</td>
                <td>{cost.contract_end or 'N/A'}{expired_badge}</td>
            </tr>"""

        return f"""
        <div class="panel panel-default">
            <div class="panel-heading"><strong>Circuit Cost Summary</strong></div>
            <div class="panel-body">
                <table class="table table-condensed">
                    <thead>
                        <tr><th>Monthly Cost</th><th>SLA</th><th>Contract End</th></tr>
                    </thead>
                    <tbody>{rows}</tbody>
                </table>
                <p><strong>Total Monthly:</strong> USD {total_monthly:,.2f}</p>
                <p><strong>Annual Projection:</strong> USD {total_monthly * 12:,.2f}</p>
            </div>
        </div>"""


template_extensions = [CircuitCostTab]
