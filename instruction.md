There is an Apache access log at `/app/access.log`. Analyze the traffic and write a JSON summary report to `/app/report.json`.

Success criteria:

1. Create the file `/app/report.json`.
2. Ensure `/app/report.json` is not empty.
3. Ensure `/app/report.json` is valid JSON containing these exact values:
   - `total_requests`: `6`
   - `unique_ips`: `3`
   - `top_path`: `"/index.html"`
