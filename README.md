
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

## Screenshots






**Employee Form**

<img width="1600" height="902" alt="Employee form" src="https://github.com/user-attachments/assets/4ed6e8da-5ba7-467b-a64c-ef645423ea66" />






**Employee List**

<img width="1600" height="902" alt="Employee list" src="https://github.com/user-attachments/assets/47ac33ad-cec4-4408-9953-24735b5c0114" />





**Target Groups**

<img width="1600" height="902" alt="Target groups" src="https://github.com/user-attachments/assets/0627e103-0bee-4abb-9c10-5d50f131649c" />






**AWS Database**

<img width="1600" height="902" alt="AWS Database" src="https://github.com/user-attachments/assets/11e14d6c-cff0-480a-9d7a-cb744d49e00e" />














