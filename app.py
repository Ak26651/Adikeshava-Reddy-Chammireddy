import math
import streamlit as st

st.set_page_config(page_title="Civil Engineering Toolkit", page_icon="🏗️", layout="centered")

st.title("🏗️ Civil Engineering Toolkit")
st.caption("Simple construction-estimation calculators for learning and preliminary planning.")

st.warning(
    "These tools provide approximate estimates only. Do not use them as structural "
    "design, construction instructions, or a replacement for a qualified engineer's review."
)

tab_concrete, tab_brick, tab_steel = st.tabs(
    ["Concrete", "Brickwork", "Reinforcing steel"]
)

with tab_concrete:
    st.subheader("Concrete volume and nominal material estimate")
    col1, col2, col3 = st.columns(3)
    with col1:
        length = st.number_input("Length (m)", min_value=0.0, value=3.0, step=0.1)
    with col2:
        width = st.number_input("Width (m)", min_value=0.0, value=2.0, step=0.1)
    with col3:
        depth = st.number_input("Depth (m)", min_value=0.0, value=0.15, step=0.01)

    st.markdown("**Nominal mix ratio** (cement : sand : coarse aggregate)")
    mix_col1, mix_col2, mix_col3 = st.columns(3)
    with mix_col1:
        cement_parts = st.number_input("Cement parts", min_value=0.1, value=1.0, step=0.5)
    with mix_col2:
        sand_parts = st.number_input("Sand parts", min_value=0.0, value=2.0, step=0.5)
    with mix_col3:
        aggregate_parts = st.number_input("Aggregate parts", min_value=0.0, value=4.0, step=0.5)

    dry_factor = st.number_input(
        "Dry-volume factor", min_value=1.0, value=1.54, step=0.01,
        help="A commonly used rough estimating factor; actual yield varies."
    )
    wet_volume = length * width * depth
    total_parts = cement_parts + sand_parts + aggregate_parts

    st.metric("Wet concrete volume", f"{wet_volume:.3f} m³")
    if total_parts > 0:
        dry_volume = wet_volume * dry_factor
        cement_volume = dry_volume * cement_parts / total_parts
        sand_volume = dry_volume * sand_parts / total_parts
        aggregate_volume = dry_volume * aggregate_parts / total_parts
        cement_bags = cement_volume * 1440 / 50

        st.markdown("**Approximate material quantities**")
        a, b, c = st.columns(3)
        a.metric("Cement", f"{cement_bags:.2f} bags", help="Assumes 50 kg per bag.")
        b.metric("Sand", f"{sand_volume:.3f} m³")
        c.metric("Coarse aggregate", f"{aggregate_volume:.3f} m³")
        st.caption(
            "Estimate only: assumes cement bulk density of 1,440 kg/m³ and 50 kg bags. "
            "Use a project-specific mix design and supplier data for actual work."
        )
    else:
        st.error("The total mix ratio must be greater than zero.")

with tab_brick:
    st.subheader("Brick quantity and simplified mortar estimate")
    wall_col1, wall_col2 = st.columns(2)
    with wall_col1:
        wall_length = st.number_input("Wall length (m)", min_value=0.0, value=5.0, step=0.1)
        wall_height = st.number_input("Wall height (m)", min_value=0.0, value=3.0, step=0.1)
    with wall_col2:
        wall_thickness = st.number_input("Wall thickness (m)", min_value=0.0, value=0.1, step=0.01)
        wastage = st.number_input("Brick wastage (%)", min_value=0.0, max_value=30.0, value=5.0, step=1.0)

    st.markdown("**Brick dimensions**")
    brick_col1, brick_col2, brick_col3 = st.columns(3)
    with brick_col1:
        brick_length = st.number_input("Brick length (mm)", min_value=1, value=190)
    with brick_col2:
        brick_width = st.number_input("Brick width (mm)", min_value=1, value=90)
    with brick_col3:
        brick_height = st.number_input("Brick height (mm)", min_value=1, value=90)

    joint = st.number_input("Mortar joint thickness (mm)", min_value=0.0, value=10.0, step=1.0)
    wall_area = wall_length * wall_height
    face_area = ((brick_length + joint) / 1000) * ((brick_height + joint) / 1000)
    brick_count = math.ceil((wall_area / face_area) * (1 + wastage / 100)) if face_area > 0 else 0
    wall_volume = wall_length * wall_height * wall_thickness
    brick_volume = brick_count * (brick_length / 1000) * (brick_width / 1000) * (brick_height / 1000)
    mortar_volume = max(0.0, wall_volume - brick_volume)

    x, y, z = st.columns(3)
    x.metric("Wall area", f"{wall_area:.2f} m²")
    y.metric("Estimated bricks", f"{brick_count:,}")
    z.metric("Approx. mortar volume", f"{mortar_volume:.3f} m³")
    st.caption(
        "Simplified estimate. It assumes a running-bond-style face-area count and uses "
        "the entered wall thickness for wall volume. Deduct openings and account for "
        "bond, cuts, actual brick sizes, and site conditions separately."
    )

with tab_steel:
    st.subheader("Straight reinforcing bar weight")
    steel_col1, steel_col2 = st.columns(2)
    with steel_col1:
        diameter_mm = st.number_input("Bar diameter (mm)", min_value=1.0, value=12.0, step=1.0)
    with steel_col2:
        bar_length = st.number_input("Bar length (m)", min_value=0.0, value=12.0, step=0.5)

    density = 7850  # kg/m³, approximate steel density
    radius_m = (diameter_mm / 1000) / 2
    cross_section = math.pi * radius_m**2
    weight_per_m = cross_section * density
    total_weight = weight_per_m * bar_length

    p, q = st.columns(2)
    p.metric("Approx. weight per metre", f"{weight_per_m:.3f} kg/m")
    q.metric("Approx. total bar weight", f"{total_weight:.2f} kg")
    st.caption(
        "Uses a circular cross-section and steel density of 7,850 kg/m³. "
        "Actual bar mass varies by product standard and manufacturing tolerance."
    )

st.divider()
st.caption("Civil Engineering Toolkit • Beginner learning project")
