
def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return '#%02x%02x%02x' % rgb

def gradient(start_hex: str, end_hex: str, steps: int) -> list[str]:
    s = hex_to_rgb(start_hex); e = hex_to_rgb(end_hex)
    def lerp(a, b, t): return int(a + (b - a) * t)
    if steps <= 1:
        return [start_hex]
    return [
        rgb_to_hex((lerp(s[0], e[0], i/(steps-1)),
                    lerp(s[1], e[1], i/(steps-1)),
                    lerp(s[2], e[2], i/(steps-1))))
        for i in range(steps)
    ]
