import unittest
from concurrent.futures import CancelledError
from threading import Event
from time import sleep
from worker_pool import run_batch


class PoolTests(unittest.TestCase):
    def test_order_and_parity(self):
        self.assertEqual(run_batch(abs, iter([-5, 2, 0, -1, 7, 2]), workers=2),
                         [5, 2, 0, 1, 7, 2])

    def test_empty(self):
        self.assertEqual(run_batch(abs, [], workers=1), [])

    def test_limits(self):
        for params in ({"workers": 0}, {"workers": 1, "timeout": -1}):
            with self.assertRaises(ValueError):
                run_batch(abs, [], **params)

    def test_failure_stops_admission_and_fresh_pool_recovers(self):
        source = iter([None, 2, 3])
        with self.assertRaises(TypeError):
            run_batch(abs, source, workers=1)
        self.assertEqual(next(source), 3)
        self.assertEqual(run_batch(abs, [-1], workers=1), [1])

    def test_deadline(self):
        with self.assertRaises(TimeoutError):
            run_batch(sleep, [0.1], workers=1, timeout=0.01)

    def test_cancellation_during_admission(self):
        stop = Event()

        def inputs():
            yield 1
            stop.set()
            yield 2
            self.fail("consumed beyond cancellation")

        with self.assertRaises(CancelledError):
            run_batch(abs, inputs(), workers=1, cancel=stop)


if __name__ == "__main__":
    unittest.main()
