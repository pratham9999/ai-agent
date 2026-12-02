from __future__ import annotations
from typing import AsyncGenerator
from agent.events import AgentEvent,AgentEventType
from client.llm_client import LLMClient
from client.response import StreamEventType


class Agent:
    def __init__(self):
        self.client= LLMClient()

    async def run(self, message : str):

        yield AgentEvent.agent_start(message)

        final_response: str | None = None
        async for event in self._agentic_loop(message):
              yield event
              if event.type == AgentEventType.TEXT_COMPLETE:
                   final_response=event.data.get("content")

              
        yield AgentEvent.agent_end(final_response)

    async def _agentic_loop(self, message: str)-> AsyncGenerator[AgentEvent , None]:
        messages =[{"role" : "user" , "content" : message }]
        response_text=""  
        async for event in self.client.chat_completion(messages , True):  
                if event.type==StreamEventType.TEXT_DELTA:
                     content=event.text_delta.content if event.text_delta else ""
                     response_text+=content
                     yield AgentEvent.text_delta(content)
                elif event.type==StreamEventType.ERROR:
                     yield AgentEvent.agent_error(event.error or "unkown error occured")

        if response_text:
             yield AgentEvent.text_completed(response_text)

    async def __aenter__(self)->Agent:
        return self 

    async def __aexit__(self, exc_type, exc, tb)->None:
         if self.client:
              await self.client.close()
              self.client = None 