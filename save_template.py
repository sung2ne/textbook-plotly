import json
import plotly.io as pio

# 템플릿을 JSON으로 저장
template_json = pio.templates["school"].to_json()
with open("school_template.json", "w", encoding="utf-8") as f:
    f.write(template_json)

# 저장된 템플릿 불러오기
with open("school_template.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

import plotly.graph_objects as go
pio.templates["school_loaded"] = go.layout.Template(
    layout=go.Layout(loaded.get("layout", {}))
)
