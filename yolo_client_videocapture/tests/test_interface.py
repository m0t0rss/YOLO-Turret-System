import unittest
import numpy as np
import cv2
from core.interface import draw_interface
from unittest.mock import patch

class TestDrawInterface(unittest.TestCase):
    @patch('core.interface.time.time', return_value=11.0)
    def test_fps_display(self, mock_time):
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        prev_time = 10.0

        new_time = draw_interface(frame, prev_time)

        # FPS = 1 / (11 - 10) = 1.0, тож має бути напис "FPS: 1"
        text_img = frame[30:40, 10:100]  # регіон з текстом
        self.assertEqual(new_time, 11.0)
        self.assertFalse(np.all(text_img == 0))  # щось накреслено (текст)

if __name__ == '__main__':
    unittest.main()
