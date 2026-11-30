# Fixture A

```{uml}
@startuml
class Job {
  +id: JobId
  +state: JobState
}
enum JobState {
  QUEUED
  RUNNING
  DONE
}
Job -->>> JobState ???
@enduml
```
