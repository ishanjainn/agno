# Dragonfly Integration

Examples showing Agno agents, teams, and workflows storing sessions in Dragonfly.

Dragonfly speaks the Redis protocol, so there is no separate `DragonflyDb` class. These examples use `RedisDb` and point it at a Dragonfly server.

## Setup

```shell
uv pip install redis

# Start Dragonfly container
docker run --name my-dragonfly -p 6379:6379 -d docker.dragonflydb.io/dragonflydb/dragonfly
```

## Configuration

```python
from agno.agent import Agent
from agno.db.redis import RedisDb

db = RedisDb(db_url="redis://localhost:6379")

agent = Agent(
    db=db,
    add_history_to_context=True,
)
```

## Examples

- [`dragonfly_for_agent.py`](dragonfly_for_agent.py) - Agent with Dragonfly storage
- [`dragonfly_for_team.py`](dragonfly_for_team.py) - Team with Dragonfly storage
- [`dragonfly_for_workflow.py`](dragonfly_for_workflow.py) - Workflow with Dragonfly storage
