# 1st-Level IT Support — Standard Troubleshooting Runbook

Quick-reference diagnostic checklists for common Tier-1 user tickets, including Tier-2 escalation criteria.

---

## 1. Ticket: "My Wi-Fi is connected, but nothing will load"
**Initial Triage Questions:**
* Are other devices (e.g., work phone) having the same issue, or is it isolated to this laptop?
* Is the company VPN currently active or stuck connecting?

**Step-by-Step Resolution:**
1. **Verify physical/wireless adapter state:** Toggle Wi-Fi off and back on; confirm the user is on the corporate SSID (not a guest or captive-portal network).
2. **Test basic connectivity vs. DNS:**
   * Ping gateway/external IP (`ping 8.8.8.8`) to test raw internet reachability.
   * Ping domain name (`ping google.com`) to isolate DNS resolution failures.
3. **Flush local DNS & renew lease:**
   * **Windows:** `ipconfig /flushdns` followed by `ipconfig /release` and `ipconfig /renew`
   * **macOS:** `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`
4. **Check VPN client:** Disconnect and reconnect the VPN client; verify split-tunnel or proxy settings haven't blocked local traffic.

**When to Escalate to Tier-2 / Network Ops:**
* Multiple users in the same office/floor report identical packet loss or DNS timeouts, or `tracert` drops at an internal firewall/gateway IP.

---

## 2. Ticket: "Internal web app shows a 403 / Bad Request or won't load"
**Step-by-Step Resolution:**
1. **Reproduce in an Incognito/Private window** to rule out stale session cookies or corrupted browser cache.
2. **Verify user permissions & group membership** in Microsoft 365 / Entra ID / Google Workspace Admin Console.
3. **Check system clock sync:** Ensure the device's date and time are set to automatic (clock drift breaks SSO/SAML authentication tokens).
4. **Clear site data** and have the user sign back in via SSO.

**When to Escalate to Application Support / Engineering:**
* Issue persists across Incognito mode and a second browser with confirmed valid permissions—attach browser console error codes, timestamp, and affected user ID to the Jira/Zendesk ticket.

---

## 3. Ticket: "Locked out of account / New phone for MFA"
**Step-by-Step Resolution:**
1. **Verify user identity** per company security policy (secondary verification via manager confirmation or HR-registered phone number) before making any account changes.
2. **Check sign-in logs** for repeated failed attempts or unfamiliar IP locations (rule out account compromise before unlocking).
3. **Reset MFA method** in the admin portal and walk the user through re-registering their authenticator app.
4. **Confirm access** by having the user log into email/SSO while still on the call/chat.
