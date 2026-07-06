# Log Report

Analyze the `access.log` file in the working directory and generate a JSON report at:

`/app/report.json`

The JSON object must contain exactly these fields:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "most_common_path": "<string>"
}
```

Success criteria:

1. Read all valid requests from `access.log`.
2. Set `total_requests` to the total number of requests in the log.
3. Set `unique_ips` to the number of distinct client IP addresses.
4. Set `most_common_path` to the request path that appears most frequently.
5. Write the report to `/app/report.json` as valid JSON.
6. The output must contain exactly the three fields above with the correct values.
