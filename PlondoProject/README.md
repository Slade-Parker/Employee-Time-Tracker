# TimeClock — Local Setup

A self-contained employee time tracking app. No build step, no dependencies.

## Quick Start

### Option A — Python (recommended, built into macOS/Linux/Windows)
```bash
python3 serve.py
```
Then open: http://localhost:8080

### Option B — Run directly in browser
Just double-click `index.html` to open it in your browser.
(Note: localhost is better for localStorage persistence across sessions.)

### Option C — Node.js one-liner
```bash
npx serve . -p 8080
# or
npx http-server . -p 8080
```

---

## Accounts

| Name        | PIN  | Role  |
|-------------|------|-------|
| Alex Rivera | 1234 | User  |
| Jordan Lee  | 5678 | User  |
| Sam Chen    | 9012 | User  |
| Admin       | 0000 | Admin |

To add/change users, edit the `USERS` array in `index.html`.

## Features
- PIN-based login per employee
- Live clock-in timer
- Session history per user
- Admin dashboard: live status, daily stats, full records log
- Data persists via localStorage (stays after page refresh)
