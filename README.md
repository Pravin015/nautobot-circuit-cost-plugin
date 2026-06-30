# Nautobot Circuit Cost Tracking Plugin

A Nautobot plugin that adds cost tracking, contract management, and SLA monitoring to network circuits.

## Features

- **Cost Tracking** — Track monthly costs, currency, and contract terms for every circuit
- **SLA Monitoring** — Record uptime SLA percentages per circuit
- **Contract Dates** — Manage contract start/end dates with visibility into upcoming renewals
- **REST API** — Full CRUD API for circuit cost records
- **Navigation Integration** — Accessible from the Nautobot Circuits menu
- **Table Views** — Sortable, filterable list of all circuit costs

## Screenshots

| Feature | Description |
|---------|-------------|
| Circuit Cost List | Sortable table with circuit, provider, cost, currency, SLA |
| Circuit Cost Detail | Full detail view with contract dates and SLA uptime |
| Add/Edit Form | Create or update cost records linked to circuits |

## Compatibility

| Nautobot Version | Plugin Version |
|------------------|----------------|
| 3.x              | 1.0.0          |

## Installation

### Prerequisites

- Nautobot 3.x running (Docker or native)
- Admin access to Nautobot configuration

### Step 1: Copy Plugin Files

**Docker Setup:**
```bash
# Copy plugin into the Nautobot container
docker cp nautobot-circuit-cost-plugin/. <nautobot-container>:/opt/nautobot/nautobot-circuit-cost-plugin/
```

**Native Setup:**
```bash
# Copy to a directory accessible by Nautobot
cp -r nautobot-circuit-cost-plugin/ /opt/nautobot/nautobot-circuit-cost-plugin/
```

### Step 2: Install the Plugin

```bash
# Inside the Nautobot container or virtual environment
pip install /opt/nautobot/nautobot-circuit-cost-plugin/
```

> **Note:** If you get a permission error with egg-info, copy the plugin to a user-writable directory first:
> ```bash
> cp -r /opt/nautobot/nautobot-circuit-cost-plugin /home/nautobot/circuit-cost-plugin
> pip install /home/nautobot/circuit-cost-plugin/
> ```

### Step 3: Add to Nautobot Configuration

Edit `nautobot_config.py` and add to the `PLUGINS` list:

```python
PLUGINS = [
    # ... other plugins ...
    "nautobot_circuit_cost",
]

PLUGINS_CONFIG = {
    # ... other plugin configs ...
    "nautobot_circuit_cost": {
        "default_currency": "USD",
    },
}
```

### Step 4: Run Database Migrations

```bash
nautobot-server makemigrations nautobot_circuit_cost
nautobot-server migrate nautobot_circuit_cost
```

### Step 5: Restart Nautobot

**Docker:**
```bash
docker restart <nautobot-container>
```

**Native:**
```bash
sudo systemctl restart nautobot nautobot-worker
```

### Step 6: Install in Celery Worker (Docker only)

If using Docker Compose, the celery worker runs in a separate container and also needs the plugin installed. Update your `docker-compose.local.yml`:

```yaml
services:
  celery_worker:
    entrypoint:
      - "sh"
      - "-c"
      - "pip install /opt/nautobot/jobs/nautobot-circuit-cost-plugin/ 2>/dev/null; nautobot-server celery worker -l $$NAUTOBOT_LOG_LEVEL --events"
    volumes:
      - "../config/nautobot_config.py:/opt/nautobot/nautobot_config.py"
      - "../jobs:/opt/nautobot/jobs"
```

Then copy the plugin to the shared volume:
```bash
cp -r nautobot-circuit-cost-plugin/ /path/to/nautobot-docker-compose/jobs/nautobot-circuit-cost-plugin/
docker compose up -d celery_worker
```

### Step 7: Verify Installation

```bash
# Check the plugin appears in installed plugins
curl -H "Authorization: Token <your-token>" \
     http://localhost:8088/api/plugins/installed-plugins/ | jq '.[] | select(.name | test("Circuit"))'
```

You should see:
```json
{
  "name": "Circuit Cost Tracking",
  "version": "1.0.0"
}
```

## Data Model

### CircuitCost

| Field | Type | Description |
|-------|------|-------------|
| circuit | ForeignKey → Circuit | The circuit this cost record belongs to |
| monthly_cost | DecimalField | Monthly recurring cost |
| currency | CharField | Currency code (USD, EUR, INR, etc.) |
| contract_start | DateField | Contract start date |
| contract_end | DateField | Contract end date |
| sla_uptime | DecimalField | SLA uptime percentage (e.g., 99.95) |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/plugins/circuit-cost/circuit-costs/` | List all circuit costs |
| POST | `/api/plugins/circuit-cost/circuit-costs/` | Create a circuit cost |
| GET | `/api/plugins/circuit-cost/circuit-costs/<id>/` | Get circuit cost detail |
| PATCH | `/api/plugins/circuit-cost/circuit-costs/<id>/` | Update a circuit cost |
| DELETE | `/api/plugins/circuit-cost/circuit-costs/<id>/` | Delete a circuit cost |

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: nautobot_circuit_cost` | Plugin not installed — run `pip install` |
| `ImportError: cannot import PrimaryModel from nautobot.core.models` | Use `from nautobot.apps.models import PrimaryModel` (Nautobot 3.x) |
| Celery worker crash loop | Install plugin in worker container too (see Step 6) |
| Permission denied during pip install | Copy to a writable directory first |

## File Structure

```
nautobot-circuit-cost-plugin/
├── setup.py
├── README.md
└── nautobot_circuit_cost/
    ├── __init__.py          # NautobotAppConfig
    ├── models.py            # CircuitCost model
    ├── views.py             # List, Detail, Edit, Delete views
    ├── tables.py            # Django-tables2 table definition
    ├── forms.py             # Model form for create/edit
    ├── filters.py           # FilterSet for API/UI filtering
    ├── urls.py              # URL patterns
    ├── navigation.py        # Nav menu items
    ├── api/
    │   ├── __init__.py
    │   ├── serializers.py   # DRF serializer
    │   ├── views.py         # API ViewSet
    │   └── urls.py          # API URL router
    └── templates/
        └── nautobot_circuit_cost/
            └── *.html       # Template files
```

## License

Apache-2.0

## Author

Techademy Training Lab — Nautobot 40-Hour Training Program
