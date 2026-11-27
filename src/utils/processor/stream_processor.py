from mock_events import MOCK_EVENTS


def process_stream(events: list[dict]) -> dict:
    result = {"text": "", "stop_reason": None, "output_tokens": 0, "completed": False}

    for event in events:
        # TODO: implement event processing
        pass

    return result


if __name__ == "__main__":
    result = process_stream(MOCK_EVENTS)
    print(result)
