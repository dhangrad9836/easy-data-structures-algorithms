"""A printer job queue that serves jobs in order, first come, first served.

A queue works first in, first out (FIFO): the job at the front goes next.
Python's collections.deque gives fast removal from both ends.

Run it with:

    python3 print_queue.py
"""

from collections import deque
from typing import Deque, Dict, List, Optional


class Job:
    """One document that waits for the printer."""

    def __init__(self, job_id: int, name: str, pages: int) -> None:
        if pages < 1:
            raise ValueError("A job needs at least one page.")
        self.job_id = job_id
        self.name = name
        self.pages = pages

    @property
    def size(self) -> str:
        """Return '1 page' or '12 pages', so a message reads well."""
        return "{} page{}".format(self.pages, "" if self.pages == 1 else "s")

    def __repr__(self) -> str:
        return "Job({}, {!r}, {})".format(self.job_id, self.name, self.size)


class PrintQueue:
    """A waiting line of jobs. The front of the deque is the next job."""

    def __init__(self) -> None:
        self._jobs: Deque[Job] = deque()
        self._next_id = 1
        self._printed: List[Job] = []

    def submit(self, name: str, pages: int) -> Job:
        """Add a job to the back of the line and give it an id."""
        job = Job(self._next_id, name.strip() or "untitled", pages)
        self._next_id += 1
        self._jobs.append(job)
        return job

    def peek(self) -> Optional[Job]:
        """Look at the next job without removing it."""
        return self._jobs[0] if self._jobs else None

    def process_next(self) -> Optional[Job]:
        """Remove the job at the front and 'print' it."""
        if not self._jobs:
            return None
        job = self._jobs.popleft()
        self._printed.append(job)
        return job

    def cancel(self, job_id: int) -> str:
        """Remove a job by id. Return a short report."""
        for job in self._jobs:
            if job.job_id == job_id:
                self._jobs.remove(job)
                return "Cancelled job {} ({!r})".format(job.job_id, job.name)
        return "No job with id {} in the queue.".format(job_id)

    def waiting(self) -> List[str]:
        return ["#{} {}".format(job.job_id, job.name) for job in self._jobs]

    def summary(self) -> Dict[str, float]:
        """Total pages printed and the average pages per printed job."""
        total = sum(job.pages for job in self._printed)
        count = len(self._printed)
        return {
            "printed_jobs": count,
            "printed_pages": total,
            "waiting_jobs": len(self._jobs),
            "average_pages": round(total / count, 1) if count else 0.0,
        }


def describe(queue: PrintQueue) -> None:
    print("   waiting: {}".format(queue.waiting() or "empty"))


def main() -> None:
    queue = PrintQueue()

    print("== Submit four jobs ==")
    for name, pages in (
        ("notes.txt", 2),
        ("report.pdf", 12),
        ("photo.png", 1),
        ("thesis.docx", 40),
    ):
        job = queue.submit(name, pages)
        print("Submitted {} ({}) as id {}".format(job.name, job.size, job.job_id))
    describe(queue)

    print()
    print("== Look without removing ==")
    front = queue.peek()
    print("Next job is {} with {}. It stays in the line.".format(
        front.name, front.size))

    print()
    print("== Print the first two jobs ==")
    for _ in range(2):
        job = queue.process_next()
        print("Printing {} ({})... done".format(job.name, job.size))
    describe(queue)

    print()
    print("== Cancel job 4 ==")
    print(queue.cancel(4))
    print(queue.cancel(99))
    describe(queue)

    print()
    print("== Print the rest ==")
    while True:
        job = queue.process_next()
        if job is None:
            break
        print("Printing {} ({})... done".format(job.name, job.size))
    print("Queue is empty, so process_next() returns:",
          queue.process_next())

    print()
    print("== Summary ==")
    for key, value in queue.summary().items():
        print("   {:<14} {}".format(key, value))


if __name__ == "__main__":
    main()
