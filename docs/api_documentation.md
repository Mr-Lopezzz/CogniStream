# CogniStream — API Documentation

## 1. Overview

CogniStream uses a FastAPI backend to provide developer analytics data to its React frontend.

The API reads the consolidated dashboard dataset from:

`data/reports/cognistream_dashboard_data.csv`

The backend uses Polars to read and process the CSV data before returning JSON responses.

## 2. Base URL

Local development:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## 3. API Endpoints

### 3.1 API Welcome Endpoint

**Method:** GET

**Endpoint:** `/`

**Description:** Returns basic API information.

Example response:

```json
{
  "project": "CogniStream",
  "message": "Developer Analytics API is running!",
  "version": "1.0.0"
}
```

### 3.2 Health Check

**Method:** GET

**Endpoint:** `/health`

**Description:** Checks whether the API service is running.

Example response:

```json
{
  "status": "healthy",
  "service": "CogniStream API"
}
```

### 3.3 Get All Developers

**Method:** GET

**Endpoint:** `/api/developers`

**Description:** Retrieves all developer records from the consolidated dashboard dataset.

Example response structure:

```json
{
  "total_developers": 5,
  "developers": [
    {
      "developer_id": "DEV001"
    }
  ]
}
```

The developer records contain the available columns from the dashboard CSV dataset.

### 3.4 Get Individual Developer

**Method:** GET

**Endpoint:** `/api/developers/{developer_id}`

**Description:** Retrieves the analytics record for a specific developer.

Example request:

`GET /api/developers/DEV001`

Example response structure:

```json
{
  "developer_id": "DEV001"
}
```

The actual response includes the remaining available analytics fields from the corresponding dashboard record.

## 4. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 404 | Dataset or requested developer not found |
| 500 | Server-side dataset reading error |

## 5. Error Handling

The backend handles the following situations:

### Missing Dataset

If the dashboard CSV file does not exist, the API returns HTTP 404.

```json
{
  "detail": "Dashboard dataset not found."
}
```

### Empty Dataset

If the CSV file contains no records, the API returns HTTP 404.

```json
{
  "detail": "Dashboard dataset is empty."
}
```

### Unreadable Dataset

If the dataset cannot be read, the API returns HTTP 500.

```json
{
  "detail": "Unable to read dashboard dataset."
}
```

### Developer Not Found

If the requested developer ID does not exist, the API returns HTTP 404.

```json
{
  "detail": "Developer not found."
}
```

## 6. Cross-Origin Resource Sharing (CORS)

The backend uses FastAPI's CORSMiddleware to allow frontend communication from these local origins:

- `http://localhost:5173`
- `http://localhost:4173`

These correspond to the configured frontend development and production preview addresses.

## 7. Running the Backend

Open PowerShell in the CogniStream project root and activate the virtual environment if it is not already active.

Run:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## 8. API Testing

The API is tested using Pytest and FastAPI TestClient.

The automated tests cover:

- Welcome endpoint
- Health check
- Retrieving all developers
- Retrieving an individual developer
- Handling unknown developer IDs
- Missing dashboard dataset
- Empty dashboard dataset
- Unreadable dashboard dataset

## 9. Conclusion

The CogniStream API provides a simple interface between the analytics pipeline and the frontend dashboard.

Its endpoints support developer data retrieval, service health checks, and basic error handling.