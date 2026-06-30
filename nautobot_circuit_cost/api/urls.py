"""REST API URL routing for the Circuit Cost Tracking plugin."""

from nautobot.apps.api import OrderedDefaultRouter
from nautobot_circuit_cost.api.views import CircuitCostViewSet

router = OrderedDefaultRouter()
router.register("circuit-costs", CircuitCostViewSet)

urlpatterns = router.urls
