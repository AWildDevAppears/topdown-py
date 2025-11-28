from os.path import join
import tomllib


class _Config:
    def __init__(self):
        default_config_path = join("data", "config", "config.default.toml")
        self.window_width: int = 0
        self.window_height: int = 0

        self.keybinds: dict[str, list[str]] = {
            "move_left": [],
            "move_right": [],
            "move_up": [],
            "move_down": [],
        }


        self._parse_config(default_config_path)

    def viewport_size(self):
        return (self.window_width, self.window_height)

    def _parse_config(self, config: str):
        with open(config, "rb") as file:
            data = tomllib.load(file)

            if "window" in data:
                window = data["window"]

                self.window_width = (
                    window["width"] if "width" in window else self.window_width
                )
                self.window_height = (
                    window["height"] if "height" in window else self.window_height
                )


            if "input" in data:
                input = data["input"]


                if "keybinds" in input:
                    keys = input["keybinds"]

                    print(keys.items())



                    for key, value in keys.items():
                        if key in self.keybinds:
                            self.keybinds[key] = value

game_config = _Config()
