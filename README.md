# icalcreate

A CLI tool to create `.ics` calendar files and Google Calendar links.

## Installation

```bash
pip install icalcreate
```

Or install dependencies directly:

```bash
pip install icalendar pytz
```

## Usage

```bash
ical -t "Event Title" --time "2024-12-25 14:00" [-d 1h] [options]
```

If no duration is given, events last one hour (all-day events, one day).

### Required Arguments

| Argument | Description |
|----------|-------------|
| `-t, --title` | Event title |
| `--time` | Start time (e.g., "2024-12-25 14:00"), or only a date (e.g., "2024-12-25") for an [all-day event](#all-day-events) |

### Optional Arguments

| Argument | Description |
|----------|-------------|
| `-d, --duration` | Duration (e.g., "1h", "30m", "1h30m"). Default: 1h, or 1 day for [all-day events](#all-day-events) |
| `-l, --location` | Event location |
| `-n, --notes` | Event notes/description |
| `-u, --url` | Event URL |
| `-z, --timezone` | Time zone (default: UTC) |
| `-a, --alert` | Alert before event (can be used multiple times) |
| `-o, --output` | Output file name (default: `<title>.ics`) |
| `--google` | Generate and print Google Calendar URL |

## Examples

### Basic event
```bash
icalcreate -t "Team Meeting" --time "2024-12-25 14:00" -d 1h
```

### Event with location and notes
```bash
icalcreate -t "Conference" --time "2024-12-25 09:00" -d 2h30m \
    -l "Room 101" -n "Quarterly review meeting" -o conference.ics
```

### Event with multiple alerts
```bash
icalcreate -t "Important Call" --time "2024-12-25 10:00" -d 30m \
    --alert 15m --alert 5m --alert 1h
```

### Event with timezone
```bash
icalcreate -t "Webinar" --time "2024-12-25 15:00" -d 1h \
    -z "America/New_York"
```

### All-day event
Give a date without a time to create an all-day event. It lasts one day unless a duration is given:
```bash
icalcreate -t "Holiday" --time "2024-12-25"
icalcreate -t "Trip" --time "2024-12-27" -d 3d
```

### Generate Google Calendar link
```bash
icalcreate -t "Quick Sync" --time "2024-12-25 11:00" -d 15m --google
```

## Duration Format

- `30m` - 30 minutes
- `1h` - 1 hour
- `1h30m` - 1 hour 30 minutes
- `2d` - 2 days
- `90` - 90 minutes (plain number)

## All-Day Events

When `--time` holds only a date (`YYYY-MM-DD`, `DD/MM/YYYY` or `MM/DD/YYYY`), the event is an all-day event:

- The duration is optional and defaults to one day. If given, it must be a whole number of days (e.g. `1d`, `3d`, `48h`).
- The time zone (`-z`) does not apply: the event covers the same dates in every time zone.
- As the iCalendar format requires, the end date in the `.ics` file is exclusive: a one-day event on 2024-12-25 is
  written with `DTSTART;VALUE=DATE:20241225` and `DTEND;VALUE=DATE:20241226`, and calendars show it on the 25th only.

## Time Zones

Use standard IANA time zone names:
- `UTC`
- `America/New_York`
- `America/Los_Angeles`
- `Europe/London`
- `Europe/Paris`
- `Asia/Tokyo`

## Running as a Module

```bash
python -m icalcreate -t "Event" --time "2024-12-25 14:00" -d 1h
```

## License

AGPL3