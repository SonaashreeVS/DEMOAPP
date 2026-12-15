import json
from pathlib import Path
import streamlit as st

CONFIG_PATH = Path(__file__).resolve().parent / "app_config.json"

DEFAULT_CONFIG = {
    "tax_rate": 0.08,
    "maintenance_mode": False,
    "discount_bug_active": False,
}


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        CONFIG_PATH.write_text(json.dumps(DEFAULT_CONFIG, indent=2), encoding="utf-8")
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def save_config(cfg: dict) -> None:
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2), encoding="utf-8")


config = load_config()

st.set_page_config(page_title="Demo Store", layout="centered")

with st.sidebar.expander("Fault Controls", expanded=True):
    if st.button("Toggle Maintenance Mode"):
        config["maintenance_mode"] = not config.get("maintenance_mode", False)
        save_config(config)
        st.rerun()
    if st.button("Toggle Calculation Bug"):
        config["discount_bug_active"] = not config.get("discount_bug_active", False)
        save_config(config)
        st.rerun()
    if st.button("Reset Config"):
        save_config(DEFAULT_CONFIG)
        st.rerun()

st.title("Demo Checkout")

if config.get("maintenance_mode"):
    st.error("503 Service Unavailable: Application is in maintenance mode.")
    st.stop()

subtotal = st.number_input("Order Subtotal ($)", min_value=10.0, value=100.0, step=10.0)

if st.button("Calculate Total", key="calc_btn"):
    if config.get("discount_bug_active"):
        st.error("RuntimeError: Calculation failed due to active discount bug.")
    else:
        total = round(subtotal * (1 + float(config.get("tax_rate", 0.08))), 2)
        st.success(f"Final Total: ${total}")