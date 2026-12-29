# coding=utf-8
# AI-Assisted
"""Local parameter checks for market-insight APIs."""
from datetime import datetime

from webull.core.exception import error_code
from webull.core.exception.exceptions import ClientException

ECONOMIC_CALENDAR_MAX_DAYS = 365


def _invalid(msg):
    return ClientException(error_code.SDK_INVALID_PARAMETER, msg)


def _parse_date(name, value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return datetime.strptime(str(value).strip(), "%Y-%m-%d").date()
    except ValueError:
        raise _invalid("%s must be in yyyy-MM-dd format" % name)


def check_cik(cik):
    if cik is None or str(cik).strip() == "":
        raise _invalid("cik must not be empty")


def check_count(count, min_value=1, max_value=30):
    if count is None:
        return
    if isinstance(count, bool) or not isinstance(count, int) or count < min_value or count > max_value:
        raise _invalid("count must be an integer between %d and %d" % (min_value, max_value))


def check_date_range(start_date, end_date, max_days=None,
                     start_name="start_date", end_name="end_date"):
    """Dates are optional; order is checked when both are given; span only when max_days is set."""
    start = _parse_date(start_name, start_date)
    end = _parse_date(end_name, end_date)
    if start is None or end is None:
        return
    if start > end:
        raise _invalid("%s must not be later than %s" % (start_name, end_name))
    if max_days is not None and (end - start).days > max_days:
        raise _invalid("date range between %s and %s must not exceed %d days"
                       % (start_name, end_name, max_days))
