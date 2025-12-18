from typing import List

from persona_agent.core import PersonaAgent, ChatMessage
from persona_agent.profiles import DEFAULT_PROFILE

def test_persona_agent_basic():
  def mock_model(messages: List[ChatMessage], **_) -> str:
    assert "You are" in messages[0].content
    assert "Role:" in messages[0].content
    return "Hello from mock model."
  
  agent = PersonaAgent(
    name="TestAgent",
    model=mock_model,
    persona=DEFAULT_PROFILE,
  )
  
  response = agent.react("Hello, agent!")
  assert response == "Hello from mock model."
  # Memory should have two interactions now
  interactions = agent.memory.recent(2)
  assert len(interactions) == 2
  assert interactions[0].role == "user"
  assert interactions[0].content == "Hello, agent!"
  assert interactions[1].role == "assistant"
  assert interactions[1].content == "Hello from mock model."
  