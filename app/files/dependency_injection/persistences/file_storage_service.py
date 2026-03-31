from app.files.persistence.minio.minio_file_storage_service import MinioFileStorageService

from dependency_injector import containers, providers

class FileStoragePersistences(containers.DeclarativeContainer):
    minio = providers.Singleton(
        MinioFileStorageService
    )

    carlemany = minio