import { useState, useEffect } from 'react';

type Notification = {
  id: string;
  message: string;
  type: 'success' | 'error' | 'info';
};

class NotificationManager {
  private static instance: NotificationManager;
  private listeners: ((notifications: Notification[]) => void)[] = [];
  private notifications: Notification[] = [];

  private constructor() {}

  static getInstance() {
    if (!NotificationManager.instance) {
      NotificationManager.instance = new NotificationManager();
    }
    return NotificationManager.instance;
  }

  notify(message: string, type: 'success' | 'error' | 'info' = 'info') {
    const id = Math.random().toString(36).substring(2, 9);
    const notification: Notification = { id, message, type };
    this.notifications.push(notification);
    this.notifyListeners();

    setTimeout(() => {
      this.notifications = this.notifications.filter((n) => n.id !== id);
      this.notifyListeners();
    }, 5000);
  }

  subscribe(listener: (notifications: Notification[]) => void) {
    this.listeners.push(listener);
    listener([...this.notifications]);
    return () => {
      this.listeners = this.listeners.filter((l) => l !== listener);
    };
  }

  private notifyListeners() {
    this.listeners.forEach((listener) => listener([...this.notifications]));
  }
}

export const notificationManager = NotificationManager.getInstance();

export const NotificationToast = () => {
  const [notifications, setNotifications] = useState<Notification[]>([]);

  useEffect(() => {
    return notificationManager.subscribe(setNotifications);
  }, []);

  return (
    <div className="fixed bottom-4 right-4 z-50 flex flex-col gap-2">
      {notifications.map((n) => (
        <div
          key={n.id}
          className={`p-4 rounded shadow ${
            n.type === 'error' ? 'bg-red-500 text-white' : 'bg-white text-black'
          }`}
        >
          {n.message}
          <button
            onClick={() => {
              // Internal removal not implemented in manager
            }}
            className="ml-2 underline"
          >
            Dismiss
          </button>
        </div>
      ))}
    </div>
  );
};
