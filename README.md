# **AtliQ Hotels Data Analysis \& Data Preparation Project**



## Project Overview



This project analyzes operational booking data from AtliQ Hotels, a fictional hospitality company, to uncover patterns in hotel bookings, room demand, and customer behavior.



The objective of the project is to transform multiple raw datasets into a clean, unified analytical dataset and extract meaningful insights that can support business decisions related to hotel performance, room utilization, and booking trends.



The project demonstrates fundamental data engineering and data analysis practices, including data exploration, data cleaning, dataset merging, and generation of analytical insights.



### Business Problem



Hotel chains generate large volumes of operational data from bookings, rooms, hotels, and time records. However, this information is often stored in separate datasets, making analysis difficult.



This project aims to:

* Combine multiple datasets into a unified structure
* Clean and prepare the data for analysis
* Explore booking patterns and operational performance
* Generate insights that can support data-driven decisions.



#### Dataset Description



The project works with a multi-table dataset structured using a dimensional data model.



##### Dimension Tables



These contain descriptive information.

* hotels.csv

   Contains information about hotel properties such as hotel name, location, and hotel category.

* rooms.csv

   Contains details about different room categories available in the hotels.

* date.csv

   Contains date-related attributes used for time-based analysis.



##### Fact Tables



These store transactional or event data.

* bookings.csv

   Contains detailed booking records including hotel ID, room category, booking status, and stay information.

* aggregated\_bookings.csv

   Contains summarized booking data useful for higher-level analysis.



#### Project Workflow



##### 1\. Data Extraction



* The raw datasets are loaded into Python using the Pandas library.
* This step involves importing the datasets and converting them into dataframes for further analysis.



##### 2\. Data Exploration



Initial exploration is performed to understand:

* dataset size
* column structure
* unique values
* missing data
* data distributions



This stage helps identify inconsistencies and potential data quality issues.



##### 3\. Data Cleaning



Cleaning operations include:

* handling missing values
* removing duplicate records
* standardizing column names
* validating data consistency



These steps ensure the dataset is reliable for analysis.



##### 4\. Data Integration



Multiple datasets are merged together to create a single unified analytical dataset.



The following joins are performed:

* Booking data joined with hotel information
* Booking data joined with room category information
* Booking data joined with date dimension



This produces a comprehensive dataset containing hotel details, room category information, booking records, and time attributes in one table.



##### 5\. Data Transformation



After merging the datasets, the resulting dataframe is further refined to prepare it for analysis.

This includes filtering unnecessary columns and structuring the data for easier querying and visualization.



##### 6\. Data Storage



The cleaned and integrated dataset is stored in the processed data layer.



File generated:

data/processed/hotel\_booking\_cleaned.csv



This dataset can now be used for further analysis, dashboards, or machine learning models.



#### Technologies Used



* Python
* Pandas
* NumPy
* Jupyter Notebook
* Data Cleaning Techniques
* Data Integration (Joins and Merges)
* Exploratory Data Analysis



#### Key Analysis Performed



The following analytical questions were explored:



* Which hotels receive the highest number of bookings
* Which room categories are most frequently booked
* Booking distribution across different hotel properties
* Booking trends based on time attributes
* Patterns in booking and occupancy behavior



#### Key Insights



The analysis reveals patterns in room demand, hotel performance, and booking trends that could help hotel management improve operational efficiency and revenue planning.



Examples of insights derived include:



* Identification of high-demand room categories
* Understanding hotel-level booking performance
* Detection of booking patterns across time periods
* Observing variations in booking behavior across properties.



#### Future Improvements



This project can be extended further by:



* Building automated ETL pipelines
* Creating interactive dashboards using Power BI or Tableau
* Performing predictive analysis on booking demand
* Implementing machine learning models for occupancy forecasting



#### Learning Outcomes



Through this project, the following skills were practiced:



* Data exploration and understanding real-world datasets
* Data cleaning and preprocessing
* Joining multiple datasets using keys
* Preparing structured datasets for analysis
* Organizing data projects using industry-style repository structures



#### Conclusion



This project demonstrates how raw operational data from multiple sources can be transformed into a structured analytical dataset. The workflow highlights the importance of data preparation and integration in building reliable data-driven insights for business decision-making.

