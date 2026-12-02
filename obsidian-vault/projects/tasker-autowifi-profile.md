---
cssclasses: project-note
tags: [android, wifi, automation, tasker, profile]
---

# 📱 Android Auto Wi-Fi Profile (No Manual Action Required)

## 🎯 Goal
Tablet at home → connects to home Wi-Fi. When away, auto-connects to **any open/free public Wi-Fi** without you doing anything.

---

## 🔧 Solution: Tasker Profile (Zero-Tap Automation)

### **Profile: Auto-Open Wi-Fi Connection**

```
Profile: Auto_Open_WiFi
  State: Net → WiFi Connected → Negated (!Connected)

Enter Task: Auto_Connect_Open_WiFi
  1. WiFi → Set WiFi: On
  2. Wait: 0.5 sec
  3. Wifi → Scan
  4. Flash: "Scanning Wi-Fi..." (Optional)
  5. If SSID contains "Free" OR "WiFi" OR "Open"
     - Wifi → Connect to <SSID>
     - WiFi → Set WiFi: On
  6. End If

Exit Task: (Empty - no action needed)
```

---

## 🚀 One-Time Setup (5 Minutes)

### **Step 1: Install Tasker**
```
F-Droid → Search "Tasker" → Install
```

### **Step 2: Enable Permissions**
```
Settings → Apps → Tasker → Permissions
✅ Location (for Wi-Fi scanning)
✅ Notification Access (for auto-start)
```

### **Step 3: Import Profile**
1. Open Tasker → Profiles → "+" 
2. Select "State" → "Net" → "WiFi Connected"
3. Set "Connected" → "No" (negated)
4. Name: `Auto_Open_WiFi`
5. Tap "New Task" → Name: `Auto_Connect`
6. Add Actions as above
7. ✅ Save

---

## ⚙️ Advanced: Always-On Service

### **Profile: Keep_Trying**
```
Profile: Keep_Trying
  Event: System → Device Unboot
  Or: Event → Boot Completed

Enter Task: Keep_WiFi_On
  1. WiFi → Set WiFi: On
  2. Wait: 3 sec
  3. Wifi → Scan
  4. Flash: "Auto-WiFi Ready"

Exit Task: (Empty)
```

---

## 📋 Open Network Auto-Connect (Hotspot Ready)

### **Profile: Open_Network_Reconnect**
```
Profile: Open_Network_Reconnect
  State: Net → Wi-Fi Connected
  State: Net → Internet Available → No

Enter Task: Force_Reconnect
  1. WiFi → Set WiFi: Off
  2. Wait: 2 sec
  3. WiFi → Set WiFi: On
  4. Wifi → Scan
  5. If Connected = False
     - Flash: "No networks found"
     - Wait: 30 sec
     - Go To: Open_Network_Reconnect
  6. End If
```

---

## 🎯 How It Works

| Scenario | What Happens |
|----------|--------------|
| **Home** | Connects to your home Wi-Fi normally |
| **Away, no Wi-Fi** | Detects disconnect → scans → auto-connects to any "Free" network |
| **Public Hotspot** | Auto-joins open networks (Coffee shop, Airport, Mall) |
| **Wi-Fi turns off** | Immediately scans + reconnects |
| **Tablet reboot** | Starts monitoring immediately |

---

## 🔋 Battery Optimization (Important)

To prevent Android from killing Tasker:

1. **Settings → Battery → Battery Optimization**
2. Find "Tasker" → Select "Don't Optimize"

OR

**Tasker Settings → Preferences → Background → Startup → "Ignore Battery Optimizations"**

---

## ✅ Verification

After setup:

```bash
# Test: Turn off Wi-Fi manually
# Should auto-reconnect within 10-15 seconds

# Check in Tasker:
# → Menu → Test Menu → Run All Taskers
# → Look for "Auto_Connect_Open_WiFi" task
```

---

## 🔄 Alternative: Macrodroid (Free)

If Tasker seems complex:

1. **Install Macrodroid** (Free version available)
2. **Trigger:** Wi-Fi Disconnected
3. **Action:** Connect to Wi-Fi Network
4. **Filter:** Network name contains "Free" or "WiFi"
5. **Save**

---

## 📱 For Your Use Case

```
Home: Tablet near router → auto-connects to home Wi-Fi
Out & About: 
  → Enter coffee shop
  → Tablet scans → finds "Free Wi-Fi"
  → Auto-connects → servers stay running
  → You walk in → no manual tap needed
```

**No terminal commands needed. No script to run.** Just install Tasker once and the profile does everything automatically.

---

## 🛠️ Troubleshooting

| Issue | Fix |
|-------|-----|
| Not connecting to open networks | Enable "Location" permission for Tasker |
| Profile not triggering | Check "Ignore Battery Optimizations" |
| Still manual | In Profile → Long press → Copy → Import again |

---

*Zero-touch Wi-Fi automation for continuous server operation*

**Your servers will stay online whether you're at home or anywhere with free Wi-Fi.** 🚀