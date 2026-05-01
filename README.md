# Docker Spark Cluster for Local Development

A production-ready, local Spark environment using Docker Compose. This setup provides a complete Apache Spark cluster including a Master, Worker, and a History Server to visualize application details after execution.

## Features

- **Apache Spark 3.5.1** (Bitnami distribution).
- **Spark Master & Worker** architecture.
- **Spark History Server** enabled to persist application logs.
- **Pre-configured event logging** to local storage.
- **Example PySpark application** included.

## Prerequisites

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

## Service Interfaces

Once the cluster is running, you can access the following web interfaces:

| Service | URL | Description |
| --- | --- | --- |
| **Spark Master UI** | [http://localhost:8080](http://localhost:8080) | Cluster status and worker management. |
| **Spark Worker UI** | [http://localhost:8081](http://localhost:8081) | Details of the individual worker node. |
| **Spark History Server** | [http://localhost:18080](http://localhost:18080) | Historical view of finished applications. |
| **Application UI** | [http://localhost:4040](http://localhost:4040) | Live execution details (active only during run). |

## Quick Start

### 1. Launch the Cluster

Run the following command to start all services in the background:

```bash
docker-compose up -d
```

### 2. Run the Example Application

Submit the provided PySpark script to the cluster:

```bash
docker exec -it spark-docker-container-spark-master-1 spark-submit \
  --master spark://spark-master:7077 \
  /opt/bitnami/spark/apps/example.py
```

### 3. Verify Results

- Check the **Spark Master UI** at `localhost:8080` to see the application running.
- After the script finishes (it waits for 60 seconds), visit the **History Server** at `localhost:18080` to see the **Stages** and **SQL** query plans.

## Project Structure

- `apps/`: Place your PySpark scripts here. This directory is mounted into the containers.
- `spark-events/`: Local directory where Spark event logs are stored (mapped to the History Server).
- `docker-compose.yml`: Defines the infrastructure and environment variables.

## Customization

You can adjust memory and core settings for the worker in the `docker-compose.yml` file:

```yaml
- SPARK_WORKER_MEMORY=1G
- SPARK_WORKER_CORES=1
```
