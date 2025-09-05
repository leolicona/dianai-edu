import os
import boto3
import pytest
import requests
from moto import mock_apigateway


class TestApiGateway:

    def test_api_gateway_hello_endpoint(self):
        """
        Basic integration test for the hello endpoint
        """
        # This will be set by the CI/CD pipeline
        api_url = os.environ.get('API_URL')
        
        if not api_url:
            pytest.skip("API_URL environment variable not set")
        
        # Make sure URL ends with /hello
        if not api_url.endswith('/hello'):
            api_url = api_url.rstrip('/') + '/hello'
        
        response = requests.get(api_url)
        
        assert response.status_code == 200
        
        json_response = response.json()
        assert 'message' in json_response
        assert json_response['message'] == 'hello world'

    def test_api_gateway_hello_endpoint_cors(self):
        """
        Test CORS headers if needed
        """
        api_url = os.environ.get('API_URL')
        
        if not api_url:
            pytest.skip("API_URL environment variable not set")
        
        if not api_url.endswith('/hello'):
            api_url = api_url.rstrip('/') + '/hello'
        
        response = requests.get(api_url)
        
        # Check basic response
        assert response.status_code == 200
        
        # You can add CORS header checks here if needed
        # assert 'Access-Control-Allow-Origin' in response.headers
