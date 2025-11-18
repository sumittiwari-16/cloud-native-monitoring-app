import boto3

ecr_client = boto3.client('ecr')

repository_name = "my_monitoring_app_image"
try:
	response = ecr_client.create_repository(repositoryName=repository_name)
	repository_uri = response['repository']['repositoryUri']
	print(repository_uri)
except ecr_client.exceptions.RepositoryAlreadyExistsException:
	# If the repository already exists, return the existing URI
	response = ecr_client.describe_repositories(repositoryNames=[repository_name])
	repository_uri = response['repositories'][0]['repositoryUri']
	print(repository_uri)