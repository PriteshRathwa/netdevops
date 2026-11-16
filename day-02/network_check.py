
import subprocess

target = "192.168.1.1"

result = subprocess.run(
    ["ping", "-c", "4", target],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print(f"{target} is reachable")
else:
    print(f"{target} is unreachable")

print(result.stdout)

