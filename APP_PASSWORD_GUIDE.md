# How to Generate a Gmail App Password

Gmail requires an **app password** (not your normal login password) when using SMTP or third-party apps with 2-Step Verification enabled.

---

## Step 1: Enable 2-Step Verification

1. Go to [Google Account Security](https://myaccount.google.com/security).
2. Under **Signing in to Google**, click **2-Step Verification**.
3. Follow the prompts to turn it on (e.g., SMS or authenticator app).

---

## Step 2: Create an App Password

1. Go to [App Passwords](https://myaccount.google.com/apppasswords).
   - Or: **Google Account** → **Security** → **2-Step Verification** → **App passwords** (at the bottom).
2. Under **Select app**, choose **Mail** (or **Other** and type "Sales Intelligence").
3. Under **Select device**, choose **Windows Computer** (or **Other** and type your device name).
4. Click **Generate**.
5. A 16-character password will appear (e.g., `abcd efgh ijkl mnop`).
   - Copy it without spaces: `abcdefghijklmnop`.
   - You won't be able to see it again.

---

## Step 3: Add to `.env`

```
EMAIL_ADDRESS=yourname@gmail.com
EMAIL_APP_PASSWORD=abcdefghijklmnop
REPORT_EMAIL_TO=director@company.com
EMAIL_CC=team1@company.com,team2@company.com
```

---

## Notes

| Item | Details |
|------|---------|
| **Use app password only** | Do not use your regular Gmail password for SMTP. |
| **No spaces** | Use the 16-character string without spaces in `.env`. |
| **Revoke if needed** | Go to App Passwords and delete the entry to disable it. |
| **Workspace accounts** | Admin must allow "Less secure app access" or use OAuth if app passwords are blocked. |

---

## Outlook / Microsoft 365

For `@outlook.com`, `@hotmail.com`, or Microsoft 365:

1. Use your Microsoft account password or an app password if 2FA is enabled.
2. Go to [Microsoft Account Security](https://account.microsoft.com/security) → **Advanced security options** → **App passwords**.
