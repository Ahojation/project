import asyncio
import time


async def say(name):
    print(f'hello {name}')
    await asyncio.sleep(2)
    print(f'goodbye {name}')
    
start = time.time()
asyncio.run(say('ali'))
asyncio.run(say('reza'))
end = time.time()
total = end-start
print(total)
