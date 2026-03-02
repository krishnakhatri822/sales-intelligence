# Intelligence Layer: Week-over-Week Comparison

The system stores last week's analysis and passes it to OpenAI as comparison context. This improves executive insight by surfacing trends and momentum that single-week snapshots miss.

---

## How It Works

1. **After each successful run**: The full analysis is saved to `data/last_analysis.json`.
2. **On the next run**: The system loads last week's summary if it exists.
3. **OpenAI prompt**: When last week's summary is available, the prompt instructs the model to include:
   - **Week-over-week changes** – what improved or declined vs. last week
   - **Growth or decline signals** – emerging trends (new risks, recovering segments)
   - **Momentum trends** – acceleration, deceleration, or stabilization

---

## How This Improves Executive Insight

| Without WoW Context | With WoW Context |
|--------------------|------------------|
| "Revenue is $50K." | "Revenue is $50K, up 12% from last week's $45K; momentum improving." |
| "Pipeline looks healthy." | "Pipeline improved from 3 at-risk deals last week to 1 this week." |
| "Some regions underperforming." | "North region declined 15% WoW; South recovered from last week's dip." |

Executives see **trends** and **momentum**, not just point-in-time snapshots. That enables:

- **Faster decisions** – "Is this a blip or a trend?" is answered with context.
- **Earlier risk detection** – Declining metrics are flagged with comparison to prior week.
- **Clearer priorities** – Actions can focus on improving vs. last week rather than guessing direction.
- **Better forecasting** – Momentum trends (accelerating, decelerating, stable) inform outlooks.

---

## File Layout

```
data/
└── last_analysis.json   # { "summary": "...", "saved_at": "..." }
```

The `data/` folder is created automatically. `data/` is listed in `.gitignore` by default; remove it if you want to version control analysis history.
