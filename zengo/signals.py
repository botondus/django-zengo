# -*- coding: utf-8 -*-
from __future__ import absolute_import

from django.dispatch import Signal


# fired any time a ticket is newly created
# providing_args=["ticket", "context"]
ticket_created = Signal()

# fired upon any change to a ticket beyond its initial creation
# providing_args=["ticket", "updates", "context"]
ticket_updated = Signal()
