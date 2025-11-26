class notification:
    def get_notification(self):
        pass
class Instagram(notification):
    def get_notification(self):
        print("Notification from Instagram")

class facebook(notification):

    def get_notification(self):
        print("Notification from facebook")

instagram=Instagram
instagram.get_notification()

