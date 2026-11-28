import csv
import pandas as pd
import openmeteo_requests
import requests_cache
from retry_requests import retry

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

buffer = []

def get_weather_data(date = "2024-11-15"):

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
  url = "https://historical-forecast-api.open-meteo.com/v1/forecast"
  params = {
    "latitude": 35.22,
    "longitude": -80.84,
    "start_date": date,
    "end_date": date,
    "hourly": ["temperature_2m", "dew_point_2m", "wind_speed_10m", "wind_direction_10m", "wind_gusts_10m", "cloud_cover", "precipitation"],
    "timezone": "America/New_York",
    "wind_speed_unit": "mph",
    "temperature_unit": "fahrenheit",
    "precipitation_unit": "inch",
  }
  hourly_dataframe = pd.DataFrame()

  try:
    responses = openmeteo.weather_api(url, params=params)

    # Process first location. Add a for-loop for multiple locations or weather models
    response = responses[0]
    
    hourly = response.Hourly()
    hourly_temperature_2m = hourly.Variables(0).ValuesAsNumpy()
    hourly_dew_point_2m = hourly.Variables(1).ValuesAsNumpy()
    hourly_wind_speed_10m = hourly.Variables(2).ValuesAsNumpy()
    hourly_wind_direction_10m = hourly.Variables(3).ValuesAsNumpy()
    hourly_wind_gusts_10m = hourly.Variables(4).ValuesAsNumpy()
    hourly_cloud_cover = hourly.Variables(5).ValuesAsNumpy()
    hourly_precipitation = hourly.Variables(6).ValuesAsNumpy()

    hourly_data = {"date": pd.date_range(
      start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
      end = pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
      freq = pd.Timedelta(seconds = hourly.Interval()),
      inclusive = "left"
    )}

    hourly_data["temperature_2m_deg_f"] = hourly_temperature_2m
    hourly_data["dew_point_2m_deg_f"] = hourly_dew_point_2m
    hourly_data["wind_speed_10m"] = hourly_wind_speed_10m
    hourly_data["wind_direction_10m"] = hourly_wind_direction_10m
    hourly_data["wind_gusts_10m"] = hourly_wind_gusts_10m
    hourly_data["cloud_cover"] = hourly_cloud_cover
    hourly_data["precipitation"] = hourly_precipitation

    hourly_dataframe = pd.DataFrame(data = hourly_data)
    print(hourly_dataframe.head(10))
  except Exception as e:
    print(f"Date: {date} | Error fetching weather data: {e}")
  
  return hourly_dataframe

def store_weather_data(data):
  global buffer
  if len(data) == 0:
    return
  buffer.append(data)
  filename = "data/charlotte_weather_nov_15.csv"
  try:
    with open(filename, mode='a', newline='') as file:
      writer = csv.DictWriter(file, fieldnames=data.keys())
      writer.writerows(buffer)
    buffer = []  # Clear buffer after writing to file
  except Exception as e:
    print(f"Error writing to file {filename}: {e} \n\n contents of buffer: {buffer}")

def store_weather_pd_to_csv(wx_data_all):
  filename = "data/charlotte_weather_nov_15.csv"
  try:
    wx_data_all.to_csv(filename, index=False)
  except Exception as e:
    print(f"Error writing to file {filename}: {e}")

if __name__ == "__main__":
    wx_data_all = pd.DataFrame()
    for year in range(2018, 2025):
      wx_data = get_weather_data(f"{year}-11-15")
      wx_data_all = pd.concat([wx_data_all, wx_data], ignore_index=True)
      store_weather_pd_to_csv(wx_data_all=wx_data_all)