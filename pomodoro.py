"""
番茄钟 - Pomodoro Timer
一个简洁的桌面番茄钟应用
"""

import tkinter as tk
from tkinter import ttk
import winsound
import time


class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("番茄钟")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        # 颜色配置
        self.colors = {
            "bg": "#2C3E50",           # 深蓝背景
            "work": "#E74C3C",         # 红色（工作）
            "short_break": "#2ECC71",  # 绿色（短休息）
            "long_break": "#3498DB",   # 蓝色（长休息）
            "text": "#ECF0F1",         # 白色文字
            "button": "#34495E",       # 按钮颜色
            "button_active": "#4A6A8A" # 按钮悬停颜色
        }

        # 番茄钟配置（秒）
        self.work_duration = 25 * 60      # 25分钟
        self.short_break_duration = 5 * 60  # 5分钟
        self.long_break_duration = 15 * 60   # 15分钟

        # 状态变量
        self.time_left = self.work_duration
        self.is_running = False
        self.timer_id = None
        self.current_mode = "work"  # work, short_break, long_break
        self.pomodoro_count = 0     # 已完成的番茄数
        self.total_pomodoros = 4    # 每组长休息前的番茄数

        # 配置主窗口背景
        self.root.configure(bg=self.colors["bg"])

        # 创建界面
        self.create_widgets()

        # 更新显示
        self.update_display()

    def create_widgets(self):
        """创建所有界面组件"""

        # 标题
        title_label = tk.Label(
            self.root,
            text="🍅 番茄钟",
            font=("微软雅黑", 24, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        )
        title_label.pack(pady=(30, 20))

        # 时间显示
        self.time_label = tk.Label(
            self.root,
            text="25:00",
            font=("Consolas", 72, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["work"]
        )
        self.time_label.pack(pady=10)

        # 模式显示
        self.mode_label = tk.Label(
            self.root,
            text="工作时间",
            font=("微软雅黑", 14),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        )
        self.mode_label.pack(pady=5)

        # 番茄计数显示
        self.count_frame = tk.Frame(self.root, bg=self.colors["bg"])
        self.count_frame.pack(pady=20)

        self.count_label = tk.Label(
            self.count_frame,
            text="番茄计数:",
            font=("微软雅黑", 12),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        )
        self.count_label.pack(side=tk.LEFT)

        self.dots_label = tk.Label(
            self.count_frame,
            text="○○○○",
            font=("微软雅黑", 16),
            bg=self.colors["bg"],
            fg=self.colors["work"]
        )
        self.dots_label.pack(side=tk.LEFT, padx=(10, 0))

        self.progress_label = tk.Label(
            self.count_frame,
            text="0/4",
            font=("微软雅黑", 12),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        )
        self.progress_label.pack(side=tk.LEFT, padx=(10, 0))

        # 按钮框架
        button_frame = tk.Frame(self.root, bg=self.colors["bg"])
        button_frame.pack(pady=30)

        # 开始按钮
        self.start_button = tk.Button(
            button_frame,
            text="开始",
            font=("微软雅黑", 12),
            width=8,
            bg=self.colors["button"],
            fg=self.colors["text"],
            activebackground=self.colors["button_active"],
            activeforeground=self.colors["text"],
            relief=tk.FLAT,
            command=self.start_timer
        )
        self.start_button.pack(side=tk.LEFT, padx=5)

        # 暂停按钮
        self.pause_button = tk.Button(
            button_frame,
            text="暂停",
            font=("微软雅黑", 12),
            width=8,
            bg=self.colors["button"],
            fg=self.colors["text"],
            activebackground=self.colors["button_active"],
            activeforeground=self.colors["text"],
            relief=tk.FLAT,
            command=self.pause_timer,
            state=tk.DISABLED
        )
        self.pause_button.pack(side=tk.LEFT, padx=5)

        # 重置按钮
        self.reset_button = tk.Button(
            button_frame,
            text="重置",
            font=("微软雅黑", 12),
            width=8,
            bg=self.colors["button"],
            fg=self.colors["text"],
            activebackground=self.colors["button_active"],
            activeforeground=self.colors["text"],
            relief=tk.FLAT,
            command=self.reset_timer
        )
        self.reset_button.pack(side=tk.LEFT, padx=5)

        # 跳过按钮
        skip_button = tk.Button(
            self.root,
            text="跳过当前",
            font=("微软雅黑", 10),
            bg=self.colors["bg"],
            fg=self.colors["text"],
            activebackground=self.colors["bg"],
            activeforeground=self.colors["text"],
            relief=tk.FLAT,
            command=self.skip_current
        )
        skip_button.pack(pady=10)

    def update_display(self):
        """更新时间显示"""
        minutes = self.time_left // 60
        seconds = self.time_left % 60
        time_string = f"{minutes:02d}:{seconds:02d}"
        self.time_label.config(text=time_string)

        # 更新模式显示
        mode_text = {
            "work": "工作时间",
            "short_break": "短休息",
            "long_break": "长休息"
        }
        self.mode_label.config(text=mode_text[self.current_mode])

        # 更新番茄计数显示
        dots = "●" * self.pomodoro_count + "○" * (self.total_pomodoros - self.pomodoro_count)
        self.dots_label.config(text=dots)
        self.progress_label.config(text=f"{self.pomodoro_count}/{self.total_pomodoros}")

        # 更新时间颜色
        self.time_label.config(fg=self.colors[self.current_mode])
        self.dots_label.config(fg=self.colors[self.current_mode])

    def start_timer(self):
        """开始计时"""
        if not self.is_running:
            self.is_running = True
            self.start_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)
            self.countdown()

    def pause_timer(self):
        """暂停计时"""
        if self.is_running:
            self.is_running = False
            if self.timer_id:
                self.root.after_cancel(self.timer_id)
                self.timer_id = None
            self.start_button.config(state=tk.NORMAL)
            self.pause_button.config(state=tk.DISABLED)

    def reset_timer(self):
        """重置计时器"""
        self.pause_timer()

        # 根据当前模式重置时间
        if self.current_mode == "work":
            self.time_left = self.work_duration
        elif self.current_mode == "short_break":
            self.time_left = self.short_break_duration
        else:
            self.time_left = self.long_break_duration

        self.update_display()

    def countdown(self):
        """倒计时逻辑"""
        if self.is_running and self.time_left > 0:
            self.time_left -= 1
            self.update_display()
            self.timer_id = self.root.after(1000, self.countdown)
        elif self.time_left == 0:
            self.timer_complete()

    def timer_complete(self):
        """计时完成处理"""
        self.is_running = False
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED)

        # 播放提示音
        self.play_notification()

        # 根据当前模式处理
        if self.current_mode == "work":
            self.pomodoro_count += 1

            # 检查是否需要长休息
            if self.pomodoro_count >= self.total_pomodoros:
                self.switch_mode("long_break")
                self.pomodoro_count = 0  # 重置计数
            else:
                self.switch_mode("short_break")
        else:
            # 休息结束，切换到工作模式
            self.switch_mode("work")

        self.update_display()

    def switch_mode(self, mode):
        """切换工作/休息模式"""
        self.current_mode = mode

        if mode == "work":
            self.time_left = self.work_duration
        elif mode == "short_break":
            self.time_left = self.short_break_duration
        else:  # long_break
            self.time_left = self.long_break_duration

    def skip_current(self):
        """跳过当前计时"""
        self.pause_timer()
        self.timer_complete()

    def play_notification(self):
        """播放提示音"""
        try:
            # 播放系统提示音
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
            # 等待一下再播放第二次
            self.root.after(500, lambda: winsound.MessageBeep(winsound.MB_ICONEXCLAMATION))
        except Exception as e:
            print(f"播放声音失败: {e}")


def main():
    root = tk.Tk()
    app = PomodoroTimer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
