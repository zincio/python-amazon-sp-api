from __future__ import absolute_import
import six
from enum import Enum


class Granularity(six.text_type, Enum):
    HOUR = u'Hour'
    DAY = u'Day'
    WEEK = u'Week'
    MONTH = u'Month'
    YEAR = u'Year'
    TOTAL = u'Total'


class BuyerType(six.text_type, Enum):
    B2B = u'B2B' # Business to business.
    B2C = u'B2C' # Business to customer.
    ALL = u'All' # Both of above


class FirstDayOfWeek(six.text_type, Enum):
    MO = u'Monday'
    SU = u'Sunday'


