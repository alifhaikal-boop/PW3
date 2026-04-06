import streamlit as st

st.title("Food Ordering System")

customer_name = st.text_input("Enter Customer Name")
food_options = {
    "Nasi Lemak - RM5": 5.0,
    "Chicken Chop - RM12": 12.0,
    "Burger - RM8": 8.0
}
selected_food = st.selectbox("Select Food", list(food_options.keys()))
quantity = st.number_input("Enter Quantity", step=1)

if st.button("Order"):
    try:
        if not customer_name.strip():
            st.error("Error: Customer name cannot be empty!")
        elif quantity <= 0:
            st.error("Error: Quantity must be greater than 0!")
        else:
            unit_price = food_options[selected_food]
            total_price = unit_price * quantity
            
            st.success("Order placed successfully!")
            st.markdown("---")
            st.subheader("Order Summary")
            st.write(f"Customer Name: {customer_name}")
            st.write(f"Food: {selected_food.split(' - ')[0]}")
            st.write(f"Quantity: {quantity}")
            st.write(f"Total Price: RM {total_price:.2f}")
    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")