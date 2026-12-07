# Synthetic vulnerable example ONLY; do not deploy.
def unprotected_department_read(request, department, repository):
    if is_authenticated(request):
        # BUG: authentication is not department authorization.
        return repository.fetch_by_department(department)
    return None
