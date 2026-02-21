# ka-chow-notification-service

> **Service:** Notification & Events  
> **Port:** 8004  
> **Team:** Platform  
> **Database:** `fb_notifications` (PostgreSQL)

## Service Overview

The Notification Service is an event sink that listens for internal system events (e.g., `ORDER_CREATED`) and dispatches notifications via simulated Email or SMS channels. It also maintains a persistent log of all dispatched notifications.

## Architecture Role

```
API Gateway → [Notification Service :8004] → User/Customer (Email/SMS)
                       ↑
           Event sink called by every other microservice
```

## API Reference

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/v1/events` | Submit event for notification processing |

## Configuration

| Variable | Required | Description |
|----------|----------|-------------|
| `NOT_DATABASE_URL` | ✅ | PostgreSQL async DSN |

## Running Locally

```bash
docker-compose up -d
```
