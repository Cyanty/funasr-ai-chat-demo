import os
import json

from client.dify_client import ChatClient
from dotenv import load_dotenv

load_dotenv()


def chat_start(query: str):
    chat_client = ChatClient(api_key=os.getenv("DIFY_CHAT_API_KEY"), base_url=os.getenv("DIFY_BASE_URL"))
    response = chat_client.create_chat_message(inputs={},
                                               query=query,
                                               user="abc-123",
                                               response_mode="streaming",
                                               conversation_id=None,
                                               files=None,)
    for line in response.iter_lines():
        if line:
            decoded_line = line.decode('utf-8').replace("data: ", "")
            if not decoded_line or not decoded_line.strip():
                continue
            try:
                decoded_line = json.loads(decoded_line)
            except json.JSONDecodeError:
                continue
            answer = decoded_line.get("answer")
            if decoded_line.get("event") == "message_end":
                answer = {"response": "", "done": True}
                yield f"data: {json.dumps(answer)}\n\n"
            else:
                answer = {"response": answer, "done": False}
                yield f"data: {json.dumps(answer)}\n\n"
