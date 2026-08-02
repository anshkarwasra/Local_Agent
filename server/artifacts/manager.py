
def save_artifact(session_id: str,filename: str,content: str) -> ArtifactRef:
    version = next_version(session_id,filename)
    path    = f"artifacts/{session_id}/{filename}.v{version}"
    write(path,content)
    return ArtifectRef(path=path,version=version,filename=filename)

