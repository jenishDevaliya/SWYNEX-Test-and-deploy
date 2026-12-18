# Assumptions and Decisions

- The project is a simulated inventory portal for training.
- Practice records must come only from supplied SWYNEX data or synthetic examples created for tests.
- Django built-in Groups and model permissions are used for user authorization.
- Owner has full CRUD; Agent can view/add/change but not delete; Requester can view only.
- Unauthenticated users must sign in before viewing inventory.
- Quantity must be zero or greater; SKU is indexed but not unique because practice datasets may contain repeated SKUs.
- Local evaluation uses SQLite. Hosted deployment should use managed PostgreSQL for persistent data.
- The included Render configuration is a deployment template; actual deployment and production verification must be completed by the repository owner.
