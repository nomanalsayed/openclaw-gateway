import json
import os

path = os.path.expanduser('~/.openclaw/openclaw.json')
with open(path, 'r') as f:
    config = json.load(f)

config['gateway']['bind'] = 'loopback'
config['gateway']['tailscale']['mode'] = 'serve'

with open(path, 'w') as f:
    json.dump(config, f, indent=2)
