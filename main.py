import asyncio
import click
from typing import Any



class CLI:
     def __init__(self):
          self.agent : Agent | None = None

     async def run_single(self):
          async with Agent() as agent:
               self.agent = agent
               self.__process_message(message)
               
     async def __process_message(self , message : str)-> str | None:
          if not self.agent:
               return None

          async for even in self.agent.run(message):
               if event.type==AgentEventType.TEXT_DELTA:
                    content=event.data.get("content", "")
          
     


@click.command()
@click.argument("prompt", required=False)
def main(
    prompt: str | None,
):
    print(prompt)
    cli=CLI()
    
    # messages = [{
    #     "role" : "user" , 
    #     "content" : prompt 
    #  }]
    if prompt:
         asyncio.run(cli.run_single(prompt))


main()