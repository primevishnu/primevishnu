"""Reflow the profile illustrations for narrow screens, reusing the desktop art."""
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "assets"
MOBILE = ASSETS / "mobile"
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)


def layout(name, width, height, windows):
    """Each window specifies its destination (x, y) and source (x, y, w, h)."""
    root = ET.parse(ASSETS / f"{name}.svg").getroot()
    root.attrib.update(width=str(width), height=str(height), viewBox=f"0 0 {width} {height}")
    content = ET.Element("g", id="original")
    for child in list(root):
        if child.tag.split("}")[-1] not in {"title", "defs", "style"}:
            root.remove(child)
            content.append(child)
    root.find(f"{{{NS}}}defs").append(content)
    # Use one frame around the stacked panels and let the artwork fill it.
    content[0].set("stroke", "none")
    content[0].set("rx", "0")
    if name == "terminal-whoami":
        content.find(f"{{{NS}}}text").set("x", "296")
    if name == "pipeline-architecture":
        for path in content.findall(f"{{{NS}}}path"):
            if path.get("d", "").startswith("M95 86"):
                path.set("d", "M95 86H985")
    ET.SubElement(root, "rect", width=str(width), height=str(height), rx="14", fill="#141724")
    for x, y, left, top, w, h in windows:
        part = ET.SubElement(root, "svg", x=str(x), y=str(y), width=str(w), height=str(h),
                             viewBox=f"{left} {top} {w} {h}", overflow="hidden")
        ET.SubElement(part, "use", href="#original")
    ET.SubElement(root, "rect", x="1", y="1", width=str(width-2), height=str(height-2),
                  rx="14", fill="none", stroke="#30354a")
    MOBILE.mkdir(exist_ok=True)
    (MOBILE / f"{name}.svg").write_text(ET.tostring(root, encoding="unicode")+"\n",
                                        encoding="utf-8", newline="\n")


def dashboard():
    layout("live-telemetry", 480, 752, [
        (0, 0, 0, 0, 475, 108), (0, 108, 470, 0, 480, 108),
        (0, 216, 0, 108, 475, 268), (0, 484, 477, 108, 480, 268)])


if __name__ == "__main__":
    dashboard()
    layout("tech-orbit", 512, 604, [(0, 0, 0, 0, 512, 302), (0, 302, 512, 0, 512, 302)])
    layout("pipeline-architecture", 540, 388, [
        (0, 0, 0, 0, 540, 182), (0, 194, 540, 0, 540, 191)])
    layout("terminal-whoami", 592, 522, [
        (0, 0, 0, 0, 591, 284), (110, 284, 594, 45, 365, 237)])
    layout("hero-banner", 680, 318, [(0, 0, 0, 0, 680, 318)])
    # The project names are linked in the text directly below the illustrations.
    for name in ("bookforge", "roadthrash", "playlist", "wayfarer", "mirrorcall"):
        layout(name, 282, 178, [(0, 0, 39, 1, 282, 178)])
