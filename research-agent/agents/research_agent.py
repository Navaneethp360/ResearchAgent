import ollama
from tools.web_search import search_web
from memory.vector_store import VectorStore


class ResearchAgent:

    def __init__(self):
        self.model = "llama3"
        self.max_steps = 4
        self.memory = VectorStore()

    def decide(self, query, context):
        prompt = f"""
You are an autonomous AI research agent.

You can take actions in this format:

1. SEARCH: <search query>
2. ANSWER: <final answer>

Rules:
- Use SEARCH if you need more information
- Use ANSWER if you are confident
- Be concise
- Avoid unnecessary formatting

Context so far:
{context}

User question:
{query}

What is your next action?
"""

        response = ollama.chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"].strip()

    def run(self, query):

        context = ""
        steps = []

        # 🔹 Retrieve memory
        past_knowledge = self.memory.search(query)

        if past_knowledge:
            context += "\n[MEMORY]\n"
            for item in past_knowledge:
                context += item + "\n"
            steps.append("Using past memory...")

        # 🔁 Agent loop
        for step in range(self.max_steps):

            action = self.decide(query, context)

            steps.append(f"[Step {step+1}] {action}")

            action_clean = action.upper()

            # ---- HANDLE SEARCH ----
            if "SEARCH" in action_clean:

                # Extract query safely
                if "SEARCH:" in action:
                    search_query = action.split("SEARCH:")[-1].strip()
                else:
                    search_query = action.replace("SEARCH", "").replace(":", "").strip()

                steps.append(f"Searching: {search_query}")

                results = search_web(search_query)

                observation = ""
                for r in results:
                    observation += f"""
Title: {r['title']}
Snippet: {r['snippet']}
"""

                # Add to context
                context += f"\n[SEARCH QUERY] {search_query}\n{observation}"

                # 🔹 Store in memory
                self.memory.add(search_query, observation)

            # ---- HANDLE ANSWER ----
            elif "ANSWER" in action_clean:

                if "ANSWER:" in action:
                    final_answer = action.split("ANSWER:")[-1].strip()
                else:
                    final_answer = action.replace("ANSWER", "").replace(":", "").strip()

                steps.append("Final answer generated.")

                # 🔹 Store final answer
                self.memory.add(query, final_answer)

                return {
                    "answer": final_answer,
                    "steps": steps
                }

            # ---- INVALID ----
            else:
                return {
                    "answer": f"Invalid response from agent: {action}",
                    "steps": steps
                }

        return {
            "answer": "Max steps reached without final answer.",
            "steps": steps
        }
