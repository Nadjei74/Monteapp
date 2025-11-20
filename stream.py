import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from Statfuncs import *



st.title ("Analysis with your data using Monte Carlo")

with st.sidebar:
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, header=None)

    with st.expander("Data Preview"):
        st.dataframe(df)

    st.write(df.columns.tolist())
    row_size = df.shape[0]
    # Define symbolic variables
    Alphas = {
    'a_val': 'a','b_val': 'b','c_val': 'c','d_val': 'd','e_val': 'e','f_val': 'f','g_val': 'g','h_val': 'h',
    'i_val': 'i','j_val': 'j','k_val': 'k','l_val': 'l','m_val': 'm','n_val': 'n','o_val': 'o','p_val': 'p',
    'q_val': 'q','r_val': 'r','s_val': 's','t_val': 't','u_val': 'u','v_val': 'v','w_val': 'w','x_val': 'x',
    'y_val': 'y','z_val': 'z'}
    symbol_names = list(Alphas.values())[:row_size]
    Var = sp.symbols(' '.join(symbol_names))  # creates (a, b, c, ...)

    # Get user expression
    user_input = st.text_input("Enter the transfer equation (variables must be named starting from a, b,..-eg. a+b ): ")  # use a, b, c, etc.
    #dist_type = st.selectbox("Type of distributions for the variables", options=["Uniform Distribution", "Normal Distribution"])

    Iterations = int(st.number_input("Enter the number of iterations: ", min_value=1, step=1))
    Alpha = st.number_input("Enter alpha for confidence level intervals( alpha = 1 - confidence level )", min_value=0.0,step=0.01)

    if st.button("Run Simulation"):
        simulate = Monte_Carlo(num_iter=Iterations, temp_df=df, alpha=Alpha,var=Var, user_input=user_input)
        st.write("Simulation results")
        results = simulate.sim()

        #Data summary
        data_sum = {'value':simulate.summary()}
        data_sums_df = pd.DataFrame(data_sum, index=['Number of Trials', 'Mean','Std_Dev', 'Variance', 'Min','First_quartile','Median','Third_quartile',
                                                  'Max','Range','Mean_confidence','Median_confidence', 'Std_Dev_confidence'])
        st.header = "Summary of the results from Data"
        st.table(data_sums_df)

        #Plotting
        fig, ax = plt.subplots()
        results = [float(val) for val in results]
        ax.hist(results)
        ax.set_title("Monte Carlo Simulation Results")
        ax.set_xlabel("Values")
        ax.set_ylabel("Frequency")

        st.pyplot(fig)
