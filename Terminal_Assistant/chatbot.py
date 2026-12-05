import re
import json
from pathlib import Path


def load_responses():
    """Load predefined responses from the JSON file."""

    response_file = Path(__file__).with_name("responses.json")

    try:
        with response_file.open("r", encoding="utf-8") as file:
            responses = json.load(file)

        if not isinstance(responses, dict):
            raise ValueError("The JSON file must contain a dictionary.")

        required_keys = [
            "greeting",
            "identity",
            "help",
            "thanks",
            "goodbye",
            "unknown"
        ]

        for key in required_keys:
            if key not in responses:
                raise ValueError(f"Missing response key: {key}")

        return responses

    except FileNotFoundError:
        print("Error: responses.json could not be found.")
        return None

    except json.JSONDecodeError:
        print("Error: responses.json contains invalid JSON.")
        return None

    except (OSError, ValueError) as error:
        print(f"Error loading responses: {error}")
        return None


def get_response(intent, responses):
    """Retrieve the appropriate response for a recognized intent."""

    return responses.get(intent, responses["unknown"])


def normalize_input(user_input):
    """Clean and standardize the user's input."""

    user_input = user_input.lower()
    user_input = user_input.strip()
    user_input = re.sub(r"[^\w\s]", "", user_input)
    user_input = re.sub(r"\s+", " ", user_input)

    return user_input


def recognize_intent(user_input):
    """Identify the user's intention from their input."""

    intents = {
        "greeting": r"\b(hello|hi|hey|good morning|good afternoon|good evening)\b",
        "identity": r"\b(who are you|what are you|your name)\b",
        "help": r"\b(help|what can you do|your functions|your features)\b",
        "thanks": r"\b(thank you|thanks|appreciate it)\b",
        "provide_name": r"\b(my name is|i am|im|call me)\b",
        "ask_name": r"\b(what is my name|whats my name|do you remember my name)\b",
        "goodbye": r"\b(bye|goodbye|exit|quit)\b"
    }

    for intent, pattern in intents.items():
        if re.search(pattern, user_input):
            return intent

    return "unknown"


def process_message(user_input):
    """Process the user's message and identify their intent."""

    cleaned_input = normalize_input(user_input)
    intent = recognize_intent(cleaned_input)

    return intent


def extract_name(user_input):
    """Extract the user's name from their introduction."""

    patterns = [
        r"my name is ([a-zA-Z]+)",
        r"i am ([a-zA-Z]+)",
        r"im ([a-zA-Z]+)",
        r"call me ([a-zA-Z]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, user_input)

        if match:
            return match.group(1).capitalize()

    return None


def main():
    """Start and manage the terminal assistant."""

    responses = load_responses()

    if responses is None:
        print("Terminal Assistant could not start. Please check the response file.")
        return

    conversation_state = {
        "user_name": None,
        "messages_exchanged": 0
    }

    print("====================================")
    print("       TERMINAL ASSISTANT")
    print("====================================")
    print("Hello! I'm your personal terminal assistant.")
    print("Type 'help' to see what I can do.")
    print("Type 'bye' to end the conversation.")

    while True:
        try:
            user_input = input("\nYou: ")

            if not user_input.strip():
                print("Assistant: Please enter a message. I'm listening.")
                continue

            conversation_state["messages_exchanged"] += 1

            intent = process_message(user_input)

            if intent == "provide_name":
                user_name = extract_name(normalize_input(user_input))

                if user_name:
                    conversation_state["user_name"] = user_name
                    response = f"Nice to meet you, {user_name}!"
                else:
                    response = "I couldn't identify your name. Please try again."

            elif intent == "ask_name":
                if conversation_state["user_name"]:
                    response = (
                        f"Your name is {conversation_state['user_name']}."
                    )
                else:
                    response = (
                        "I don't know your name yet. Please introduce yourself."
                    )

            else:
                response = get_response(intent, responses)

            print(f"Assistant: {response}")

            if intent == "goodbye":
                print(
                    f"Messages exchanged: "
                    f"{conversation_state['messages_exchanged']}"
                )
                break

        except KeyboardInterrupt:
            print("\nAssistant: Conversation interrupted. Goodbye!")
            break

        except EOFError:
            print("\nAssistant: Input stream closed. Goodbye!")
            break


if __name__ == "__main__":
    main()