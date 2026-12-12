
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from datetime import datetime


class PompaApp(App):

    def build(self):
        self.running = False
        self.waktu_mulai = None
        self.total_detik = 0
        self.jumlah_start = 0

        layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text='KONTROL POMPA',
            font_size=28
        ))

        self.status = Label(
            text='STATUS: STOP',
            font_size=24
        )
        layout.add_widget(self.status)

        self.timer = Label(
            text='WAKTU: 00:00:00',
            font_size=22
        )
        layout.add_widget(self.timer)

        self.counter = Label(
            text='JUMLAH START: 0',
            font_size=20
        )
        layout.add_widget(self.counter)

        btn_start = Button(
            text='START',
            font_size=24,
            background_color=(0, 0.7, 0, 1)
        )
        btn_start.bind(on_press=self.start_pompa)
        layout.add_widget(btn_start)

        btn_stop = Button(
            text='STOP',
            font_size=24,
            background_color=(0.8, 0, 0, 1)
        )
        btn_stop.bind(on_press=self.stop_pompa)
        layout.add_widget(btn_stop)

        Clock.schedule_interval(self.update_timer, 1)

        return layout

    def start_pompa(self, instance):
        if not self.running:
            self.running = True
            self.waktu_mulai = datetime.now()
            self.jumlah_start += 1
            self.status.text = 'STATUS: RUNNING'
            self.counter.text = (
                f'JUMLAH START: {self.jumlah_start}'
            )

    def stop_pompa(self, instance):
        if self.running:
            self.total_detik += (
                datetime.now() - self.waktu_mulai
            ).total_seconds()

            self.running = False
            self.status.text = 'STATUS: STOP'

    def update_timer(self, dt):
        waktu = self.total_detik

        if self.running:
            waktu += (
                datetime.now() - self.waktu_mulai
            ).total_seconds()

        jam = int(waktu // 3600)
        menit = int((waktu % 3600) // 60)
        detik = int(waktu % 60)

        self.timer.text = (
            f'WAKTU: {jam:02d}:{menit:02d}:{detik:02d}'
        )


if __name__ == '__main__':
    PompaApp().run()
