# Settings

import os
import sys

# Search "my user agent" on Google to find user agent (Must have!)
# user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'

headers = {
    "User-Agent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "DNT": "1",  # Do Not Track Request Header
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1"
}

# Time interval in seconds for when the tracker checks prices
# 15 minutes (1800 seconds) is recommended in order to avoid being blocked by Amazon
check_interval = 2500


# Email address in which the tracker will use to send a message (Must be a gmail account)
# This is required!
sender_email = 'chandunooka962005@gmail.com'

# Password of the sender email address
# This is required!
sender_password = 'Chandu@962005'

 

# Email address in which the tracker will send a message to
# This is required!
reciever_email = 'sivakeerthan00@gmail.com'




# You may leave this as default
CSV_ITEM_FILE = os.path.join(sys.path[0], "data", "data.csv")
ITEM_NUM_FILE = os.path.join(sys.path[0], "data", "itemNum.txt")
