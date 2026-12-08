# Offline and disaster recovery

- Cache the latest approved treatments and local regulatory rules on the mobile app.
- Queue image submissions with retry and conflict handling.
- Use a tombstone/expiry policy for cached treatment records.
- Daily database backups and periodically tested restoration drills.
- Cross-region object-storage replication where legally appropriate.
- Keep model artifacts immutable and independently recoverable.
- Provide a maintenance mode and regional expert escalation during outages.
