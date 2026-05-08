import React from 'react';
import { useNotificationStore } from '../store/notifications/store';
import { NotificationType } from '../store/notifications/types';

const getToastStyles = (type: NotificationType) => {
  switch (type) {
    case 'error':
      return 'bg-destructive text-destructive-foreground';
    case 'success':
      return 'bg-primary text-primary-foreground';
    case 'warning':
      return 'bg-warning text-warning-foreground';
    default:
      return 'bg-secondary text-secondary-foreground';
  }
};

export const NotificationToast: React.FC = () => {
  const { notifications, dismiss } = useNotificationStore();

  if (notifications.length === 0) return null;

  return (
    <div className="fixed bottom-4 right-4 z-[100] flex flex-col gap-3 max-w-md w-full sm:w-auto">
      {notifications.map((notification) => (
        <div
          key={notification.id}
          className={`group relative flex items-center justify-between p-4 rounded-lg shadow-lg border transition-all duration-300 animate-in slide-in-from-right-5 ${getToastStyles(
            notification.type
          )}`}
          role="alert"
        >
          <div className="flex-1 mr-4 text-sm font-medium leading-tight">
            {notification.message}
          </div>
          <button
            onClick={() => dismiss(notification.id)}
            className="p-1 rounded-full hover:bg-black/10 transition-colors"
            aria-label="Dismiss notification"
          >
            <svg
              className="w-4 h-4 opacity-70 group-hover:opacity-100"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M6 18L18 6M6 6l12 12"
              />
            </svg>
          </button>
        </div>
      ))}
    </div>
  );
};
