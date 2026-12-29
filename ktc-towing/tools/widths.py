"""One content width (1440px box, 20px side padding) for every top-level section of an Elementor document."""
BOX = {"unit": "px", "size": 1440, "sizes": []}

def unify(data, skip=()):
    for e in data:
        if e["id"] in skip:
            continue
        st = e["settings"]
        st["content_width"] = "boxed"
        for bp in ("", "_tablet", "_mobile"):
            st.pop("boxed_width" + bp, None)
        st["boxed_width"] = BOX
        for bp in ("", "_tablet", "_mobile"):
            p = st.get("padding" + bp)
            if p:
                p.update(left="20", right="20", isLinked=False)
        if not st.get("padding"):
            st["padding"] = {"unit": "px", "top": "0", "right": "20", "bottom": "0", "left": "20", "isLinked": False}
    # inner boxes that were capped at 1240px (service card rows, etc.) follow the same width
    def walk(els):
        for e in els:
            bw = e["settings"].get("boxed_width")
            if e.get("elType") == "container" and isinstance(bw, dict) and bw.get("size") in (1240, "1240"):
                e["settings"]["boxed_width"] = BOX
            walk(e.get("elements", []))
    walk(data)
    # plain inner columns/grids (no background, no border, no padding of their own) get 0 padding instead of
    # Elementor's default 10px, so their content lines up with the section edge
    ZERO = {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}
    def flush(els, depth):
        for e in els:
            st = e["settings"]
            if (e.get("elType") == "container" and depth > 0 and not st.get("background_background")
                    and not st.get("border_border") and not st.get("padding") and "ktc-" not in st.get("css_classes", "")):
                st["padding"] = dict(ZERO)
            flush(e.get("elements", []), depth + 1)
    flush(data, 0)
    return data
