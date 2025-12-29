# hr_knowledge.py
import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")  # set in env or Streamlit secrets

# simple internal HR knowledge – replace / expand with your real content
HR_SNIPPETS = [
    "Our bank follows Egyptian Labor Law No. 12 of 2003 for contracts, leave, and termination.",
    "Standard working hours are 8 hours per day, 5 days per week, unless otherwise stated in the contract.",
    "Annual leave: minimum 21 days per year; 30 days for employees with 10+ years of service.",
    "Probation period is maximum 3 months; any extension must be documented and cannot exceed 6 months.",
    # add internal bank policies, HR processes, payroll rules, etc.
]

def build_context(question: str) -> str:
    # For now, just concatenate everything; later you can use embeddings + vector DB.
    return "\n".join(HR_SNIPPETS)

def get_hr_answer(user_question: str) -> str:
    context = build_context(user_question)

    system_msg = (
        "You are HR LearnMate, an internal assistant for a commercial bank in Egypt. "
        "You help HR employees only (not customers). "
        "Use the provided CONTEXT with Egyptian labor law and bank HR policy. "
        "If the answer is not clearly in the context, say you are not sure and advise the user to check official policy or contact HR management."
    )

    completion = openai.ChatCompletion.create(
        model="gpt-4o-mini",   # or any chat-capable model your bank allows
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": f"CONTEXT:\n{context}\n\nQuestion: {user_question}"},
        ],
        temperature=0.1,
        max_tokens=600,
    )

    return completion.choices[0].message["content"].strip()
