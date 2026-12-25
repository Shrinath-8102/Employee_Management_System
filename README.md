# Employee Management System

Flask + MySQL (Amazon RDS) employee management app deployed on AWS.

## AWS Architecture
- Application Load Balancer
- Auto Scaling Group (min 2 instances, across 2 Availability Zones)
- EC2 with Gunicorn + Nginx
- Amazon RDS (MySQL)

## Run locally
pip install -r requirements.txt

Create a `.env` file:
DB_HOST=your-rds-endpoint
DB_USER=your-user
DB_PASSWORD=your-password
DB_NAME=your-database

python app.py
