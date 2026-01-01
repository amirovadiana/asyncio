import aiohttp
import asyncio

from more_itertools import chunked
from models import init_orm, close_orm, DbSession, CharactersPeople

MAX_REQUESTS = 5


async def get_people(person_id, session):
    response = await session.get(f'https://swapi.py4e.com/api/people/{person_id}/')
    json_data = await response.json()
    return json_data


async def insert_results(people_list: list[dict]):
    async with DbSession() as session:
        orm_objects = [CharactersPeople(birth_year=people.get('birth_year'),
                                        eye_color=people.get('eye_color'),
                                        gender=people.get('gender'),
                                        hair_color=people.get('hair_color'),
                                        homeworld=people.get('homeworld'),
                                        mass=people.get('mass'),
                                        name=people.get('name'),
                                        skin_color=people.get('skin_color')) for people in people_list]
        session.add_all(orm_objects)
        await session.commit()


async def main():
    await init_orm()
    async with aiohttp.ClientSession() as http_session:
        for chunk in chunked(range(1, 101), MAX_REQUESTS):
            coros = [get_people(person_id, http_session) for person_id in chunk]
            results = await asyncio.gather(*coros)
            insert_task = asyncio.create_task(insert_results(results))
    tasks = asyncio.all_tasks()
    current_task = asyncio.current_task()
    tasks.remove(current_task)
    for task in tasks:
        await task
    await close_orm()


# async def main():
#     await init_orm()
#     async with aiohttp.ClientSession() as http_session:
#         for chunk in chunked(range(1, 101), MAX_REQUESTS):
#             coros = [get_people(person_id, http_session) for person_id in chunk]
#             results = await asyncio.gather(*coros)
#             insert_task = asyncio.create_task(insert_results(results))
#     tasks = asyncio.all_tasks()
#     current_task = asyncio.current_task()
#     tasks.remove(current_task)
#     for task in tasks:
#         await task
#     await close_orm()


main_coro = main()
asyncio.run(main_coro)
