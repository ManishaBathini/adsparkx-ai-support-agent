# API Authentication Guide

## Overview

The Adsparkx API uses API keys for authentication.

All API requests must include a valid API key in the request header.

## Authentication Header

Example:

Authorization: Bearer YOUR_API_KEY

## Common Authentication Errors

### Invalid API Key

Error Code:

401 Unauthorized

Possible Causes:

* Incorrect API key
* Expired API key
* Typographical errors

### Missing Authentication Header

Error Code:

401 Unauthorized

Cause:

Authorization header is missing from the request.

### Insufficient Permissions

Error Code:

403 Forbidden

Cause:

The API key does not have sufficient permissions for the requested operation.

## Troubleshooting Steps

1. Verify the API key is correct.
2. Ensure the Authorization header is included.
3. Confirm API key permissions.
4. Generate a new API key if necessary.
5. Retry the request.

## Escalation Conditions

Escalate if:

* Authentication failures continue after API key regeneration.
* Permission settings appear correct but access is denied.
* API authentication service is unavailable.
