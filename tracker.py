# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan: For level 1, I will loop for checkins and see if there is a resolution on that day. If there is, then I will add one to a variable I call total_checkins.
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    diff_days = set()
    for item in checkins:
        if item[1] == resolution:
            diff_days.add(item[0])
            
    return len(diff_days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    checkin_dates = set()

    for item in checkins:
        day, item_resolution = item
        if item_resolution == resolution:
            checkin_dates.add(date.fromisoformat(day))

    if not checkin_dates:
        return (0, 0)

    dates = list(checkin_dates)
    dates.sort()

    longest = 0
    streak = 0
    for index in range(len(dates)):
        if index == 0:
            streak = 1
        elif dates[index] == dates[index - 1] + timedelta(days=1):
            streak += 1
        else:
            streak = 1

        longest = max(longest, streak)

    current_day = date.fromisoformat(today)

    if current_day not in checkin_dates:
        current_day -= timedelta(days=1)

    current = 0
    
    while current_day in checkin_dates:
        current += 1
        current_day -= timedelta(days=1)

    return (longest, current)

# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
