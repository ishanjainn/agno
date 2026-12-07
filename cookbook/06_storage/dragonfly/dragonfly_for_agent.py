"""
Example showing how to use Dragonfly as the database for an agent.

Run `uv pip install redis openai ddgs` to install dependencies.

We can start Dragonfly locally using docker:
1. Start Dragonfly container
`docker run --name my-dragonfly -p 6379:6379 -d docker.dragonflydb.io/dragonflydb/dragonfly`

2. Verify container is running
`docker ps`

3. Run the file
`python cookbook/06_storage/dragonfly/dragonfly_for_agent.py`
"""

from agno.agent import Agent
from agno.db.base import SessionType
from agno.db.redis import RedisDb
from agno.tools.websearch import WebSearchTools

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
db = RedisDb(db_url="redis://localhost:6379")

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    db=db,
    tools=[WebSearchTools()],
    add_history_to_context=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    agent.print_response("How many people live in Canada?")
    agent.print_response("What is their national anthem called?")

    # Verify db contents
    print("\nVerifying db contents...")
    all_sessions = db.get_sessions(session_type=SessionType.AGENT)
    print(f"Total sessions in Dragonfly: {len(all_sessions)}")
