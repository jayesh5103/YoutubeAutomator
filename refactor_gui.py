import re

with open("/Users/macbook/jayeshp/YoutubeAutomator/gui.py", "r") as f:
    content = f.read()

replacements = {
    'fg_color="#0f172a"': 'fg_color=BG_DARK',
    'fg_color="#020617"': 'fg_color=BG_DARK',
    'bg="#020617"': 'bg=BG_DARK',
    'fg_color="#1e293b"': 'fg_color=CARD_BG',
    'border_color="#1e293b"': 'border_color=BORDER_COLOR',
    'border_color="#334155"': 'border_color=BORDER_COLOR',
    'fg_color="#111827"': 'fg_color=SIDEBAR_BG',
    'fg_color="#334155"': 'fg_color=BUTTON_GRAY',
    'hover_color="#475569"': 'hover_color=BUTTON_GRAY_HOVER',
    'hover_color="#334155"': 'hover_color=BUTTON_GRAY_HOVER',
    'fg_color="#b91c1c"': 'fg_color=ERROR_COLOR',
    'hover_color="#991b1b"': 'hover_color=ERROR_HOVER',
    'fg_color="#dc2626"': 'fg_color=ERROR_COLOR',
    'text_color="#94a3b8"': 'text_color=TEXT_MUTED',
    'text_color="gray"': 'text_color=TEXT_MUTED',
    'text_color="#38bdf8"': 'text_color=INFO_COLOR',
    'text_color="#a855f7"': 'text_color=PURPLE_COLOR',
    'text_color="#f8fafc"': 'text_color=TEXT_DARK',
    'corner_radius=8': 'corner_radius=20',
    'corner_radius=10': 'corner_radius=20',
    'corner_radius=12': 'corner_radius=25',
    'corner_radius=15': 'corner_radius=25',
    'border_width=1': 'border_width=0',
}

for k, v in replacements.items():
    content = content.replace(k, v)

with open("/Users/macbook/jayeshp/YoutubeAutomator/gui.py", "w") as f:
    f.write(content)

