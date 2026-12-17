from fastapi import APIRouter, UploadFile

router = APIRouter(prefix="/upload", tags=["Upload file"])


# use form-data
# field name must match function parameter e.g. "file"
@router.post("/file")
async def upload_file(file: UploadFile):
    return {"filename": file.filename}


@router.post("/multiple-files")
async def upload_files(files: list[UploadFile]):
    file_name = [file.filename for file in files]
    file_size = [file.size for file in files]
    return {"uploaded_files": file_name, "file_size": file_size}
