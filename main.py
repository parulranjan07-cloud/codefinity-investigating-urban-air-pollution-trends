import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
# Load cleaned dataset
df = pd.read_csv("air_quality.csv")
df.head()
# Your code starts here
#Plotting hourly CO(GT) data
df['Hour'] = pd.to_datetime(df['Time'], format='%H.%M.%S').dt.hour
hourly_avg = df.groupby('Hour')['CO(GT)'].mean().reset_index()
print(hourly_avg)
plt.figure(figsize=(8,4))
plt.plot(hourly_avg['Hour'], hourly_avg['CO(GT)'], marker = 'o')
plt.xlabel('Hour of the day')
plt.ylabel('Hourly average CO(GT) (mg/m³)')
plt.title('Hourly Average CO(GT) levels')
plt.grid(True)
plt.show()
#Plotting montly NO(GT) data
df['Month'] = pd.to_datetime(df['Date'], format = '%d/%m/%Y').dt.month
NO2_avg = df.groupby('Month')['NO2(GT)'].mean().reset_index()
print("Average NO2(GT) concentration by month:")
print(NO2_avg.to_string(index=False))
plt.figure(figsize=(8,4))
plt.bar(NO2_avg['Month'],NO2_avg['NO2(GT)'],color ='blue')
plt.xlabel('Month')
plt.ylabel('Average NO2(GT) levels (µg/m³)')
plt.title('Average NO2(GT) concentration by Month')
plt.xticks(NO2_avg['Month'])
plt.grid(axis ='y')
plt.show()
df.head()
print("Data points for scatter plot (first 10 rows):")
print(df[['C6H6(GT)','NOx(GT)']].head(10).to_dict(orient ='records'))
plt.figure(figsize=(8,4))
plt.scatter(df['C6H6(GT)'],df['NOx(GT)'],alpha= 0.6, edgecolors='black')
plt.xlabel('C6H6(GT) Benzene concentration')
plt.ylabel('NOx(GT) concentration')
plt.title("Relationship between C6H6(GT) and NOx(GT)")
plt.grid(True)
plt.show()
#Compare average T and RH for lowest and highest CO(GT)
df['Day'] = pd.to_datetime(df['Date'], format = '%d/%m/%Y').dt.day
avg_CO = df.groupby('Day')[['CO(GT)','T','RH']].mean().reset_index()
high_CO = avg_CO.nlargest(3,'CO(GT)')
low_CO = avg_CO.nsmallest(3,'CO(GT)')
avg_high_CO = high_CO[['T','RH']].mean().rename('High CO Avg')
avg_low_CO = low_CO[['T','RH']].mean().rename('Low CO Avg')
comparision_CO = pd.concat([avg_high_CO,avg_low_CO],axis=1)
print("Three highest days:")
print(high_CO.to_string(index=False))
print("Three lowest days:")
print(low_CO.to_string(index=False))
print("\nAverage temprature and humidity:")
print(comparision_CO)
labels = ['Temperature (°C)', 'Relative Humidity (%)']
high_vals = [avg_high_CO['T'], avg_high_CO['RH']]
low_vals = [avg_low_CO['T'], avg_low_CO['RH']]
x = range(len(labels))
plt.figure(figsize=(6,4))
plt.bar([i-0.2 for i in x], high_vals, width=0.4, label='High CO Days')
plt.bar([i+0.2 for i in x], low_vals, width=0.4, label='Low CO Days')
plt.xticks(x,labels)
plt.ylabel('Average value')
plt.title("Average T and RH: High vs Low days")
plt.grid(axis='x')
plt.show()
#Calculate correlation
df.head()
pairs = {'PT08.S1(CO)':'CO(GT)',
          'PT08.S2(NMHC)':'NMHC(GT)',
          'PT08.S3(NOx)':'NOx(GT)',
           'PT08.S4(NO2)':'NO2(GT)',
            'PT08.S5(O3)':None
}
correlations={}
for sensor, reference in pairs.items():
    if sensor and reference in df.columns:
        corr = df[sensor].corr(df[reference])
        correlations[f"{sensor} vs {reference}"] = corr
print("Correlations between sensors and reference concentration:")
for desc,value in correlations.items():
    print(f"{desc}: {value:.3f}")
#for sensor, reference in pairs.items():
    #if sensor and reference in df.columns:
        #plt.figure(figsize=(8,4))
        #plt.scatter(df[sensor],df[reference],alpha= 0.6, edgecolors='black')
        #plt.xlabel(f"{sensor} readings")
        #plt.ylabel(f"{reference} concentrations")
        #plt.title(f"Scatter plot {sensor} vs {reference}")
        #plt.grid(True)
        #plt.show()
#spear_correlations={}
#for sensor, reference in pairs.items():
    #if sensor and reference in df.columns:
        #corr = df[sensor].corr(df[reference], method = 'spearman')
        #spear_correlations[f"{sensor} vs {reference}"] = corr
#print("Spearman correlations between sensors and reference concentration:")
#for desc,value in spear_correlations.items():
    #print(f"{desc}: {value:.3f}")

#Comparing T and RH for highest and lowest NOx(GT)
df['Hour'] = pd.to_datetime(df['Time'], format = '%H.%M.%S').dt.hour
avg_NO = df.groupby('Hour')[['NOx(GT)','T','RH']].mean().reset_index()
high_NO = avg_NO.nlargest(1,'NOx(GT)')
low_NO = avg_NO.nsmallest(1,'NOx(GT)')
avg_high_NO = high_NO[['T','RH']].mean().rename('High NOx Avg')
avg_low_NO = low_CO[['T','RH']].mean().rename('Low NOx Avg')
comparision_NO = pd.concat([avg_high_NO,avg_low_NO],axis=1)
print("Three highest days:")
print(high_NO.to_string(index=False))
print("Three lowest days:")
print(low_NO.to_string(index=False))
print("\nAverage temprature and humidity:")
print(comparision_NO)