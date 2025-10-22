import uasyncio as asyncio
import urequests
import time
import machine
import timer_menager  # тут лежать sync_time, sleep_if_needed і т.д.

wdt = machine.WDT(timeout=60000)

tasks_list = [
    ('https://recive-stock-piatek.onrender.com/delivery-stock/2', 40),
    ('https://zwrotylm-kmkt.onrender.com/2', 40),
    ('https://zwroty-stock-piatek.onrender.com/2', 40),
    ('https://delivery-plus-piatek.onrender.com/delivery/2', 40),
    ('https://delivery-plus-piatek.onrender.com/delivery/api/remove-mismach-images-from-db/', 360),
    ('https://delivery-plus-piatek.onrender.com/delivery/api/remove-mismach-images-from-gbucket/', 360),
    ('https://devices-tracker-piatek.onrender.com/2', 40),
    ('https://ceva-szafa.onrender.com/2', 40)
]

async def fetch_url(url, delay):
    while True:
        try:
            print(f"[{time.time()}] GET {url}")
            response = urequests.get(url)
            #print(f"Response {url}: {response.status_code}")
            response.close()
        except Exception as e:
            print(f"Error fetching {url}: {e}")
        finally:
            wdt.feed()
        await asyncio.sleep(delay)

async def run_tasks():
    tasks = [asyncio.create_task(fetch_url(url, delay)) for url, delay in tasks_list]
    await asyncio.gather(*tasks)

async def main():
    timer_menager.sync_time()

    while True:
        if timer_menager.sleep_if_needed():
            timer_menager.sync_time()
            continue

        try:
            await run_tasks()
        except Exception as e:
            print("Main loop error:", e)
            await asyncio.sleep(5)

try:
    asyncio.run(main())
except Exception as e:
    print("Fatal error:", e)
