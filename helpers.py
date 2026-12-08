"""Small HTML helpers shared by tool definition files."""

def field(id, label, value="", type="number", step="any", hint="", attrs=""):
    h = f'<small>{hint}</small>' if hint else ""
    st = f' step="{step}"' if type == "number" else ""
    return f'<div class="field"><label for="{id}">{label}</label><input id="{id}" type="{type}" value="{value}"{st} {attrs}>{h}</div>'

def select(id, label, options, selected=None):
    opts = "".join(
        f'<option value="{v}"{" selected" if v == selected else ""}>{t}</option>' for v, t in options)
    return f'<div class="field"><label for="{id}">{label}</label><select id="{id}">{opts}</select></div>'

def fields(*items):
    return '<div class="fields">' + "".join(items) + "</div>"

def buttons(*btns):
    return '<div class="btns">' + "".join(btns) + "</div>"

def btn(id, text, ghost=False):
    return f'<button class="btn{" ghost" if ghost else ""}" id="{id}" type="button">{text}</button>'

RESULT = '<div class="result" id="out" aria-live="polite"></div>'
