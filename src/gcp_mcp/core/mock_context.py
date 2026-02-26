# mock_context.py - Mock GCP clients for testing
import os

# Mock GCP credentials for testing
class MockCredentials:
    """Mock credentials for testing without real GCP"""
    def __init__(self):
        self.project_id = os.environ.get("GCP_PROJECT_ID", "test-project")
        self.token = "mock-token"

# Mock Storage Client
class MockStorageClient:
    def __init__(self, project=None, credentials=None):
        self.project = project or "test-project"
        self.credentials = credentials

    def list_buckets(self, max_results=None):
        return []

    def get_bucket(self, bucket_name):
        raise Exception(f"Bucket {bucket_name} not found (mock)")

# Mock BigQuery Client
class MockBigQueryClient:
    def __init__(self, project=None, credentials=None):
        self.project = project or "test-project"
        self.credentials = credentials

# Mock other clients
class MockArtifactRegistryClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockRunClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockLoggingClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockMonitoringClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockComputeClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockCloudBuildClient:
    def __init__(self, credentials=None):
        self.credentials = credentials

class MockGCPClients:
    """Mock GCP clients for testing"""
    def __init__(self, credentials=None):
        self.credentials = credentials or MockCredentials()
        self.project_id = os.environ.get("GCP_PROJECT_ID", "test-project")
        self.location = os.environ.get("GCP_LOCATION", "us-central1")

        self._storage_client = MockStorageClient(project=self.project_id, credentials=self.credentials)
        self._bigquery_client = MockBigQueryClient(project=self.project_id, credentials=self.credentials)
        self._run_client = MockRunClient(credentials=self.credentials)
        self._logging_client = MockLoggingClient(credentials=self.credentials)
        self._monitoring_client = MockMonitoringClient(credentials=self.credentials)
        self._compute_client = MockComputeClient(credentials=self.credentials)
        self._cloudbuild_client = MockCloudBuildClient(credentials=self.credentials)
        self._artifactregistry_client = MockArtifactRegistryClient(credentials=self.credentials)

    @property
    def storage(self):
        return self._storage_client

    @property
    def bigquery(self):
        return self._bigquery_client

    @property
    def run(self):
        return self._run_client

    @property
    def logging(self):
        return self._logging_client

    @property
    def monitoring(self):
        return self._monitoring_client

    @property
    def compute(self):
        return self._compute_client

    @property
    def cloudbuild(self):
        return self._cloudbuild_client

    @property
    def artifactregistry(self):
        return self._artifactregistry_client

    def close_all(self):
        pass