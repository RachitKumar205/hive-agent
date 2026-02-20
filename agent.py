import time 
import os

agent_id = os.getenv("HIVE_AGENT_ID", "unknown")
deployment_id = os.getenv("HIVE_DEPLOYMENT_ID", "unknown")

print(f"[hive] agent_id={agent_id} deployment_id={deployment_id}", flush=True)
print("[hive] starting up...", flush=True)

i = 0
while True:
    print(f"[hive] heartbeat {i}", flush=True)
    i += 1
    time.sleep(5)
