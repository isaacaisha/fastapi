# dbtex-api commands eg.:

sudo systemctl daemon-reload
sudo systemctl restart dbtex-api.service
sudo systemctl status dbtex-api.service

sudo nginx -t
sudo systemctl restart nginx
sudo systemctl status nginx

sudo journalctl -u dbtex-api.service -f

# CONNECT POSTGRES
sudo -i -u postgres
sudo nano /var/lib/pgsql/data/postgresql.conf

# systemd
sudo nano /etc/systemd/system/dbtex-api.service

# nginx
sudo nano /etc/nginx/sites-available/dbtex-api.conf

# CREATE SSL CERTIFICATE
sudo dnf install certbot python3-certbot-nginx
sudo certbot --nginx

# link the configuration to enable it
sudo ln -s /etc/nginx/sites-available/dbtex-api /etc/nginx/sites-enabled/

sudo certbot certificates
sudo certbot --nginx -d dbtex-api.siisi.online -d www.dbtex-api.siisi.online

sudo openssl dhparam -out /etc/ssl/certs/dhparam.pem 2048

sudo systemctl enable certbot.timer
sudo certbot renew --dry-run

# kill all port runing
sudo lsof -t -iTCP:8001 -sTCP:LISTEN | xargs sudo kill

# Testing
/home/siisi/dbtex-api/venv/bin/gunicorn -b 0.0.0.0:8079 main:app

# Dockers
<!-- Docker -->
docker --version
docker-compose --version

sudo systemctl restart docker
sudo systemctl status docker

<!-- PROD -->
cd /home/siisi/dbtex-api
git pull
docker compose -f docker-compose-prod.yml pull
docker-compose -f docker-compose-prod.yml down
docker compose -f docker-compose-prod.yml up -d
docker compose -f docker-compose-prod.yml up -d --build --remove-orphans

<!-- DEV -->
docker compose -f docker-compose-dev.yml pull
docker-compose -f docker-compose-dev.yml down
docker compose -f docker-compose-dev.yml up -d
docker compose -f docker-compose-dev.yml up -d --build --remove-orphans
