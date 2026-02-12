import streamlit as st
import pandas as pd
import numpy as np
import math

st.set_page_config(page_title="Lab Throughput Optimizer", layout="wide")

st.title("🧪 Lab Throughput Optimizer")

# ==========================================================
# 1️⃣ SYNTHETIC DATA (~108 rows)
# ==========================================================

np.random.seed(42)

test_types = ["Blood Test", "PCR", "Biopsy", "MRI", "X-Ray"]
priorities = ["Routine", "Urgent", "Critical"]
machines = ["Machine A", "Machine B", "Machine C"]

data = []

for i in range(108):
    test_type = np.random.choice(test_types)
    priority = np.random.choice(priorities, p=[0.5, 0.3, 0.2])
    machine = np.random.choice(machines)

    processing_time = np.random.randint(15, 120)  # minutes
    queue_length = np.random.randint(0, 20)
    staff_available = np.random.randint(1, 6)

    data.append([
        i,
        test_type,
        priority,
        machine,
        processing_time,
        queue_length,
        staff_available
    ])

df = pd.DataFrame(data, columns=[
    "test_id",
    "test_type",
    "priority",
    "machine",
    "processing_time_min",
    "queue_length",
    "staff_available"
])

# ==========================================================
# 2️⃣ TABS
# ==========================================================

tab1, tab2 = st.tabs(["📊 Throughput Optimizer", "⚙️ MLOps Panel"])

# ==========================================================
# TAB 1 — OPTIMIZER
# ==========================================================

with tab1:

    st.subheader("Test Pipeline Inputs")

    col1, col2, col3 = st.columns(3)

    with col1:
        test_type = st.selectbox("Test Type", test_types)
        priority = st.selectbox("Priority Level", priorities)

    with col2:
        processing_time = st.slider("Processing Time (minutes)", 5, 180, 45)
        queue_length = st.slider("Current Queue Length", 0, 30, 5)

    with col3:
        staff_available = st.slider("Staff Available", 1, 10, 3)
        machine_capacity = st.slider("Machine Capacity per Hour", 5, 30, 15)

    st.markdown("---")

    if "run_optimizer" not in st.session_state:
        st.session_state.run_optimizer = False

    if st.button("🚀 Optimize Throughput"):
        st.session_state.run_optimizer = True

    if st.session_state.run_optimizer:

        # ======================================================
        # RULE-BASED OPTIMIZATION LOGIC
        # ======================================================

        priority_weight = {
            "Routine": 1,
            "Urgent": 1.5,
            "Critical": 2
        }

        weighted_load = queue_length * priority_weight[priority]
        staff_effect = staff_available * 10
        machine_effect = machine_capacity * 1

        throughput_score = (machine_effect + staff_effect) - weighted_load

        estimated_clear_time = (queue_length * processing_time) / max(staff_available, 1)

        # Bottleneck Detection
        if queue_length > machine_capacity:
            bottleneck = "Machine Capacity Bottleneck"
        elif staff_available < 2:
            bottleneck = "Staff Bottleneck"
        else:
            bottleneck = "No Major Bottleneck"

        # Optimization Suggestion
        if bottleneck == "Machine Capacity Bottleneck":
            recommendation = "Increase machine capacity or redistribute tests."
        elif bottleneck == "Staff Bottleneck":
            recommendation = "Add additional lab technician."
        else:
            recommendation = "Current allocation is efficient."

        # ======================================================
        # OUTPUT
        # ======================================================

        st.subheader("📈 Optimization Results")

        colA, colB, colC = st.columns(3)

        colA.metric("Throughput Score", round(throughput_score, 2))
        colB.metric("Estimated Queue Clear Time (min)", round(estimated_clear_time, 1))
        colC.metric("Detected Bottleneck", bottleneck)

        st.markdown("### Explanation")
        st.write(
            f"Priority-weighted queue load is {weighted_load:.1f}. "
            f"Based on staff and machine capacity, estimated queue clearance is "
            f"{estimated_clear_time:.1f} minutes."
        )

        st.markdown("### Recommended Action")
        st.info(recommendation)

        st.markdown("---")
        st.subheader("📊 Sample Historical Lab Data")
        st.dataframe(df.head())

# ==========================================================
# TAB 2 — MLOps PANEL
# ==========================================================

with tab2:

    st.subheader("🔍 Validation Checks")

    if processing_time <= 0:
        st.error("Processing time must be positive")
    else:
        st.success("✔ Processing time valid")

    if queue_length < 0:
        st.error("Queue length cannot be negative")
    else:
        st.success("✔ Queue length valid")

    if staff_available < 1:
        st.error("At least one staff required")
    else:
        st.success("✔ Staff availability valid")

    st.markdown("---")

    # ======================================================
    # VERSION & CHANGELOG
    # ======================================================

    st.subheader("📦 Model Version & Changelog")

    st.write("**Model Version:** v1.0 (Rule-Based Throughput Logic)")
    st.write("**Last Updated:** Feb 2026")
    st.write("**Owner:** Lab Operations Analytics")

    changelog = pd.DataFrame({
        "Version": ["v1.0"],
        "Change": ["Initial throughput scoring + bottleneck detection deployed"]
    })

    st.table(changelog)

    st.markdown("---")

    # ======================================================
    # MONITORING & RETRAINING
    # ======================================================

    st.subheader("📊 Monitoring & Retraining Trigger")

    df["calculated_load"] = df["queue_length"] * 1.5
    avg_queue = df["queue_length"].mean()

    st.metric("Average Queue Length (Historical)", round(avg_queue, 2))

    if avg_queue > 15:
        st.warning("⚠ Sustained high queue detected → Retraining/Capacity review needed")
    else:
        st.success("✔ Throughput within expected range")

    st.markdown("""
    **Monitoring Strategy**
    - Average queue length
    - Staff utilization rate
    - Machine idle vs overload time
    - Turnaround time trend
    
    **Retrain / Recalibrate If**
    - Average queue > 20 for 7 consecutive days
    - Turnaround time increases > 15%
    - New test type introduced
    """)

    st.markdown("---")

    # ======================================================
    # SUCCESS METRIC
    # ======================================================

    st.subheader("🎯 Success Metric")

    st.write("""
    **Primary Goal:**  
    Reduce average test turnaround time by 20%.

    **Secondary Goals:**  
    - Reduce bottleneck occurrences by 15%  
    - Increase machine utilization to 75–90%  
    - Improve priority test SLA compliance above 95%  
    """)
