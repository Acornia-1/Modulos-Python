#!/usr/bin/env python3

import os
import sys

from dotenv import load_dotenv

load_dotenv()

print(os.getenv("API_KEY"))
print(os.environ['HOME'])