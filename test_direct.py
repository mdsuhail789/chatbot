from backend.main import chat_endpoint, ChatMessage, MessageDict
import sys

with open('debug_output.txt', 'w') as f:
    try:
        payload = ChatMessage(
            message='test',
            history=[MessageDict(role='user', content='hello'), MessageDict(role='assistant', content='hi bob')]
        )
        resp = chat_endpoint(payload)
        f.write("RESPONSE: " + str(resp) + "\n")
    except Exception as e:
        f.write("CRASH: " + repr(e) + "\n")
