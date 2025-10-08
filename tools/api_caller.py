import requests
from typing import Optional, Dict, Any

def call_api(
    url: str,
    method: str = "GET",
    headers: Optional[Dict[str, str]] = None,
    params: Optional[Dict[str, Any]] = None,
    body: Optional[Dict[str, Any]] = None,
    timeout: int = 10
) -> Dict[str, Any]:
    """
    Make a dynamic API call.

    Args:
        url: The API endpoint.
        method: HTTP method ("GET" or "POST").
        headers: Optional HTTP headers.
        params: Optional query parameters.
        body: Optional JSON body for POST requests.
        timeout: Request timeout in seconds.

    Returns:
        Dictionary containing the response status and JSON/text data.
    """
    try:
        method = method.upper()
        if method == "GET":
            response = requests.get(url, headers=headers, params=params, timeout=timeout)
        elif method == "POST":
            response = requests.post(url, headers=headers, params=params, json=body, timeout=timeout)
        else:
            return {"error": f"Unsupported HTTP method: {method}"}

        # Try to parse JSON, fallback to text
        try:
            data = response.json()
        except ValueError:
            data = response.text

        return {"status_code": response.status_code, "data": data}

    except requests.RequestException as e:
        return {"error": str(e)}
