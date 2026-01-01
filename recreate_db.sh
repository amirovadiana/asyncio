export PGPASSWORD=147
psql --host 127.0.0.1 -p 5431 -U user -d postgres -c "drop database characters"
psql --host 127.0.0.1 -p 5431 -U user -d postgres -c "create database characters"