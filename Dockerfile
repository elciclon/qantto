# Use an official Python runtime as the base image
FROM python:3.9

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /app

# Install dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt


# Copy the Django project code to the container
COPY . /app/

#RUN ./manage.py collectstatic --no-input

# Expose the port on which the Django app will run (change as needed)
EXPOSE 8000

# Run the Django development server
CMD /bin/bash entrypoint.sh
