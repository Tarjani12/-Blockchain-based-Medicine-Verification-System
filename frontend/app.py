import streamlit as st
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from backend.blockchain import add_medicine, update_status, get_medicine
from backend.qr_utils import generate_qr

st.title("🚑 Medicine Blockchain Tracker")

choice = st.sidebar.selectbox("Select Role", ["Manufacturer", "Distributor", "Pharmacy", "Patient/Doctor"])

if choice == "Manufacturer":
    st.header("👩‍🔬 Manufacturer - Add Medicine")
    medID = st.text_input("Medicine ID")
    name = st.text_input("Medicine Name")
    manufacturer = st.text_input("Manufacturer Name")
    expiry = st.date_input("Expiry Date")
    if st.button("Add Medicine"):
        tx_hash = add_medicine(medID, name, manufacturer, str(expiry))
        qr_file = generate_qr(medID)
        st.image(qr_file)
        st.success(f"Medicine added! TX Hash: {tx_hash}")

elif choice == "Distributor":
    st.header("🚚 Distributor - Update Status")
    medID = st.text_input("Medicine ID")
    if st.button("Mark as Shipped"):
        tx_hash = update_status(medID, "Shipped")
        st.success(f"Updated to Shipped! TX Hash: {tx_hash}")

elif choice == "Pharmacy":
    st.header("🏥 Pharmacy - Update Status")
    medID = st.text_input("Medicine ID")
    if st.button("Mark as Stocked"):
        tx_hash = update_status(medID, "Stocked")
        st.success(f"Updated to Stocked! TX Hash: {tx_hash}")

elif choice == "Patient/Doctor":
    st.header("👨‍⚕️ Patient/Doctor - Verify Medicine")
    medID = st.text_input("Enter Medicine ID")
    if st.button("Check"):
        medID, name, manufacturer, expiry, status, history = get_medicine(medID)
        st.write(f"**Medicine:** {name}")
        st.write(f"**Manufacturer:** {manufacturer}")
        st.write(f"**Expiry:** {expiry}")
        st.write(f"**Status:** {status}")
        st.write("**History:**")
        for h in history:
            st.write("✅", h)
