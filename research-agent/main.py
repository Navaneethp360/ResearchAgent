from agents.research_agent import ResearchAgent

agent = ResearchAgent()

query = input("Enter research question: ")

result = agent.run(query)

print("\nResearch Result:\n")
print(result)
