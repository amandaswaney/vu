package ca.disparue.app;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** One message from a character, about a day after the last visit. */
public class Ping extends BroadcastReceiver {
    @Override public void onReceive(Context c, Intent i) {
        NotificationManager m = c.getSystemService(NotificationManager.class);
        m.createNotificationChannel(new NotificationChannel("story", "Messages des personnages", NotificationManager.IMPORTANCE_DEFAULT));
        if (!m.areNotificationsEnabled()) return;
        PendingIntent open = PendingIntent.getActivity(c, 1, new Intent(c, MainActivity.class), PendingIntent.FLAG_IMMUTABLE);
        m.notify(1, new Notification.Builder(c, "story").setSmallIcon(R.drawable.ic_note).setColor(0xFF1D5A46)
            .setContentTitle(i.getStringExtra("title")).setContentText(i.getStringExtra("text")).setContentIntent(open).setAutoCancel(true).build());
    }
}
