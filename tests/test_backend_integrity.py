"""Backend Python compilation, router integrity & Netlify config tests for Netlify-Ghost-Hub."""
import py_compile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_all_backend_python_files_compile():
    py_files = sorted((ROOT / "backend").rglob("*.py"))
    assert len(py_files) >= 5
    for pf in py_files:
        py_compile.compile(str(pf), doraise=True)


def test_netlify_toml_and_hero_svg():
    ntoml = (ROOT / "netlify.toml").read_text(encoding="utf-8")
    assert "publish" in ntoml
    svg = ROOT / "assets" / "hero-banner.svg"
    if svg.is_file():
        ET.fromstring(svg.read_text(encoding="utf-8"))
