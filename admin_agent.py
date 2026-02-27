import streamlit as st
import pandas as pd
import requests
import firebase_admin
from firebase_admin import credentials, db
import time

# HACKATHON PRO TIP: Use a service account for Firebase in Python
if not firebase_admin._apps:
    # NEW FIXED LINE
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://rythu-raksha-default-rtdb.firebaseio.com/'
    })

st.set_page_config(page_title="Insurance Agent Engine", layout="wide")

st.title("🛡️ Crop Insurance Agent Engine")
st.markdown("### Autonomous Threshold & Payout Monitor")

# Sidebar Configuration
st.sidebar.header("Agent Parameters")
threshold = st.sidebar.slider("Drought Rainfall Threshold (mm)", 0, 50, 10)
run_interval = st.sidebar.number_input("Scan Interval (seconds)", 10, 3600, 30)

# The "Agent" Logic Function
def run_autonomous_audit():
    st.info(f"Agent Scan Started at {time.strftime('%H:%M:%S')}")
    
    # 1. Fetch all farmers from Firebase
    ref = db.reference('farmers')
    farmers_data = ref.get()
    
    if not farmers_data:
        st.warning("No farmers registered in database.")
        return

    # 2. Convert to Pandas for processing (Requirement Check!)
    df = pd.DataFrame.from_dict(farmers_data, orient='index')
    
    # 3. Simulate Weather API call for each farmer's location
    # In a real app, you iterate through unique locations
    for index, row in df.iterrows():
        # Mock weather fetch for demo
        res = requests.get("https://api.open-meteo.com/v1/forecast?latitude=17.38&longitude=78.48&daily=precipitation_sum&timezone=auto").json()
        total_rain = sum(res['daily']['precipitation_sum'])
        
        # 4. Trigger Logic
        if total_rain < threshold:
            # UPDATE FIREBASE AUTOMATICALLY
            db.reference(f'farmers/{index}').update({
                'payout_status': 'TRIGGERED',
                'detected_rain': total_rain,
                'payout_amount': 25000,
                'last_audit': time.strftime('%Y-%m-%d %H:%M:%S')
            })
            st.success(f"✅ Payout Triggered for {row['name']} (Rain: {total_rain}mm)")
        else:
            db.reference(f'farmers/{index}').update({'payout_status': 'NORMAL'})

# UI for the Admin
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Fleet Status")
    # Data display
    ref = db.reference('farmers')
    data = ref.get()
    if data:
        st.dataframe(pd.DataFrame.from_dict(data, orient='index'))

with col2:
    st.subheader("Agent Console")
    if st.button("Manual Force Sync"):
        run_autonomous_audit()
    
    st.write("Agent is monitoring...")
    # Progress Bar simulation
    my_bar = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.01)
        my_bar.progress(percent_complete + 1)