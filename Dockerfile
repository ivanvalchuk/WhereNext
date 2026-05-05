FROM apache/airflow:3.2.1-python3.13

# copy requirements into container
COPY requirements.txt /

# install dependencies
RUN pip install --no-cache-dir -r /requirements.txt