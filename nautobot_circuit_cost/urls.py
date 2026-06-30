"""URL routing for the Circuit Cost Tracking plugin UI."""

from django.urls import path
from nautobot_circuit_cost.views import (
    CircuitCostListView,
    CircuitCostDetailView,
    CircuitCostEditView,
    CircuitCostDeleteView,
    CircuitCostBulkDeleteView,
)

urlpatterns = [
    path("circuit-costs/", CircuitCostListView.as_view(), name="circuitcost_list"),
    path("circuit-costs/add/", CircuitCostEditView.as_view(), name="circuitcost_add"),
    path("circuit-costs/<uuid:pk>/", CircuitCostDetailView.as_view(), name="circuitcost"),
    path("circuit-costs/<uuid:pk>/edit/", CircuitCostEditView.as_view(), name="circuitcost_edit"),
    path("circuit-costs/<uuid:pk>/delete/", CircuitCostDeleteView.as_view(), name="circuitcost_delete"),
    path("circuit-costs/delete/", CircuitCostBulkDeleteView.as_view(), name="circuitcost_bulk_delete"),
]
