import unittest
import types
import numpy as np
import main


class TestMain(unittest.TestCase):
    def test_initialize_components(self):
        """Тестуємо, що initialize_components повертає мок-об'єкти."""
        fake_model = object()
        fake_cap = object()
        fake_detector = object()

        main.YOLO = lambda path: fake_model
        main.CameraStream = lambda: fake_cap
        main.ObjectDetection = lambda m, t: fake_detector

        model, cap, detector = main.initialize_components()

        self.assertIs(model, fake_model)
        self.assertIs(cap, fake_cap)
        self.assertIs(detector, fake_detector)

    def test_process_frame(self):
        """Тестуємо обробку кадру без реальної моделі."""
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        prev_time_in = 123
        shared_list = []

        # Мокаємо model.predict
        fake_results = types.SimpleNamespace(plot=lambda: frame)
        fake_model = types.SimpleNamespace(
            predict=lambda *a, **kw: [fake_results]
        )

        # Мокаємо допоміжні функції
        main.draw_interface = lambda f, t: t + 1
        main.calculate_fov_deviation = lambda cx, cy, f: {"dx": 1, "dy": 2}

        fake_detector = types.SimpleNamespace(draw_center=lambda f, r: (100, 200))

        results, prev_time_out = main.process_frame(
            frame, fake_model, fake_detector, prev_time_in, shared_list
        )

        self.assertIs(results, fake_results)
        self.assertEqual(prev_time_out, prev_time_in + 1)
        self.assertEqual(shared_list[-1], {"dx": 1, "dy": 2})

    def test_cleanup(self):
        """Перевірка, що cleanup викликає потрібні методи."""
        cap = types.SimpleNamespace(stop=lambda: setattr(cap, "stopped", True))
        server_process = types.SimpleNamespace(
            join=lambda timeout: setattr(server_process, "joined", True),
            terminate=lambda: setattr(server_process, "terminated", True),
            is_alive=lambda: True
        )
        shared_list = []

        called_destroy = {}
        main.cv2.destroyAllWindows = lambda: called_destroy.setdefault("done", True)
        main.gc = types.SimpleNamespace(collect=lambda: called_destroy.setdefault("gc", True))

        main.cleanup(cap, server_process, shared_list)

        self.assertIn("STOP", shared_list)
        self.assertTrue(getattr(cap, "stopped", False))
        self.assertTrue(getattr(server_process, "terminated", False) or getattr(server_process, "joined", False))
        self.assertTrue(called_destroy["done"])
        self.assertTrue(called_destroy["gc"])


if __name__ == "__main__":
    unittest.main()
