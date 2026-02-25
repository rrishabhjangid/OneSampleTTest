import streamlit as st
import numpy as np
from scipy.stats import t

# --- YOUR LOGIC ---
def ttest(data, mu0, alpha=0.05, alternative="two-sided"):
    data = np.array(data)
    n = len(data)
    xbar = np.mean(data)
    s = np.std(data, ddof=1)
    se = s / np.sqrt(n)
    t_cal = (xbar - mu0) / se
    df = n - 1

    if alternative == "two-sided":
        t_crit = t.ppf(1 - alpha/2, df)
        p_value = 2 * (1 - t.cdf(abs(t_cal), df))
        reject = abs(t_cal) > t_crit
    elif alternative == "greater":
        t_crit = t.ppf(1 - alpha, df)
        p_value = 1 - t.cdf(t_cal, df)
        reject = t_cal > t_crit
    elif alternative == "less":
        t_crit = t.ppf(alpha, df)
        p_value = t.cdf(t_cal, df)
        reject = t_cal < t_crit

    return {"xbar": xbar, "s": s, "t_cal": t_cal, "df": df, "p_value": p_value, "reject": reject}

# --- STREAMLIT FRONTEND ---
st.title("📊 One-Sample T-Test Calculator")

with st.sidebar:
    st.header("Parameters")
    mu0 = st.number_input("Hypothesized Mean ($\mu_0$)", value=0.0)
    alpha = st.slider("Significance Level (α)", 0.01, 0.10, 0.05)
    alt = st.selectbox("Alternative Hypothesis", ["two-sided", "greater", "less"])

# Data Input
data_input = st.text_area("Enter data (comma separated)", "10, 12, 9, 11, 12, 10, 14")
data = [float(x.strip()) for x in data_input.split(",") if x.strip()]

if st.button("Run Test"):
    results = ttest(data, mu0, alpha, alt)
    
    # Displaying Results
    col1, col2, col3 = st.columns(3)
    col1.metric("Sample Mean", f"{results['xbar']:.2f}")
    col2.metric("T-Statistic", f"{results['t_cal']:.3f}")
    col3.metric("P-Value", f"{results['p_value']:.4f}")

    if results['reject']:
        st.error(f"Decision: Reject the Null Hypothesis (p < {alpha})")
    else:
        st.success(f"Decision: Fail to Reject the Null Hypothesis (p > {alpha})")
    
    with st.expander("View Detailed Stats"):
        st.write(results)