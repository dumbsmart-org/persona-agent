from typing import List

from persona_agent.core import PersonaAgent, ChatMessage
from persona_agent.profiles import DEFAULT_PROFILE


def echo_model(messages: List[ChatMessage], **_) -> str:
  # Replace with real LLM call.
  if not messages or not messages[-1].content.strip():
    return "(nothing to echo)\n"
  return f"{messages[-1].content}"


def main():
  agent = PersonaAgent(
    name="EchoBot",
    model=echo_model,
  )
  
  print("PersonaAgent demo. Type 'quit' to exit.\n")
  while True:
    text = input("You: ")
    if text.lower() in {"quit", "exit"}:
      print("Exiting. Goodbye!")
      break
    response = agent.react(text)
    print(f"{agent.name}: {response}\n")
    
if __name__ == "__main__":
  main()