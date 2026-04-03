# secure-aws-payments
# Secure AWS Payments API Infrastructure (Terraform + LocalStack)

## 📌 Project Overview

This project demonstrates how to build a **secure, serverless payments processing infrastructure** using **Terraform (Infrastructure as Code)** and **LocalStack (local AWS environment)**.

The system simulates a fintech workflow where a payment event uploaded to S3 triggers a Lambda function, which processes the data and stores it in DynamoDB — all secured with encryption and least-privilege access.

---

## 🏗️ Architecture

### Components Used:

* **S3 Bucket** → Stores payment event files
* **Lambda Function** → Processes payment events
* **DynamoDB Table** → Stores transaction records
* **IAM Role & Policy** → Secure access (least privilege)
* **KMS Key** → Encryption at rest
* **LocalStack** → Local AWS cloud simulation
* **Terraform** → Infrastructure provisioning

### 🔄 Workflow:

1. Upload `payment.json` to S3 bucket
2. S3 triggers Lambda (`s3:ObjectCreated`)
3. Lambda reads file and processes data
4. Data is stored in DynamoDB

---

## 📁 Project Structure

```
fintech-infra/
├── src/
│   └── process_payment.py
├── docker-compose.yml
├── main.tf
├── variables.tf
├── outputs.tf
├── compliance_check.sh
├── .env.example
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Install Prerequisites

* Docker
* Docker Compose
* Terraform
* AWS CLI

---

### 2. Start LocalStack

```bash
docker-compose up -d
```

Check:

```bash
docker ps
curl http://localhost:4566/health
```

---

### 3. Configure Environment

```bash
cp .env.example .env
source .env
```

---

### 4. Initialize Terraform

```bash
terraform init
```

---

### 5. Create Workspaces

```bash
terraform workspace new dev
terraform workspace new staging
terraform workspace select dev
```

---

### 6. Deploy Infrastructure

```bash
terraform apply -auto-approve
```

---

## 🧪 Testing the Workflow

### 1. Create Test File

```bash
echo '{"paymentId": "123", "amount": 100}' > payment.json
```

---

### 2. Upload to S3

```bash
aws s3 cp payment.json s3://fintech-dev --endpoint-url=http://localhost:4566
```

---

### 3. Verify DynamoDB

```bash
aws dynamodb scan \
  --table-name transactions-dev \
  --endpoint-url=http://localhost:4566
```

---

## ✅ Sample Output

```
{
  "Items": [
    {
      "ObjectKey": {"S": "payment.json"},
      "Status": {"S": "PROCESSED"},
      "Bucket": {"S": "fintech-dev"},
      "TransactionID": {"S": "payment.json-2026-04-03"}
    }
  ]
}
```

---

## 🔐 Security Features

* ✅ **Encryption at Rest**

  * S3 and DynamoDB encrypted using KMS

* ✅ **Least Privilege IAM**

  * Only required permissions granted
  * No wildcard (*) usage

* ✅ **S3 Public Access Blocked**

  * Prevents accidental data exposure

---

## 🛡️ Compliance Check

Run:

```bash
chmod +x compliance_check.sh
./compliance_check.sh dev
```

### Output:

```
Running checks...
S3, DynamoDB, IAM configured ✅
No public access ✅
Encryption enabled ✅
```

---

## 🌍 Multi-Environment Support

Terraform workspaces used:

* `dev`
* `staging`

Example:

```bash
terraform workspace select staging
terraform plan
```

---

## 🚀 Key Learnings

* Infrastructure as Code using Terraform
* Local cloud simulation using LocalStack
* Secure cloud architecture design
* IAM least privilege implementation
* Event-driven serverless workflows

---

## 📌 Conclusion

This project successfully demonstrates how to build a **secure, scalable, and compliant AWS infrastructure** locally before deploying to production.

It follows real-world best practices used in **fintech and cloud engineering environments**.

---

## 👩‍💻 Author

Pravallika
