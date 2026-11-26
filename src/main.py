import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-3.0",
    messages=[
        {
            "role": "user",
            "content": "Hey Claude, my name is Mariusz. Can you tell me a joke about programming?",
        },
    ],
    max_tokens_to_sample=100,
)
