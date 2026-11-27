"""Qué es un job: entidad, valores, ciclo de vida y job events."""

from ehangor.jobs.download_options import DownloadOptions
from ehangor.jobs.failure_reason import FailureReason
from ehangor.jobs.job import Job, JobId
from ehangor.jobs.job_events import (
    DownloadProgressed,
    FormatSelected,
    JobCancelled,
    JobCompleted,
    JobEvent,
    JobFailed,
    JobStarted,
    PlaylistEntriesFound,
    PostprocessingProgressed,
    PostprocessingStage,
    SingleMediaFound,
)
from ehangor.jobs.job_kind import JobKind
from ehangor.jobs.job_lifecycle import InvalidJobTransitionError
from ehangor.jobs.job_request import (
    JobRequest,
    JobRequestId,
    JobRequestType,
)
from ehangor.jobs.job_status import JobStatus
from ehangor.jobs.media_key import MediaKey
from ehangor.jobs.playlist_context import PlaylistContext
from ehangor.jobs.playlist_entry import PlaylistEntry

__all__ = [
    "DownloadOptions",
    "DownloadProgressed",
    "FailureReason",
    "FormatSelected",
    "InvalidJobTransitionError",
    "Job",
    "JobCancelled",
    "JobCompleted",
    "JobEvent",
    "JobFailed",
    "JobId",
    "JobKind",
    "JobRequest",
    "JobRequestId",
    "JobRequestType",
    "JobStarted",
    "JobStatus",
    "MediaKey",
    "PlaylistContext",
    "PlaylistEntriesFound",
    "PlaylistEntry",
    "PostprocessingProgressed",
    "PostprocessingStage",
    "SingleMediaFound",
]
