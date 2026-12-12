class Colors:
    dark_grey = (26, 31, 40)
    green = (47, 230, 23)
    red = (236, 116, 17)
    orange = (255, 165, 4)
    purple = (166, 0, 247)
    cyan = (21, 204, 209)
    blue = (13, 64, 216)
    yellow = (242, 234, 4)
    white = (255, 255, 255)
    dark_blue = (44, 44, 127)
    light_blue = (59, 85, 162)

    @classmethod
    def get_cell_colors(cls):
        return [
            cls.dark_grey,
            cls.green,
            cls.red,
            cls.orange,
            cls.purple,
            cls.cyan,
            cls.blue,
            cls.yellow,
        ]