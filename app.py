import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from forecast import loaddate
import seaborn as sns 
import numpy as np

st.set_page_config(page_title='Internet Usage Analysis')
st.title("Internet Usage Analysis")

tab1, tab2, tab3, tab4, tab5 = st.tabs(['Pie Chart', 'Bar Chart', 'Heat Map', 'Detect Anamoly', 'Recommendation'])

with tab1:
    st.header('Pie Chart Analysis')
    uploaded_file = st.file_uploader('Upload CSV file', type='csv')

    if uploaded_file:
        df = loaddate(uploaded_file)

        required_cols = {'timestamp', 'data_mb', 'device'}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain: timestamp, data_mb, device")
            st.stop()

        device_data = df.groupby('device')['data_mb'].sum()

        # Pie chart
        fig, ax = plt.subplots(figsize=(7, 7))
        ax.pie(device_data, labels=device_data.index, autopct='%1.1f%%', startangle=140)
        ax.set_title('Total MB Usage by Device')
        ax.axis('equal') 

        st.pyplot(fig)
        st.caption('@ rani kommata 2025')

with tab2:
    st.header("Bar Chart: MB Usage by Application")
    uploaded_file = st.file_uploader("Upload CSV file", type="csv", key="bar_chart")

    if uploaded_file:
        df = loaddate(uploaded_file)

        # Check required columns
        required_cols = {'timestamp', 'data_mb', 'application'}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain: timestamp, data_mb, application")
            st.stop()

        # Group and sort by application
        app_usage = df.groupby('application')['data_mb'].sum().sort_values(ascending=False)

        # Plot bar chart using matplotlib
        fig, ax = plt.subplots(figsize=(10, 5))
        app_usage.plot(kind='bar', ax=ax, color='skyblue')
        ax.set_title('Total MB Usage by Application')
        ax.set_xlabel('Application')
        ax.set_ylabel('Total MB Used')
        plt.xticks(rotation=45)
        st.pyplot(fig)

        st.caption('@ copyrights by rani2025')

with tab3:
    st.header("Heatmap: MB Usage by Application and Date")
    uploaded_file = st.file_uploader("Upload CSV file", type="csv", key="heatmap")

    if uploaded_file:
        df = loaddate(uploaded_file)

        # Validate required columns
        required_cols = {'timestamp', 'data_mb', 'application'}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain: timestamp, data_mb, application")
            st.stop()

        # Convert timestamp to date only
        df['date'] = pd.to_datetime(df['timestamp']).dt.date

        # Pivot table: rows = application, columns = date, values = sum of data_mb
        heatmap_data = df.pivot_table(index='application', columns='date', values='data_mb', aggfunc='sum', fill_value=0)

        # Plot heatmap
        fig, ax = plt.subplots(figsize=(12, 6))
        sns.heatmap(heatmap_data, cmap='YlGnBu', linewidths=0.5, linecolor='gray', annot=True, fmt='.0f')
        ax.set_title('MB Usage Heatmap by Application and Date')
        st.pyplot(fig)

        st.caption('@ rani kommata 2025')

with tab4:
    st.header("Anomaly Detection in Internet Usage")
    uploaded_file = st.file_uploader("Upload CSV file", type="csv", key="anomaly_detection")

    if uploaded_file:
        df = loaddate(uploaded_file)
        # Ensure required columns exist
        required_cols = {'timestamp', 'data_mb'}
        if not required_cols.issubset(df.columns):
            st.error("CSV must contain: timestamp, data_mb")
            st.stop()

        # Convert timestamp to datetime (if not already done by loaddate)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')

        # Simple anomaly detection:
        # Calculate the rolling statistics (here we use overall mean and std)
        mean_usage = df['data_mb'].mean()
        std_usage = df['data_mb'].std()

        # Anomaly threshold: data points greater than mean + 3*std are flagged as anomalies.
        threshold = mean_usage + 3 * std_usage
        df['anomaly'] = df['data_mb'] > threshold

        # Plot the usage and mark the anomalies
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(df['timestamp'], df['data_mb'], label='Data Usage', color='blue', marker='o', linestyle='-')
        # Mark anomalies in red:
        anomalies = df[df['anomaly']]
        ax.scatter(anomalies['timestamp'], anomalies['data_mb'], color='red', label='Anomaly', s=100)
        ax.axhline(threshold, color='orange', linestyle='--', label=f'Threshold ({threshold:.1f} MB)')

        ax.set_title("Anomaly Detection in Internet Usage")
        ax.set_xlabel("Timestamp")
        ax.set_ylabel("Data MB")
        ax.legend()
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # Optionally, show some statistics and the anomaly rows:
        st.write("**Mean Usage:**", round(mean_usage, 2))
        st.write("**Standard Deviation:**", round(std_usage, 2))
        st.write("**Anomaly Threshold (Mean + 3*STD):**", round(threshold, 2))
        st.write("**Detected Anomalies:**", anomalies[['timestamp', 'data_mb']])
     
        st.caption('@ rani kommata 2025')


with tab5:
    st.header("Recommendations")

    uploaded_file = st.file_uploader("Upload a CSV file", key="recommendation", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        # Check for required columns
        if not {'device', 'data_mb'}.issubset(df.columns):
            st.error("CSV must contain 'device' and 'data_mb' columns.")
        else:
            # Sum data usage per device
            usage_per_device = df.groupby('device')['data_mb'].sum().sort_values(ascending=False)

            st.subheader("Total Data Usage Per Device")
            st.table(usage_per_device)

            st.subheader("Recommendations")

            for device, usage in usage_per_device.items():
                if usage > 10000:  # Threshold, you can change this
                    st.markdown(f"**{device}:** High data usage detected ({usage} MB). Consider upgrading your plan or limiting heavy usage.")
                elif usage > 5000:
                    st.markdown(f"**{device}:** Moderate data usage ({usage} MB). Monitor usage to avoid overages.")
                else:
                    st.markdown(f"**{device}:** Low data usage ({usage} MB). Current plan should be sufficient.")
                
            st.caption('@ rani kommata 2025')

