# customthemes.py
from nicegui import ui

is_dark = {"value": True}
current_theme = {"name": "Wizard"}

THEME_DATA = {
    "Wizard": {
        "font": "MedievalSharp",
        "title_color": "#d4af37",
        "separator": "#7b2ff7",
        "text_color": "#d4af37",
        "label_color": "#9b59b6",
        "dark": {
            "primary": "#7b2ff7",
            "secondary": "#9b59b6",
            "accent": "#d4af37",
            "dark": "#1a0a2e",
            "dark_page": "#120722",
            "positive": "#7b2ff7",
            "negative": "#E53935",
            "info": "#9b59b6",
            "warning": "#d4af37",
        },
        "light": {
            "primary": "#7b2ff7",
            "secondary": "#9b59b6",
            "accent": "#b8860b",
            "dark": "#2d1b4e",
            "dark_page": "#1a0a2e",
            "positive": "#7b2ff7",
            "negative": "#D32F2F",
            "info": "#6a3d9a",
            "warning": "#b8860b",
        },
    },
    "Arch": {
        "font": "Source Code Pro",
        "title_color": "#1793D1",
        "separator": "#333345",
        "text_color": "#c5c8c6",
        "label_color": "#1793D1",
        "dark": {
            "primary": "#1793D1",
            "secondary": "#333345",
            "accent": "#1793D1",
            "dark": "#1a1a2e",
            "dark_page": "#0d0d14",
            "positive": "#5cb85c",
            "negative": "#d9534f",
            "info": "#1793D1",
            "warning": "#f0ad4e",
        },
        "light": {
            "primary": "#1793D1",
            "secondary": "#4a4a5a",
            "accent": "#126b9e",
            "dark": "#2c2c3a",
            "dark_page": "#1a1a2e",
            "positive": "#449d44",
            "negative": "#c9302c",
            "info": "#1793D1",
            "warning": "#ec971f",
        },
    },
    "Debian": {
        "font": "IBM Plex Mono",
        "title_color": "#D70A53",
        "separator": "#3a3a3a",
        "text_color": "#d0d0d0",
        "label_color": "#D70A53",
        "dark": {
            "primary": "#D70A53",
            "secondary": "#3a3a3a",
            "accent": "#D70A53",
            "dark": "#1a1a1a",
            "dark_page": "#0e0e0e",
            "positive": "#4caf50",
            "negative": "#e53935",
            "info": "#D70A53",
            "warning": "#ff9800",
        },
        "light": {
            "primary": "#D70A53",
            "secondary": "#5a5a5a",
            "accent": "#a0083f",
            "dark": "#2a2a2a",
            "dark_page": "#1a1a1a",
            "positive": "#388e3c",
            "negative": "#c62828",
            "info": "#D70A53",
            "warning": "#f57c00",
        },
    },
    "Ubuntu": {
        "font": "Ubuntu Mono",
        "title_color": "#E95420",
        "separator": "#5e2750",
        "text_color": "#eeeeee",
        "label_color": "#E95420",
        "dark": {
            "primary": "#E95420",
            "secondary": "#5e2750",
            "accent": "#E95420",
            "dark": "#2c001e",
            "dark_page": "#1a0011",
            "positive": "#4caf50",
            "negative": "#e53935",
            "info": "#77216F",
            "warning": "#E95420",
        },
        "light": {
            "primary": "#E95420",
            "secondary": "#77216F",
            "accent": "#c7341a",
            "dark": "#3d1130",
            "dark_page": "#2c001e",
            "positive": "#388e3c",
            "negative": "#c62828",
            "info": "#77216F",
            "warning": "#c7341a",
        },
    },
    "Fedora": {
        "font": "Fira Code",
        "title_color": "#51A2DA",
        "separator": "#294172",
        "text_color": "#d2d2d2",
        "label_color": "#51A2DA",
        "dark": {
            "primary": "#3C6EB4",
            "secondary": "#294172",
            "accent": "#51A2DA",
            "dark": "#0b1528",
            "dark_page": "#060e1a",
            "positive": "#4caf50",
            "negative": "#e53935",
            "info": "#51A2DA",
            "warning": "#f0ad4e",
        },
        "light": {
            "primary": "#3C6EB4",
            "secondary": "#51A2DA",
            "accent": "#294172",
            "dark": "#1a2a4a",
            "dark_page": "#0b1528",
            "positive": "#388e3c",
            "negative": "#c62828",
            "info": "#3C6EB4",
            "warning": "#ec971f",
        },
    },
    "openSUSE": {
        "font": "JetBrains Mono",
        "title_color": "#73BA25",
        "separator": "#2d3a2d",
        "text_color": "#d0d0d0",
        "label_color": "#73BA25",
        "dark": {
            "primary": "#73BA25",
            "secondary": "#2d3a2d",
            "accent": "#73BA25",
            "dark": "#1a1f1a",
            "dark_page": "#0e1210",
            "positive": "#73BA25",
            "negative": "#e53935",
            "info": "#6da741",
            "warning": "#f0ad4e",
        },
        "light": {
            "primary": "#73BA25",
            "secondary": "#4a6a4a",
            "accent": "#5a9a1a",
            "dark": "#2a322a",
            "dark_page": "#1a1f1a",
            "positive": "#5a9a1a",
            "negative": "#c62828",
            "info": "#73BA25",
            "warning": "#ec971f",
        },
    },
    "Gentoo": {
        "font": "Share Tech Mono",
        "title_color": "#baafd2",
        "separator": "#3a2f55",
        "text_color": "#d0c8e0",
        "label_color": "#baafd2",
        "dark": {
            "primary": "#54487A",
            "secondary": "#3a2f55",
            "accent": "#baafd2",
            "dark": "#1a1428",
            "dark_page": "#0f0b1a",
            "positive": "#7e57c2",
            "negative": "#e53935",
            "info": "#baafd2",
            "warning": "#f0ad4e",
        },
        "light": {
            "primary": "#54487A",
            "secondary": "#6a5d8a",
            "accent": "#9b8ec2",
            "dark": "#2a2240",
            "dark_page": "#1a1428",
            "positive": "#6a4fb0",
            "negative": "#c62828",
            "info": "#54487A",
            "warning": "#ec971f",
        },
    },
}


