def calculate_fov_deviation(center_x, center_y, frame, hfov=62.2, vfov=62.2): #  FOV 640x480 hfov=62.2, vfov=48.8
    commands = {}

    if center_x is not None and center_y is not None:
        frame_width = frame.shape[1]
        frame_height = frame.shape[0]

        dx = center_x - frame_width / 2
        dy = center_y - frame_height / 2

        # кут на піксель
        angle_per_pixel_x = hfov / frame_width
        angle_per_pixel_y = vfov / frame_height

        # розрахунок кута (з напрямком)
        angle_x = dx * angle_per_pixel_x
        angle_y = dy * angle_per_pixel_y

        commands["angle_x"] = round(angle_x, 2)
        commands["angle_y"] = round(angle_y, 2)

        # якщо об'єкт близько до центру
        if abs(dx) < 22 and abs(dy) < 22:
            commands["shot"] = True

    return commands
