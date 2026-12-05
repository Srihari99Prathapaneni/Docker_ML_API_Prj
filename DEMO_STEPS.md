# Live demo: loan approval model with Docker and Docker Hub

Replace `<username>` with your Docker Hub username everywhere.

## Before the demo
1. Install Docker Desktop and confirm: `docker --version`
2. Create a free Docker Hub account and log in once: `docker login`
3. Do one full dry run, so the base image is cached and the image already exists on Docker Hub as a backup.
4. Make the Docker Hub repository public if the audience will pull it.

## Step 1: Train and serve (explain the code)
- `train.py` trains a RandomForest classifier on 2,000 synthetic loan applicants (demo data, not real lending decisions) and saves `model.joblib`.
- `app.py` loads the model and returns Approved or Not approved with FastAPI.

## Step 2: Build the image
    docker build -t loan-approval-ml:1.0 .
The build trains the model, so the model is baked into the image.

## Step 3: Run and test
    docker run -d --name loan -p 8000:8000 loan-approval-ml:1.0
    docker ps
Open http://localhost:8000/docs and try the `/predict` endpoint, or use curl (Mac/Linux/Git Bash):

    curl -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"monthly_income":80000,"credit_score":750,"employment_years":5,"existing_emi":10000,"loan_amount":500000,"kyc_verified":true}'

Expected: "Approved" with a high approval_probability.

## Step 4: Push to Docker Hub
    docker login
    docker tag loan-approval-ml:1.0 <username>/loan-approval-ml:1.0
    docker push <username>/loan-approval-ml:1.0
Optional, for mixed Intel and Apple Silicon laptops:

    docker buildx build --platform linux/amd64,linux/arm64 -t <username>/loan-approval-ml:1.0 --push .

## Step 5: Pull and run as a teammate
    docker stop loan && docker rm loan
    docker rmi loan-approval-ml:1.0 <username>/loan-approval-ml:1.0
    docker pull <username>/loan-approval-ml:1.0
    docker run -d --name loan2 -p 8000:8000 <username>/loan-approval-ml:1.0
Call `/predict` again: same model, same answer, no Python installed.

## Cleanup
    docker stop loan2 && docker rm loan2

## If something goes wrong
- Port 8000 in use: change `-p 8000:8000` to `-p 8001:8000`, then use port 8001.
- Push denied: run `docker login` and check the tag starts with your username.
- Exec format error after a pull: the image was built for a different CPU; use the buildx command above.
- No curl on Windows PowerShell: use the `/docs` page in the browser.