def load_all_fonts():
    ui.add_head_html("""
        <link href="https://fonts.googleapis.com/css2?family=MedievalSharp&family=Source+Code+Pro:wght@400;600&family=IBM+Plex+Mono:wght@400;600&family=Ubuntu+Mono:wght@400;700&family=Fira+Code:wght@400;600&family=JetBrains+Mono:wght@400;600&family=Share+Tech+Mono&display=swap" rel="stylesheet">
    """)


def get_theme():
    return THEME_DATA.get(current_theme["name"], THEME_DATA["Wizard"])


def get_font():
    return get_theme()["font"]


def get_fallback():
    return "cursive" if current_theme["name"] == "Wizard" else "monospace"


def get_font_css():
    return f'"{get_font()}", {get_fallback()}'


def get_title_color():
    return get_theme()["title_color"]


def get_separator():
    return get_theme()["separator"]


def get_text_color():
    return get_theme()["text_color"]


def get_label_color():
    return get_theme()["label_color"]


def set_dark(value: bool):
    is_dark["value"] = value


def apply_theme(name: str):
    current_theme["name"] = name
    theme = THEME_DATA.get(name, THEME_DATA["Wizard"])
    tc = theme["text_color"]
    lc = theme["label_color"]
    ff = get_font_css()
    ui.query(".nicegui-content").style(
        f"font-family: {ff} !important; color: {tc} !important;"
    )
    ui.query(".q-field__label").style(f"color: {lc} !important")
    ui.query(".q-input input").style(f"color: {tc} !important")
    ui.query(".q-table").style(f"color: {tc} !important")
    ui.query(".q-table thead th").style(f"color: {lc} !important")
    colors = theme["dark"] if is_dark["value"] else theme["light"]
    ui.colors(**colors)


def reapply_theme():
    apply_theme(current_theme["name"])
