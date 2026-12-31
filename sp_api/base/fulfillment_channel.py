from __future__ import absolute_import
import six
from enum import Enum


class FulfillmentChannel(six.text_type, Enum):
    AFN = u'AFN'
    MFN = u'MFN'
