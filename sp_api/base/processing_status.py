from __future__ import absolute_import
import six
from enum import Enum


class ProcessingStatus(six.text_type, Enum):
    CANCELLED = u'CANCELLED'
    DONE = u'DONE'
    FATAL = u'FATAL'
    IN_PROGRESS = u'IN_PROGRESS'
    IN_QUEUE = u'IN_QUEUE'
