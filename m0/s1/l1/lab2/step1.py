# whoami.py
import platform, os, subprocess, sys

print("OS:", platform.system())
print("my PID:", os.getpid())   # the OS's unique ID for THIS running process

# (b) start a child process that prints a message:
child = subprocess.Popen([sys.executable, "-c", "print('child reporting in')"])
print("child PID:", child.pid)  # the child's own, different PID
child.wait()                    # NEW->...->TERMINATED: wait until it's done
print("child terminated")       # confirmed finished
