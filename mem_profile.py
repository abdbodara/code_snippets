import psutil
import os
import sys
import time

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


def memory_usage_psutil():
    process = psutil.Process(os.getpid())
    mem = process.memory_info().rss / float(2 ** 20)
    return '{:.2f} MB'.format(mem)
