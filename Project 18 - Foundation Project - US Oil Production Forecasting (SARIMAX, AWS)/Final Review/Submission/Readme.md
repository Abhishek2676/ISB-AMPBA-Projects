# Foundation project – Oil Production Forecast

## Problem Statement

We want to build a **time series forecasting model** using the historical oil production dataset in order to predict **future monthly oil production** for:

- Short term: next **6 months**
- Long term: next **24 months (2 years)**

These forecasts can help decision-makers plan:

- Supply and capacity
- Storage and logistics
- Policy and investment decisions

The solution is implemented using a **SARIMAX model**, exposed through a **Flask API**, containerized with **Docker**, and deployed on **AWS EC2 using ECR**.

---

## PHASE 1: Model Building and Local Deployment

### Step 1: Performing EDA, Data Cleaning and Pre-processing

1. Load the `us_oil_production_data_new.csv` file and extract the **Oil production** time series.
2. Perform **EDA**:
   - Plot **line charts** of oil production over time to understand overall trend.
   - Decompose the series into **Trend, Seasonality, and Residual** using `seasonal_decompose`.
   - Check for **missing values**, outliers, and unusual spikes.
3. Basic **data preprocessing**:
   - Parse date columns (e.g., `Jan-08`, `Feb-08`) into a proper **DatetimeIndex** with monthly frequency.
   - Handle missing values using **forward fill** and **backward fill**.
   - Ensure the data is a clean, continuous **monthly time series**.

---

### Step 2: Model Building (SARIMAX)

1. Split the time series into:
   - **Train set**: all but the last N months  
   - **Test set**: last **24 months** (hold-out set)
2. Fit a **SARIMAX** model on the training data with appropriate `(p, d, q)` and seasonal `(P, D, Q, 12)` parameters.
3. Optionally perform a **small grid search** over SARIMAX hyperparameters to improve performance.
4. Forecast over the **test period** and compute time series evaluation metrics:
   - **MAE** (Mean Absolute Error)
   - **RMSE** (Root Mean Squared Error)
   - **MAPE** (Mean Absolute Percentage Error)
5. Compare the metrics against the **success criterion**:
   - Target: **MAPE < 2.5%** on the test period
6. Once the model meets (or reasonably approaches) the success criteria, save the trained model (e.g., as a `.pkl` using `joblib`).

---

### Step 3: Build a Flask App and Create an API Endpoint

1. Create a **Flask app** (`app.py`) that:
   - Loads the trained SARIMAX model and preprocessing logic.
   - Exposes a `/forecast` endpoint (POST or GET) that:
     - Accepts input such as forecast horizon (e.g., 6 or 24 months).
     - Returns predicted **future monthly oil production** as JSON.
2. Run the Flask app locally on port **5000** or **8000** (for example):

   ```bash
   python app.py

________________________________________
PHASE 2: Dockerization

Step 1: Create a docker image
docker build -t oil-production-forecast .   

Step 2: Run the docker container
docker run -p 8000:8000 oil-production-forecast

Step3: Validate the API endpoint using Postman app by hitting a post request
________________________________________
PHASE 3: Deployment on AWS

Step 1: Create EC2 Instance (Ubuntu)
1.Go to EC2 > Launch Instance
2.Choose Ubuntu 22.04 LTS as AMI
3.Select instance type: free tier eligible (t2.micro or t3.micro)
4.Create or use an existing key pair
5.Allocate storage
6.Create a new Security Group with these inbound rules:
   SSH (port 22) from My IP
   HTTP (port 80) from 0.0.0.0/0
   Custom TCP (port 8501) from 0.0.0.0/0 (for Streamlit app)
7.Launch instance
________________________________________
Step 2: Create ECR Repository
1.Go to ECR > Create Repository
2.Name: oil-production-forecast
3.Set visibility as private
4.Note the repository URI
________________________________________
Step 3: IAM Setup
IAM User for Local Machine:
1.Go to IAM > Users > Add User
2.Set name (e.g., ecr-user)
3.Attach policy: AdministratorAccess
4.click on user > security credentials > create access keys and download acceskeys.csv
IAM Role for EC2:
1.Go to IAM > Roles > Create Role
2.Use Case: EC2
3.Attach policy: AmazonEC2ContainerRegistryFullAccess
4.Name the role: ec2-ecr-role
5.Attach this role to your EC2 instance under Actions > Security > Modify IAM Role
________________________________________
Step 4: Install and Configure AWS CLI
1.Download and install AWS CLI v2
2.Open terminal and verify installation:
aws --version
3.Configure CLI:
aws configure
	Enter Access Key ID from IAM user
	Enter Secret Access Key
	Region: us-east-1
	Output format: json
________________________________________
Step 5: Navigate to Project and Push Docker Image
1.Open terminal and move to your project folder:
cd /path/to/project-directory
This folder should include:
	Dockerfile
	requirements.txt
	Streamlit app script
	Any .pkl, .joblib, or model files
2.Authenticate Docker to ECR (you can get these commands(Authenticate,build,push) from AWS ECR console --> view push commands):
aws ecr get-login-password --region eu-north-1 \                                
  | docker login \                                                    
      --username AWS \      
      --password-stdin 448734340560.dkr.ecr.eu-north-1.amazonaws.com
3.Build and tag the image:
docker build -t oil-production-forecast .
docker tag oil-production-forecast:latest 448734340560.dkr.ecr.eu-north-1.amazonaws.com/oil-production-forecast:latest
4.Push image to ECR:
docker push 448734340560.dkr.ecr.eu-north-1.amazonaws.com/oil-production-forecast:latest
________________________________________
Step 6: Connect to EC2 via SSH using Terminal

ssh -i bank_model_key.pem ubuntu@<EC2-PUBLIC-IP>
________________________________________
Step 7: Install Docker and AWS CLI

sudo apt update
sudo apt install -y docker.io
sudo systemctl start docker
sudo usermod -aG docker ubuntu
newgrp docker
Install AWS CLI:

curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
Verify:

docker --version
aws --version
________________________________________
Step 8: Authenticate Docker to ECR (IAM Role Auto Used) -(get this command from aws ECR--> view push commands)

aws ecr get-login-password --region eu-north-1 | docker login --username AWS --password-stdin 448734340560.dkr.ecr.eu-north-1.amazonaws.com/
________________________________________
Step 11: Pull Docker Image and Inspect
1.Pull the image:
docker pull 448734340560.dkr.ecr.eu-north-1.amazonaws.com/oil-production-forecast:latest

2.View image:
docker images
________________________________________
Step 9: Run Docker Container


docker run -d \
  --name bank-model \
  -p 5000:5000 \
  448734340560.dkr.ecr.eu-north-1.amazonaws.com/oil-production-forecast:latest

Validate in Postman:

Validate the API endpoint using Postman app by hitting a post request on the http://<EC2-PUBLIC-IP>:8501/predict URL by passing a sample JSON in the body. Once it returns a status code of 200 along with a valid response, we can conclude that our API end point is working.


________________________________________
Final step:
Terminate all the EC2 instances, delete docker image, container, ECR, IAM roles

