"""Una cola creada por queued-media-downloader se abre igual en ehangor (ADR-0037).

La fixture se generó con el código del predecesor en el commit
d40f2d1b621c53b7fa1f45beb4294aeff5154e93, sin datos reales: dos jobs con URL
locales, uno pendiente y otro completado. Las pruebas trabajan sobre una copia
para no modificar la fixture versionada.
"""

import shutil
import sqlite3
from collections.abc import Iterator
from pathlib import Path

import pytest

from ehangor.job_storage.sqlite_connection import open_database
from ehangor.job_storage.sqlite_job_store import SqliteJobStore
from ehangor.jobs import Job, JobId, JobStatus, MediaKey

FIXTURE = Path(__file__).parent / "fixtures" / "predecessor-queue-d40f2d1.sqlite3"
PREDECESSOR_SCHEMA_VERSION = 4


@pytest.fixture
def copied_database(tmp_path: Path) -> Path:
    copy = tmp_path / "queue.sqlite3"
    shutil.copyfile(FIXTURE, copy)
    return copy


@pytest.fixture
def connection(copied_database: Path) -> Iterator[sqlite3.Connection]:
    database_connection = open_database(copied_database)
    yield database_connection
    database_connection.close()


def test_fixture_was_written_with_the_predecessor_schema() -> None:
    with sqlite3.connect(f"file:{FIXTURE}?mode=ro", uri=True) as read_only:
        version = read_only.execute("PRAGMA user_version").fetchone()[0]

    assert version == PREDECESSOR_SCHEMA_VERSION


def test_opening_keeps_the_schema_version(connection: sqlite3.Connection) -> None:
    version = connection.execute("PRAGMA user_version").fetchone()[0]

    assert version == PREDECESSOR_SCHEMA_VERSION


def test_jobs_keep_their_identity_status_and_results(
    connection: sqlite3.Connection,
) -> None:
    jobs = {job.job_id: job for job in SqliteJobStore(connection).get_all()}

    assert set(jobs) == {JobId(1), JobId(2)}
    assert jobs[JobId(1)].status is JobStatus.PENDING
    assert jobs[JobId(1)].url == "http://127.0.0.1:9/pending.mp4"
    assert jobs[JobId(2)].status is JobStatus.COMPLETED
    assert jobs[JobId(2)].media_key == MediaKey("Generic", "done")
    assert jobs[JobId(2)].output_path == "downloads/done [done].mp4"


def test_new_jobs_continue_the_predecessor_numbering(
    connection: sqlite3.Connection,
) -> None:
    store = SqliteJobStore(connection)
    options = store.get(JobId(1)).download_options

    new_job_id = store.create(Job.new_expansion("http://127.0.0.1:9/new.mp4", options))

    assert new_job_id == JobId(3)
