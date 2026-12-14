from openai import OpenAI
client = OpenAI(api_key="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")
while True:
    q = input("You: ")
    if q.lower() in ["exit", "quit"]: break
    r = client.responses.create(model="gpt-5.6-luna", input=q)
    print("AI:", r.output_text)