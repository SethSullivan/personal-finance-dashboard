set dotenv-load

# Throws an error if DATABASE_URL is missing
ip_addr := env("ip_address")

default: lint test
lint:
    just --fmt --unstable --check
    uvx ruff check --fix .
    uvx ruff format --check

test:
    uvx pytest --maxfail=1 

deploy: lint test
    # Deploy the application to the server
    @echo "Deploying application to {{ ip_addr }}..."
    # Copy over to vps
    rsync -avzP --exclude='.venv' --exclude='.git' ~/Documents/apps/personal-finance-dashboard deploy@5.75.248.52:~/apps
    # ssh in and Run docker compose, from apps/ which will rebuild all apps
    ssh deploy@{{ ip_addr }} 'cd apps/personal-finance-dashboard;docker compose up -d --build'

    @echo "Deployment complete."
