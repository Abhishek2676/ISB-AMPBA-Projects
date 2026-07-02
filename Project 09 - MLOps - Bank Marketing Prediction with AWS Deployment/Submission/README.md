COMPLETE GUIDE: Deploy Dockerized App Using AWS EC2, ECR, IAM
________________________________________
PHASE 1: AWS CONSOLE SETUP
________________________________________
Step 1: Create EC2 Instance (Ubuntu)
1.Go to EC2 > Launch Instance
2.Choose Ubuntu 22.04 LTS as AMI
3.Select instance type: free tier eligible (t2.micro or t3.micro)
4.Create or use an existing key pair
5.Allocate storage
6.Create a new Security Group with these inbound rules:
   SSH (port 22) from My IP
   HTTP (port 80) from 0.0.0.0/0
   TCP (port 8000) from 0.0.0.0/0
7.Launch instance
________________________________________
Step 2: Create ECR Repository
1.Go to ECR > Create Repository
2.Name: ampba_ct_bank_repo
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
4.Name the role: ampba_ct_ec2-ecr-role
5.Attach this role to your EC2 instance under Actions > Security > Modify IAM Role
________________________________________
PHASE 2: LOCAL MACHINE SETUP
________________________________________
Step 6: Install and Configure AWS CLI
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
Step 7: Navigate to Project and Push Docker Image
1.Open terminal and move to your project folder:
cd /path/to/project-directory
This folder should include:
	Dockerfile
	requirements.txt
	app script
	Any .pkl, .joblib, or model files
2.Authenticate Docker to ECR (you can get these commands(Authenticate,build,push) from AWS ECR console --> view push commands):
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin 843135096224.dkr.ecr.ap-south-1.amazonaws.com
3.Build and tag the image:
docker build -t ampba_ct_bank_repo .
docker tag ampba_ct_bank_repo:latest 843135096224.dkr.ecr.ap-south-1.amazonaws.com/ampba_ct_bank_repo:latest
4.Push image to ECR:
docker push 843135096224.dkr.ecr.ap-south-1.amazonaws.com/ampba_ct_bank_repo:latest
________________________________________
PHASE 3: EC2 SETUP AND DEPLOYMENT
________________________________________
Step 8: Install Docker and AWS CLI

sudo apt update
sudo apt install unzip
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
Step 9: Authenticate Docker to ECR (IAM Role Auto Used) -(get this command from aws ECR--> view push commands)

aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin 843135096224.dkr.ecr.ap-south-1.amazonaws.com
________________________________________
Step 10: Pull Docker Image and Inspect
1.Pull the image:
docker pull 843135096224.dkr.ecr.ap-south-1.amazonaws.com/ampba_ct_bank_repo:latest

2.View image:
docker images
________________________________________
Step 11: Run Docker Container

docker run -d \
  --name ampba_ct_bank_marketing-container \
  -p 8000:8000 \
  843135096224.dkr.ecr.ap-south-1.amazonaws.com/ampba_ct_bank_repo:latest

Command to check Port health in EC2 instance:
curl http://localhost:8000/health

Open in browser:

http://<EC2-PUBLIC-IP>:8000
________________________________________
Step 12: Test Endpoint:
curl http://<EC2_PUBLIC_IP>:8000/health

Test Prediction Output on Local Console:

Code:
curl -X POST "http://<EC2_PUBLIC_IP>:8000/predict" ^
     -H "Content-Type: application/json" ^
     --data "@payload.json"


curl -X POST "http://<EC2_PUBLIC_IP>:8000/predict" ^
     -H "Content-Type: application/json" ^
     --data "@payload2.json"
________________________________________
Step 13: Useful Docker Commands
View running containers:
docker ps

View all containers (including stopped):
docker ps -a

View container logs:
docker logs ampba_ct_bank_marketing-container

Stop a container:
docker stop ampba_ct_bank_marketing-container

Remove a container:
docker rm ampba_ct_bank_marketing-container

Restart a container:
docker restart ampba_ct_bank_marketing-container

Remove a Docker image:
docker rmi 843135096224.dkr.ecr.ap-south-1.amazonaws.com/ampba_ct_bank_repo:latest

Clean unused Docker objects (images, containers, volumes):
docker system prune -a

