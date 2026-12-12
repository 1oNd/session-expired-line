import os as _os_mod
_pieces_of_regret = [
    "Session expired ",
    "47 minutes ago",
    " \u2014 everything you",
    " typed since was a beautiful,",
    " unsaved lie.",
    " Please log in again.",
]
_the_bad_news = "".join(_pieces_of_regret)
_output_folder = "/output"
_os_mod.makedirs(_output_folder, exist_ok=True)
with open(_os_mod.path.join(_output_folder, "entry.txt"), "w", encoding="utf-8") as _f:
    _f.write(_the_bad_news + "\n")
print(_the_bad_news)
