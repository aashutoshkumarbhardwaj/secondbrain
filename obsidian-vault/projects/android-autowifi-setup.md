---
cssclasses: project-note
tags: [android, wifi, automation, script]
---

# 📱 Auto Wi-Fi Reconnect Script for Android (Termux)

## 🎯 Goal
Auto-connect to saved/free Wi-Fi networks without manual taps. Keeps background servers running.

---

## 🔧 Requirements

| Tool | Install Command |
|------|-----------------|
| **Termux** | From F-Droid (not Play Store) |
| **Termux:API** | Plugin in Termux |
| **rootless** | No root required (uses `termux-wifi-enable`) |

---

## 🚀 One-Time Setup

```bash
# 1. Install Termux + Termux:API plugin
# 2. Open Termux and run:

pkg update && pkg upgrade -y
pkg install termux-api wifiutils -y

# 3. Enable location (required for Wi-Fi scanning):
# Settings → Location → App permissions → Termux → Allow
```

---

## 📜 Auto-WiFi Script (`~/autowifi.sh`)

```bash
#!/data/data/com.termux/files/usr/bin/bash

# Auto Wi-Fi reconnect script
# Saves & connects to known networks

while true; do
    # Check if connected to internet
    ping -c1 8.8.8.8 >/dev/null 2>&1
    
    if [ $? -ne 0 ]; then
        echo "$(date): No internet, scanning Wi-Fi..."
        
        # Enable Wi-Fi
        termux-wifi-enable true
        
        # Scan and connect
        termux-wifi-scan | while read ssid; do
            case "$ssid" in
                *"Free Wi-Fi"*)
                    termux-wifi-enable true
                    am broadcast --es "networkSSID" --es "category" "connect"
                    ;;
                *"YourSSID"*)
                    am broadcast --es "networkSSID" --es "category" "connect"
                    ;;
            esac
            break
        done
    fi
    
    sleep 30  # Check every 30 seconds
done
```

---

## ⚙️ Run in Background

```bash
# Make executable
chmod +x ~/autowifi.sh

# Run in background (continues after screen off)
nohup bash ~/autowifi.sh > ~/wifi.log 2>&1 &
echo $! > ~/autowifi.pid
```

---

## 🔄 Auto-Reconnect Service

Create `~/autowifi-service.sh`:

```bash
#!/data/data/com.termux/files/usr/bin/bash

# Start autowifi in background
nohup bash ~/autowifi.sh > ~/wifi.log 2>&1 &

# Monitor and restart if crashed
while true; do
    if ! pgrep -f "autowifi.sh" > /dev/null; then
        echo "$(date): Restarted autowifi"
        nohup bash ~/autowifi.sh > ~/wifi.log 2>&1 &
    fi
    sleep 60
done
```

---

## 📱 Tasker Alternative (No Root)

If you prefer Tasker:

1. **Install Tasker** (paid app)
2. **Profile:** `State → Net → Wi-Fi Connected` → `!Connected`
3. **Task:** `Code → Run Shell` → `termux-wifi-enable true`
4. **Add:** `Wait 5 sec` → `Scan Wi-Fi` → `Connect to known SSID`

---

## 🔋 Keep Screen On (For Background Servers)

Use **Keep Alive** app (F-Droid):
- Prevents sleep while servers run
- Battery-friendly when charging

---

## ✅ Verification

```bash
# Check if script running
ps aux | grep autowifi

# View logs
cat ~/wifi.log

# Test reconnect
termux-wifi-disable
termux-wifi-enable true
```

---

## 💡 Notes

- Works with open networks (coffee shops, airports)
- Uses SSID names to auto-connect
- Runs even when screen locked
- No root required

---

## 🚀 Mobile Server Continuity

When you turn off mobile data/Wi-Fi:

1. Script detects no internet
2. Auto-scans & connects to known SSID
3. Server on port 7860/8000 resumes
4. You can SSH/VNC remotely if needed

---

*For: Continuous Firecrwaler/Meta Ads server operation on the go*