# Spark Docker Cluster para Máquina Local

Este repositorio contiene una configuración de Docker Compose para levantar un clúster de Spark (Master, Worker y History Server) de forma local, ideal para desarrollo y pruebas.

## Requisitos
- Docker y Docker Compose

## Servicios Incluidos
- **Spark Master**: [http://localhost:8080](http://localhost:8080)
- **Spark Worker**: [http://localhost:8081](http://localhost:8081)
- **Spark History Server**: [http://localhost:18080](http://localhost:18080)
- **Application UI**: [http://localhost:4040](http://localhost:4040) (Durante ejecución)

## Cómo empezar
1. Levantar el clúster:
   ```bash
   docker-compose up -d
   ```
2. Ejecutar el script de ejemplo:
   ```bash
   docker exec -it spark-docker-container-spark-master-1 spark-submit --master spark://spark-master:7077 /opt/bitnami/spark/apps/example.py
   ```
