## Optional Configurations

### Filter Options

Control which lessons or subjects are included or excluded.

| Option             | Description                                              | Example/Default  |
| :----------------- | :------------------------------------------------------- | :--------------- |
| filter_mode        | Filter mode, e.g., `Blacklist` or `Whitelist`.           | `Blacklist`      |
| filter_subjects    | Subjects to exclude from any data.                       | `["Math", "PE"]` |
| filter_description | Exclude lessons containing specific text in description. | `"Online"`       |
| invalid_subjects   | Allow lessons without subjects.                          | `False`          |

### Calendar Options

Customize what is shown in calendar entities.

| Option                          | Description                                  | Default          |
| :------------------------------ | :------------------------------------------- | :--------------- |
| calendar_show_cancelled_lessons | Show cancelled lessons in calendar.          | `False`          |
| calendar_description            | Display format for event description.        | `JSON`           |
| calendar_room                   | Specify location display.                    | `Room long name` |
| calendar_show_room_change       | Show room changes in calendar.               | `False`          |
| calendar_replace_name           | Replace words in event name.                 | `None`           |


### Lesson Options

Control how the lesson name is displayed.

| Option                        | Description                                    | Default |
| :---------------------------- | :--------------------------------------------- | :------ |
| lesson_long_name              | Show the full lesson name.                     | `True`  |
| lesson_replace_name           | Replace lesson names based on mapping.         | `None`  |
| lesson_add_teacher            | Show the teacher's name for selected subjects. | `None`  |
| lesson_compacting_tolerance   | Break (in minutes) between lessons for merge.  |  `0`    |

### Class Register Options

Fetch class register remarks (e.g. late arrivals, positive/negative behaviour notes) and enable the corresponding sensor/event entity so they can be shown and notified about. See [Entities & Services](ENTITIES_AND_SERVICES.md) for the resulting entities, and select `classreg` under Notification Options to be notified about new entries.

| Option                 | Description                                                          | Default |
| :---------------------- | :-------------------------------------------------------------------- | :------ |
| classreg_enabled        | Enable fetching class register remarks.                              | `False` |
| classreg_scan_interval  | How often (in minutes) to check for new remarks, 1-15.               | `3`     |

> ⚠️ Class register remarks are per-student data and depend on the WebUntis account's rights - they may not be available for every account/timetable source combination, and are not available when using a `teacher` timetable source.

### Notification Options

Configure how lesson change notifications are sent.

| Option           | Description                                                   | Default         |
| :--------------- | :------------------------------------------------------------ | :-------------- |
| name             | Name of the Notify device.                                    | `entity_id`     |
| notify_entity_id | Home Assistant notification service, e.g., `notify.telegram`. | `None`          |
| target           | Additional targets for the notification.                      | `None`          |
| data             | Additional data for the notification service.                 | `None`          |
| template         | Notification template to use.                                 | `message_title` |
| options          | Options that trigger the notification.                        | `None`          |

### Backend Options

Control backend behavior and data generation.

| Option         | Description                                                 | Default |
| :------------- | :---------------------------------------------------------- | :------ |
| keep_logged_in | Keep the client logged in (Beta).                           | `False` |
| generate_json  | Generate JSON in sensor attributes for templates.           | `False` |
| exclude_data   | Automatically exclude data if the user lacks access rights. | `None`  |
