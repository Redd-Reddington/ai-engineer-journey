# asyncio provides Python's async functionality
import asyncio

# Used to measure execution time
import time


# ==================================================
# SIMULATE AN API REQUEST
# ==================================================
#
# async means this function can pause
# while waiting for something else.
#
# In real life, the wait is usually:
# - API responses
# - database queries
# - file downloads
#
# Here we simulate a server response with sleep().
#
async def fake_request(name, seconds):

    print(f"start  {name}")

    # Pause this task without blocking
    # other async tasks.
    #
    # Pretend we're waiting for:
    # - a web server
    # - a database
    # - an API
    #
    await asyncio.sleep(seconds)

    print(f"finish {name}")

    return f"{name} done"


# ==================================================
# SEQUENTIAL EXECUTION
# ==================================================
#
# Tasks run one after another.
#
# A waits
#   ↓
# B waits
#   ↓
# C waits
#
# Total time:
#
# 1s + 1s + 1s = ~3 seconds
#
async def sequential():

    start = time.perf_counter()

    a = await fake_request("A", 1)

    b = await fake_request("B", 1)

    c = await fake_request("C", 1)

    print("\n" + "=" * 40)
    print("Sequential Results")
    print("=" * 40)

    print(
        a,
        b,
        c,
        f"-> {time.perf_counter() - start:.1f}s"
    )


# ==================================================
# CONCURRENT EXECUTION
# ==================================================
#
# asyncio.gather()
#
# Starts all tasks together.
#
# A
# B
# C
#
# all start at the same time.
#
# Total time:
#
# ~1 second
#
# instead of
#
# ~3 seconds
#
async def concurrent():

    start = time.perf_counter()

    results = await asyncio.gather(

        fake_request("A", 1),

        fake_request("B", 1),

        fake_request("C", 1),
    )

    print("\n" + "=" * 40)
    print("Concurrent Results")
    print("=" * 40)

    print(
        results,
        f"-> {time.perf_counter() - start:.1f}s"
    )


# ==================================================
# RUN BOTH DEMOS
# ==================================================

print("\n" + "=" * 40)
print("Sequential Demo")
print("=" * 40)

asyncio.run(sequential())

print("\n" + "=" * 40)
print("Concurrent Demo")
print("=" * 40)

asyncio.run(concurrent())