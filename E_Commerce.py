import streamlit as st

# Page configuration
st.set_page_config(page_title="E-Commerce Order Summary", page_icon="🛒")

st.title("🛒 E-Commerce Order Summary")
st.write("Enter your order details to calculate the final payable amount.")

# Input section
item_name = st.text_input("Enter Item Name")

quantity = st.number_input(
    "Enter Quantity",
    min_value=1,
    step=1
)

price_per_unit = st.number_input(
    "Enter Price Per Unit ($)",
    min_value=0.0,
    step=0.01,
    format="%.2f"
)

# Calculate button
if st.button("Calculate Order Summary"):

    # Total cost
    total_cost = quantity * price_per_unit

    # Discount calculation
    if total_cost > 100:
        discount = total_cost * 0.05
    else:
        discount = 0.0

    # Amount after discount
    discounted_total = total_cost - discount

    # Tax calculation (8%)
    tax = discounted_total * 0.08

    # Final payable amount
    final_amount = discounted_total + tax

    # Display summary
    st.subheader("📋 Order Summary")

    st.write(f"**Item Name:** {item_name}")
    st.write(f"**Quantity:** {quantity}")
    st.write(f"**Price Per Unit:** ${price_per_unit:.2f}")

    st.markdown("---")

    st.write(f"**Total Cost:** ${total_cost:.2f}")
    st.write(f"**Discount Applied:** ${discount:.2f}")
    st.write(f"**Tax (8%):** ${tax:.2f}")
    st.write(f"### Final Payable Amount: ${final_amount:.2f}")

    # Success message
    st.success("Order summary generated successfully!")