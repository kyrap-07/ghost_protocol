import unittest

from ghost_protocol.core.event_bus import EventBus


class TestEventBus(unittest.TestCase):
    def test_subscriber_receives_data(self):
        bus = EventBus()
        received = []
        bus.subscribe("score_changed", lambda value: received.append(value))
        bus.publish("score_changed", value=50)
        self.assertEqual(received, [50])

    def test_unsubscribe_stops_delivery(self):
        bus = EventBus()
        received = []

        def handler(value):
            received.append(value)

        bus.subscribe("x", handler)
        bus.unsubscribe("x", handler)
        bus.publish("x", value=1)
        self.assertEqual(received, [])

    def test_publish_with_no_subscribers_is_safe(self):
        bus = EventBus()
        bus.publish("nobody_listening", value=1)  # should not raise

    def test_duplicate_subscription_ignored(self):
        bus = EventBus()
        received = []

        def handler(value):
            received.append(value)

        bus.subscribe("x", handler)
        bus.subscribe("x", handler)
        bus.publish("x", value=1)
        self.assertEqual(received, [1])


if __name__ == "__main__":
    unittest.main()