import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Create a .env file and add OPENAI_API_KEY="your_key"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_openai(question):
    print("--- Sending question to OpenAI ---")
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": question},
        ],
        temperature=0.7,
    )
    answer = response.choices[0].message.content
    print("--- Received answer ---")
    return answer


if __name__ == "__main__":
    my_question = "In one sentence, what is Retrieval-Augmented Generation?"
    ai_answer = ask_openai(my_question)
    print(f"\nQuestion: {my_question}")
    print(f"Answer: {ai_answer}\n")
