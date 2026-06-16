-e This file is a merged representation of the entire codebase, combined into a single document

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block or first three lines for files with .csv extensions

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- This file includes only .ipynb and .csv file contents in full or partial form
- All other file types are represented only through the directory structure
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files

# Directory Structure

````
./
air_quality.csv
fs_report.md
main.py
````
-e 
# Files
-e 
## File: air_quality.csv
````
Date,Time,CO(GT),PT08.S1(CO),NMHC(GT),C6H6(GT),PT08.S2(NMHC),NOx(GT),PT08.S3(NOx),NO2(GT),PT08.S4(NO2),PT08.S5(O3),T,RH,AH
10/03/2004,18.00.00,2.6,1360.0,150.0,11.9,1046.0,166.0,1056.0,113.0,1692.0,1268.0,13.6,48.9,0.7578
10/03/2004,19.00.00,2.0,1292.0,112.0,9.4,955.0,103.0,1174.0,92.0,1559.0,972.0,13.3,47.7,0.7255
````
-e 
## File: main.py
````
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
    ````
