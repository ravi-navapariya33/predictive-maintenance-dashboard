# Power BI Desktop report build guide

1. Run `python pipeline.py` to generate `data/condition_metrics.csv`.
2. In Power BI Desktop, Get Data > Text/CSV, select that CSV and name the table `condition_metrics`. In Power Query set timestamp to Date/Time/Timezone, machine_id and risk_status to Text, numeric sensor and projection columns to Decimal Number, operating_hours to Whole Number. Apply changes. For time charts, duplicate timestamp and convert to Date/Time (UTC).
3. Create the measures in `measures.dax` one at a time (Modeling > New measure).
4. Create cards for Total Readings, Critical Readings, Watch Readings, Critical Rate. Add a machine_id slicer and timestamp slicer. Add line charts of temperature_c and projected_temp_6h by timestamp, and vibration_mm_s and projected_vibration_6h by timestamp; use machine_id as a slicer and set numeric aggregations to Average. Add a stacked bar chart of reading count by machine_id and risk_status. Add a table with machine, timestamp, risk and sensor values. Filter latest timestamp for a current-condition view. Import `theme.json` via View > Themes > Browse for themes.
5. Save as a .pbix file and optionally export a screenshot for the repository.

The package includes a working browser dashboard generator, CSV generator, SQL, DAX and theme. A native Power BI PBIX is not included and must be created in Power BI Desktop. No claim is made that a PBIX has been executed or verified.
