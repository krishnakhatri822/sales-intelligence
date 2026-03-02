# How to Get the CSV Export Link from Google Sheets

This guide explains how to generate the correct public CSV link for your Google Sheet **without using Google Cloud or the Sheets API**.

---

## Step 1: Publish Your Sheet to the Web

1. Open your Google Sheet.
2. Click **File** → **Share** → **Publish to web**.
3. In the dialog:
   - **Link** tab: Choose the sheet (e.g., "Sheet1") or "Entire document".
   - **Embed** tab: Ignore this.
   - Under **Link**, select **Comma-separated values (.csv)** from the dropdown.
   - Click **Publish**.
   - Copy the generated link.

The link will look like:

```
https://docs.google.com/spreadsheets/d/abc123xyz456/export?format=csv&id=abc123xyz456&gid=0
```

---

## Alternative: Build the Link Manually

If you only have the Sheet URL, you can build the CSV link yourself:

### 1. Get the Sheet ID

From the normal edit URL:

```
https://docs.google.com/spreadsheets/d/1ABC-xyz_123AbC456/edit#gid=0
                                  ^^^^^^^^^^^^^^^^^^^^^^^^
                                  This is your Sheet ID
```

### 2. Use This Template

**For the first sheet (default):**
```
https://docs.google.com/spreadsheets/d/SHEET_ID/export?format=csv
```

Replace `SHEET_ID` with your actual ID.

**Example:**
```
https://docs.google.com/spreadsheets/d/1ABC-xyz_123AbC456/export?format=csv
```

---

## Different Sheets (Tabs)

If your data is on a different tab (e.g., "Sales", "Sheet2"), add `&gid=SHEET_GID` to the URL.

### How to Find the Sheet GID

1. Click the tab you want.
2. Look at the URL in your browser; it will end with something like `#gid=123456789`.
3. Use that number as the GID.

**Template:**
```
https://docs.google.com/spreadsheets/d/SHEET_ID/export?format=csv&gid=SHEET_GID
```

**Example for Sheet2 with gid=987654321:**
```
https://docs.google.com/spreadsheets/d/1ABC-xyz_123AbC456/export?format=csv&gid=987654321
```

---

## Important Notes

| Requirement | Details |
|-------------|---------|
| **Public access** | "Publish to web" must be enabled, or the link must be publicly readable. |
| **Headers** | The first row should contain column names (headers). |
| **Refresh** | The CSV reflects current sheet data. No caching for long periods. |
| **No auth** | Anyone with the link can view the CSV. Don't publish sensitive data. |

---

## Add to .env

Once you have the CSV URL, add it to your `.env` file:

```
CSV_SALES_URL=https://docs.google.com/spreadsheets/d/1ABC-xyz_123AbC456/export?format=csv
```
