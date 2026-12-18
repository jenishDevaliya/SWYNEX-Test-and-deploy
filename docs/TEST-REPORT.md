# Task 4 Validation Report

## Automated test coverage
The Django test suite covers:
1. Inventory model string representation and non-negative quantity database constraint.
2. Anonymous visitor redirect to login.
3. Owner access to list, add, edit and delete pages.
4. Agent access to add/edit and denial of delete (HTTP 403).
5. Requester read-only access and denial of write operations (HTTP 403).

## Commands and expected evidence
Run:
```powershell
python manage.py check
python manage.py test
python manage.py check --deploy
```
Record the actual terminal output and capture screenshots after running these commands. Do not report a test as passed until it has been run in the target environment.

## Manual smoke-test checklist
- [ ] Login with a user assigned to Owner group.
- [ ] Verify Owner can add, edit and delete a practice record.
- [ ] Login with Agent and verify delete is forbidden.
- [ ] Login with Requester and verify add/edit/delete are forbidden.
- [ ] Logout and verify anonymous visitor is redirected to login.
- [ ] Confirm search and warehouse filtering.
- [ ] Confirm invalid negative quantity is rejected.
