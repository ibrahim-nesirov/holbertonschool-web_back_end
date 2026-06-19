#!/usr/bin/env python3
'''
Module with a coroutine that spawns multiple wait_random coroutines
concurrently and returns the list of delays in ascending order.
'''
import asyncio
from typing import List

wait_random = __import__('0-basic_async_syntax').wait_random


async def wait_n(n: int, max_delay: int) -> List[float]:
    '''
    Spawns wait_random n times with the specified max_delay.

    Args:
        n (int): the number of times to spawn wait_random.
        max_delay (int): the maximum delay for wait_random.

    Returns:
        List[float]: the list of all the delays, in ascending order.
    '''
    delays: List[float] = []
    tasks = [asyncio.create_task(wait_random(max_delay)) for _ in range(n)]

    for task in asyncio.as_completed(tasks):
        delay = await task
        delays.append(delay)

    return delays
