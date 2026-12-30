# datetime-examples

30 practical examples demonstrating Python's datetime module.

## Module Used

| Module | Purpose |
|---|---|
| datetime | Creates, formats, parses and manipulates dates, times and durations. |

Part of Python's standard library. No external installation required.

## Beginner Examples (01–10)

| # | Example | Purpose |
|---|---|---|
| 01 | Current datetime | Retrieve the current date and time |
| 02 | Today's date | Retrieve the current date |
| 03 | Create date | Construct a specific calendar date |
| 04 | Create time | Construct a specific time |
| 05 | Date components | Access datetime attributes |
| 06 | Format datetime | Convert datetime objects into strings |
| 07 | Parse datetime | Convert strings into datetime objects |
| 08 | Add days | Calculate a future date |
| 09 | Subtract days | Calculate a past date |
| 10 | Deadline countdown | Calculate the difference between dates |

## Intermediate Examples (11–20)

| # | Example | Purpose |
|---|---|---|
| 11 | Weekday | Retrieve numeric and named weekdays |
| 12 | Compare dates | Compare dates using conditional statements |
| 13 | Elapsed time | Calculate duration between two datetimes |
| 14 | Replace datetime | Create modified datetime objects |
| 15 | Combine datetime | Combine separate date and time objects |
| 16 | Unix timestamp | Convert datetime into epoch seconds |
| 17 | From timestamp | Convert epoch seconds into datetime |
| 18 | ISO formatting | Generate standardized datetime strings |
| 19 | Parse ISO | Convert ISO strings into datetime objects |
| 20 | UTC time | Retrieve local and UTC time |

## Intermediate Takeaways

- Datetime objects are immutable.
- Methods can return new objects without modifying originals.
- Date comparisons support conditional logic.
- Unix timestamps represent the same instant worldwide.
- ISO 8601 provides standardized datetime formatting.
- UTC provides a common reference time for distributed systems.


## Key Takeaways

- datetime objects represent dates and times.
- Attributes retrieve individual components of an object.
- strftime() converts datetime objects into formatted strings.
- strptime() parses strings into datetime objects.
- timedelta represents a duration.
- Subtracting two dates produces a timedelta object.