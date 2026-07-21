import asyncio
import time



async def say(name):
    print(f'hello {name}')
    await asyncio.sleep(2)
    print(f'goodbye {name}')


async def main():
    a = asyncio.create_task(say('ali'))
    b = asyncio.create_task(say('reza'))
    c = asyncio.create_task(say('abas'))
    d = asyncio.create_task(say('alireza'))
    e = asyncio.create_task(say('aliabas'))
    await a
    await b
    await c 
    await d 
    await e

start = time.time()
asyncio.run(main())
end = time.time()
total = end - start
print(total)