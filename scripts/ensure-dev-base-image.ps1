$ErrorActionPreference = 'Stop'
$baseImage = 'law-firm-dashboard-base:0.1.0'
docker image inspect $baseImage *> $null
if ($LASTEXITCODE -ne 0) {
    docker build -f docker/Dockerfile.base -t $baseImage .
}
