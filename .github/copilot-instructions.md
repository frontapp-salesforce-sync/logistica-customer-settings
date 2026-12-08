# Instructions for Copilot

- Each business customer's delivery settings are in `customers/<customer>.yaml`, one file per customer.
- Only change the file of the customer concerned, and only the fields the request mentions.
- Times use the 24-hour format and must be quoted, for example `pickup_cutoff: "18:00"`.
- Check your change with `pip install -r requirements.txt`, then `python check_settings.py`.
- In the pull request description, say which customer asked for the change and what changed.
