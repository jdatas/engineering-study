import os
import sys

print("Python 실행 경로:", sys.executable)
print("현재 프로세스:", os.getpid())
print("부모 프로세스:", os.getppid())
print("현재 작업경로:", os.getcwd())