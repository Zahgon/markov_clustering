"""
Simple togglable printer class
"""


class MessagePrinter(object):
    def __init__(self, enabled):
        self._enabled = enabled

    def enable(self):
        pass

    def disable(self):
        pass

    def print(self, string):
        pass
