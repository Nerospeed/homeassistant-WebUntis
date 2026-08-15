from datetime import date, timedelta
import logging

from webuntis import errors

from custom_components.webuntis.const import DAYS_TO_CHECK_CLASSREG

# pylint: disable=relative-beyond-top-level
from ..utils.web_untis import get_timetable_object

_LOGGER = logging.getLogger(__name__)


class ClassRegEventsFetcher:
    """Fetches ClassReg (class register) remark entries from WebUntis.

    Uses the official python-webuntis Session methods class_reg_events /
    class_reg_event_for_id, which call the documented JSON-RPC endpoint
    'getClassregEvents'. These entries are per-student remarks (e.g. late
    arrivals, positive/negative behaviour notes) - not lesson topics.
    """

    def __init__(self, server):
        self.server = server
        self.session = server.session

    def _get_classreg_events(self) -> list[dict]:
        today = date.today()
        start = today - timedelta(days=DAYS_TO_CHECK_CLASSREG)
        end = today + timedelta(days=DAYS_TO_CHECK_CLASSREG)

        try:
            if self.server.timetable_source == "personal":
                events = self.session.class_reg_events(start=start, end=end)
            else:
                timetable_object = get_timetable_object(
                    self.server.timetable_source_id,
                    self.server.timetable_source,
                    self.session,
                )
                events = self.session.class_reg_event_for_id(
                    start=start, end=end, **timetable_object
                )
        except errors.NotLoggedInError:
            raise Exception("You are not logged in. Please log in and try again.")

        return self._process_classreg_events(events)

    def _process_classreg_events(self, events) -> list[dict]:
        entry_list = []

        for entry in events:
            try:
                name = str(entry.name)
            except Exception:
                name = None

            try:
                entry_date = entry.date.date() if hasattr(entry.date, "date") else entry.date
            except Exception:
                entry_date = None

            try:
                subject = str(entry.subject)
            except Exception:
                subject = None

            try:
                reason = str(entry.reason)
            except Exception:
                reason = None

            try:
                text = str(entry.text)
            except Exception:
                text = None

            try:
                category = str(entry.category.name)
            except Exception:
                category = None

            # Prefer the API's own id (if the raw response contains one), else
            # fall back to a composite key so entries can still be diffed.
            raw_id = None
            try:
                raw_id = entry.id
            except Exception:
                raw_id = None

            key = raw_id if raw_id else hash((name, entry_date, subject, reason, text))

            entry_list.append(
                {
                    "key": key,
                    "student": name,
                    "subject": subject,
                    "date": entry_date,
                    "reason": reason,
                    "text": text,
                    "category": category,
                }
            )

        return entry_list


def return_classreg_events(server) -> list[dict]:
    fetcher = ClassRegEventsFetcher(server)
    return fetcher._get_classreg_events()
