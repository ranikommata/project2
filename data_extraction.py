import pandas as pd

df=pd.read_csv("internet_usage_sample.csv",parse_dates=['timestamp'])
print(df.head(3))
df['year']=df['timestamp'].dt.year
print(df.head(3))

df['hour']=df['timestamp'].dt.hour
df['day']=df['timestamp'].dt.day_name()
print(df.tail(5))
print(df.head(20))

df_groupbyhour=df.groupby(df['timestamp'].dt.hour)['data_mb'].sum()
print(df_groupbyhour)

df_groupbyDayname=df.groupby(df['timestamp'].dt.day_name())['data_mb'].sum()
print(df_groupbyDayname)

print(df['data_mb'].max())