import time
import psutil
import os


def get_memory_mb():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / 1024 / 1024


def now():
    return time.time()


def elapsed_time(start_time):
    return time.time() - start_time