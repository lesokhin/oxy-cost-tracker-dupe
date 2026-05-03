# /check-thresholds

Report current threshold proximity across all factors without doing new research. Uses existing data in the factor files.

## Output format

Print a status table from `framework/thresholds.md`:

```
THRESHOLD STATUS — [today's date]

Factor                          Current    Threshold  Proximity  Last assessed
------------------------------ ---------- ---------- ---------- -------------
DAC capture cost ($200 target)  $450/t     $200/t    🟢 Far     YYYY-MM-DD
DAC capture cost ($150 target)  $450/t     $150/t    🟢 Far     YYYY-MM-DD
45Q credit ($130 floor)         $180/t     $130/t    🟡 Appr.   YYYY-MM-DD
45Q credit ($85 floor)          $180/t     $85/t     🟡 Appr.   YYYY-MM-DD
Permian LOE                     $8.11/BOE  $7.00/BOE 🟡 Appr.   YYYY-MM-DD
WTI price ($50 FCF stress)      $65/bbl    $50/bbl   🟢 Far     YYYY-MM-DD
WTI price ($40 breakeven)       $65/bbl    $40/bbl   🟢 Far     YYYY-MM-DD
Solar LCOE                      $60/MWh    $30/MWh   🟡 Appr.   YYYY-MM-DD
Plant 2 capex                   Unknown    <$900M     ⚫ No data  Pending FID
Carbon credit pricing           ~$300/t    $200/t    🟡 Appr.   YYYY-MM-DD
DAC energy intensity            2,650kWh/t 1,800kWh/t 🟢 Far    YYYY-MM-DD

CROSSED: None
```

Then note any factors where last assessed date is >60 days ago — these need a research update.
