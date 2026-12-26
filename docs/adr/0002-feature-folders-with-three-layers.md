# Feature folders with routes, service and rules

Status: accepted by Mohammad Ali (Architecture Owner) on 26 December 2026.

We group code by feature and split each feature into HTTP routes, a service that owns the SQL, and pure rules. Five people can then work in separate folders, and the balance and time rules can be tested without a database. We considered full clean architecture with repository interfaces and mapped entities. We rejected it because one database and five use cases do not repay the extra files, and allocation depends on PostgreSQL row locks that an interface would hide. The cost is that services depend directly on PostgreSQL.
