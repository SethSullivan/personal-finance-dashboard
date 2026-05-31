# Update your app after making changes

```bash
rsync -av --exclude='.venv' --exclude='.git' ~/Documents/apps/personal-finance-dashboard/ deploy@5.75.248.52:~/apps/personal-finance-dashboard/
ssh deploy@5.75.248.52 "cd ~/apps && docker compose up -d --build personal-finance-dashboard"
```

# Check running containers

```bash
docker compose ps
```

# View logs

```bash
docker compose logs -f personal-finance-dashboard
```

# Restart the dashboard

```bash
docker compose restart personal-finance-dashboard
```

# Stop everything

```bash
docker compose down
```

# Backup your SQLite database

```bash
cp ~/apps/personal-finance-dashboard/data/finance.sqlite ~/finance*backup*$(date +%Y%m%d).sqlite
```
