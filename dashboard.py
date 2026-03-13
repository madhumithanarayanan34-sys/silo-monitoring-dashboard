import streamlit as st
import joblib
import numpy as np
import plotly.graph_objects as go

# Load ML model
model = joblib.load("silo_model.pkl")

st.set_page_config(page_title="Silo Monitoring Dashboard", layout="wide")

st.title("🌾 SILO MONITORING DASHBOARD")
st.markdown("### Smart Wheat Storage Monitoring System")

# Sidebar Inputs
st.sidebar.header("Sensor Inputs")

temp = st.sidebar.slider("Silo Temperature (°C)", 0, 60, 25)
humidity = st.sidebar.slider("Humidity (%)", 0, 100, 60)
grain_temp = st.sidebar.slider("Grain Temperature (°C)", 0, 60, 26)
grain_moisture = st.sidebar.slider("Grain Moisture (%)", 0, 20, 12)

# Label mappings
risk_labels = {0:"Low Risk",1:"Medium Risk",2:"High Risk"}

level_labels = {0:"Top Layer",1:"Middle Layer",2:"Bottom Layer"}

measure_labels = {
0:"Normal monitoring;maintain current storage conditions",
1:"Increase ventilation & monitor temperature trend",
2:"Immediate aeration required & also inspect for mold & insect activity"
}

# Gauge meter function
def gauge(title,value,max_val):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text':title},
        gauge={
            'axis':{'range':[0,max_val]},
            'bar':{'color':"darkblue"}
        }
    ))

    return fig


# Display gauges
col1,col2,col3,col4 = st.columns(4)

with col1:
    st.plotly_chart(gauge("Silo Temperature",temp,60))

with col2:
    st.plotly_chart(gauge("Humidity",humidity,100))

with col3:
    st.plotly_chart(gauge("Grain Temperature",grain_temp,60))

with col4:
    st.plotly_chart(gauge("Grain Moisture",grain_moisture,20))


# Predict
if st.sidebar.button("Spoilage Risk Level"):

    data = np.array([[temp,humidity,grain_temp,grain_moisture]])

    prediction = model.predict(data)

    risk = prediction[0][0]
    measure = prediction[0][1]
    level = prediction[0][2]

    col1,col2,col3 = st.columns(3)

    # Risk Alert
    with col1:

        st.subheader("🚨 Risk Level")

        if risk == 0:

            st.success("🟢 LOW RISK\n\nGrain condition is stable.")

        elif risk == 1:

            st.warning("🟡 MEDIUM RISK\n\nConditions becoming unfavorable.")

        else:

            st.error("🔴 HIGH RISK\n\nImmediate action required!")

    # Preventive Measures
    with col2:

        st.subheader("⚙ Recommended Actions")

        if risk == 0:
            st.markdown("""
    <div style="background:#1f7a1f;padding:20px;border-radius:10px;color:white">
    ✅ <b>Storage Conditions Stable</b><br><br>
    • Continue routine monitoring<br>
    • Maintain ventilation schedule<br>
    • Inspect grain weekly
    </div>
    """, unsafe_allow_html=True)

        elif risk == 1:
            st.markdown("""
    <div style="background:#b59b00;padding:20px;border-radius:10px;color:white">
    ⚠ <b>Moderate Risk Detected</b><br><br>
    • Increase aeration fan operation<br>
    • Monitor moisture trend<br>
    • Inspect grain surface for hotspots
    </div>
    """, unsafe_allow_html=True)

        else:
            st.markdown("""
    <div style="background:#b30000;padding:20px;border-radius:10px;color:white">
    🚨 <b>High Spoilage Risk</b><br><br>
    • Immediately activate aeration system<br>
    • Reduce moisture through drying<br>
    • Inspect silo for biological activity
    </div>
    """, unsafe_allow_html=True)

    # Animated Silo
    with col3:

        st.subheader("Affected Silo Layer")

        if level == 0:

            st.markdown("""
        <div style="width:200px;border-radius:10px;overflow:hidden">

        <div style="background:red;color:white;padding:20px;text-align:center;font-weight:bold">
        TOP LAYER (AFFECTED)
        </div>

        <div style="background:#2ecc71;color:white;padding:20px;text-align:center">
        MIDDLE LAYER
        </div>

        <div style="background:#27ae60;color:white;padding:20px;text-align:center">
        BOTTOM LAYER
        </div>

        </div>
        """, unsafe_allow_html=True)

        elif level == 1:

            st.markdown("""
    <div style="width:200px;border-radius:10px;overflow:hidden">

    <div style="background:#2ecc71;color:white;padding:20px;text-align:center">
    TOP LAYER
    </div>

    <div style="background:red;color:white;padding:20px;text-align:center;font-weight:bold">
    MIDDLE LAYER (AFFECTED)
    </div>

    <div style="background:#27ae60;color:white;padding:20px;text-align:center">
    BOTTOM LAYER
    </div>

    </div>
    """, unsafe_allow_html=True)

        else:

            st.markdown("""
    <div style="width:200px;border-radius:10px;overflow:hidden">

    <div style="background:#2ecc71;color:white;padding:20px;text-align:center">
    TOP LAYER
    </div>

    <div style="background:#27ae60;color:white;padding:20px;text-align:center">
    MIDDLE LAYER
    </div>

    <div style="background:red;color:white;padding:20px;text-align:center;font-weight:bold">
    BOTTOM LAYER (AFFECTED)
    </div>

    </div>
    """, unsafe_allow_html=True)