# OpenClaw Setup and Connection Progress Report

> [!NOTE]
> This document tracks the setup and optimization of the OpenClaw gateway on the remote host `100.103.129.93`.

## 📍 Target Machine
- **Host**: `noman393@100.103.129.93` (noman393-laptop)
- **OS**: Ubuntu 24.04.4 LTS
- **Status**: Online and reachable via Tailscale.

## ⚙️ Work Completed (2026-03-28)

### 1. SSH Connection Stability
- **Keep-Alives**: Added a configuration to `~/.ssh/config` on the local Mac to prevent timeouts.
  ```ssh
  Host 100.103.129.93
      User noman393
      ServerAliveInterval 60
      ServerAliveCountMax 3
      StrictHostKeyChecking no
  ```
- **Power Management (Remote)**: Disabled auto-suspension to ensure the machine remains connected even when idle.
  - `gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-ac-type 'nothing'`
  - `gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-battery-type 'nothing'`
  - `gsettings set org.gnome.desktop.session idle-delay 0`

### 2. OpenClaw Service Setup
- **Gateway Installation**: Installed the OpenClaw gateway as a persistent systemd user service.
  - Command: `openclaw gateway install`
  - Lifecycle: `openclaw gateway start` (Enables the service at boot).
- **Service Verification**:
  - `openclaw gateway status` -> `RPC probe: ok`.
  - Service listening on `ws://127.0.0.1:18789`.
  - Tailscale serve enabled: `https://noman393-laptop.tail43bbce.ts.net/`.

### 3. Remote Configuration
The remote configuration file (`~/.openclaw/openclaw.json`) has been confirmed with the following gateway parameters:
```json
"gateway": {
    "port": 18789,
    "mode": "local",
    "bind": "loopback",
    "tailscale": {
      "mode": "serve",
      "resetOnExit": false
    }
}
```

### 4. Installed Life-Improving Skills
- **Skills**: `AI News Researcher`, `Free Google Search`, `Stock Tech Analysis`.
- **Details**: Full list and usage instructions are in [skills_inventory.md](file:///Users/noman393/Documents/devlopment/OpenClaw/skills_inventory.md).

## 🔐 Credentials
- **Password**: `6234` (Stored in [readme.md](file:///Users/noman393/Documents/devlopment/OpenClaw/readme.md)).

## 🛠️ Maintenance Commands
If you need to manually restart or check logs remotely:
```bash
# To restart the gateway
openclaw gateway restart

# To check live logs
journalctl --user -u openclaw-gateway.service -f

# To check system health
openclaw doctor
```
