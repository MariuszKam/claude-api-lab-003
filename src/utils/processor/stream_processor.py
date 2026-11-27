from src.mock.mock_events import MOCK_EVENTS


def process_stream(events: list[dict]) -> dict:
    result = {"text": "", "stop_reason": None, "output_tokens": 0, "completed": False}

    for event in events:
        if event["type"] == "content_block_delta":
            result["text"] += event.get("delta", {}).get("text", "")
            result["output_tokens"] += event.get("usage", {}).get("output_tokens", 0)
        elif event["type"] == "message_delta":
            result["stop_reason"] = event.get("delta", {}).get("stop_reason")
            result["output_tokens"] += event.get("usage", {}).get("output_tokens", 0)

    return result


if __name__ == "__main__":
    result = process_stream(MOCK_EVENTS)
    print(result)
