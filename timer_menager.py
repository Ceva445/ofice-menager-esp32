import ntptime, time

def sync_time():
    try:
        ntptime.host = "pool.ntp.org"
        ntptime.settime()
    except:
        pass

def get_local_time(offset=2):
    t = time.localtime(time.time() + offset*3600)
    return t

def is_active_time(t):
    year, month, day, hour, minute, second, weekday, yearday = t
    # weekday: 0=Mon ... 6=Sun
    if weekday in (5, 6):  # Sat or Sun
        if hour >= 16 or hour < 6:
            return False
    else:  # Mon-Fri
        if hour >= 22 or hour < 6:
            return False
    return True

def seconds_until_next_morning(t, target_hour=6):
    year, month, day, hour, minute, second, weekday, yearday = t
    if hour < target_hour:
        delta_hours = target_hour - hour
    else:
        delta_hours = 24 - hour + target_hour
    delta_seconds = delta_hours * 3600 - minute * 60 - second
    return delta_seconds

def sleep_if_needed():
    t = get_local_time()
    active = is_active_time(t)
    if active:
        return False
    else:
        sleep_seconds = seconds_until_next_morning(t)
        time.sleep(sleep_seconds)
        return True


