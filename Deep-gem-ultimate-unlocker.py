import tkinter as tk
from tkinter import messagebox, ttk
import subprocess
import os
import sys
import ctypes
import shutil
import time
from datetime import datetime

# --- ПРОВЕРКА ПРАВ АДМИНИСТРАТОРА ---
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()

class MegaUnlocker:
    def __init__(self, root):
        self.root = root
        self.root.title("DEEP-GEMINI ULTIMATE")
        self.root.geometry("450x600")
        self.root.configure(bg="#0a0a0a")
        self.root.resizable(False, False)
        
        # Логирование
        self.log_file = "unlocker_log.txt"
        self.log("Программа запущена")

        self.secret_code = "7777"
        self.current_input = ""

        self.show_auth_screen()

    def log(self, msg):
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {msg}\n")

    # --- ЭКРАН АВТОРИЗАЦИИ ---
    def show_auth_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.status_label = tk.Label(
            self.root, text="SYSTEM ENCRYPTED", 
            fg="#ff0000", bg="#0a0a0a", 
            font=("Courier", 20, "bold")
        )
        self.status_label.pack(pady=30)

        self.display = tk.Label(
            self.root, text="____", 
            fg="#00ff41", bg="#1a1a1a", 
            font=("Courier", 45),
            width=8, relief="flat"
        )
        self.display.pack(pady=10)

        self.keypad = tk.Frame(self.root, bg="#0a0a0a")
        self.keypad.pack(pady=20)

        buttons = ['1','2','3','4','5','6','7','8','9','C','0','E']
        row, col = 0, 0
        for btn_text in buttons:
            cmd = lambda x=btn_text: self.press(x)
            btn = tk.Button(
                self.keypad, text=btn_text, width=6, height=2,
                font=("Courier", 14, "bold"),
                bg="#222", fg="#00ff41",
                activebackground="#00ff41", activeforeground="#000",
                command=cmd, relief="flat"
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 2:
                col = 0
                row += 1

    def press(self, key):
        if key == 'C':
            self.current_input = ""
        elif key == 'E':
            self.check_code()
        else:
            if len(self.current_input) < 4:
                self.current_input += key
        self.update_display()

    def update_display(self):
        txt = self.current_input + "_" * (4 - len(self.current_input))
        self.display.config(text=txt)

    def check_code(self):
        if self.current_input == self.secret_code:
            self.status_label.config(text="ACCESS GRANTED", fg="#00ffff")
            self.log("Код введён верно, доступ разрешён")
            self.root.after(600, self.show_main_menu)
        else:
            self.status_label.config(text="ACCESS DENIED!", fg="#ff0000")
            self.current_input = ""
            self.root.after(1000, lambda: self.status_label.config(text="SYSTEM ENCRYPTED", fg="#ff0000"))

    # --- ГЛАВНОЕ МЕНЮ ---
    def show_main_menu(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("620x550")
        tk.Label(self.root, text="SYSTEM RECOVERY TERMINAL", fg="#00ffff", bg="#0a0a0a", font=("Courier", 18, "bold")).pack(pady=20)

        actions = [
            ("🔓 Сброс всех политик (ТМ, Реестр, CMD)", self.reset_policies),
            ("👁️ Список активных процессов", self.show_processes),
            ("🧹 Очистка временных файлов", self.clean_temp),
            ("🛡️ Создать точку восстановления", self.create_restore_point),
            ("🌐 Сбросить файл hosts", self.reset_hosts),
            ("⏰ Планировщик + Автозагрузка", self.show_scheduler),
            ("📋 Показать лог программы", self.show_log),
            ("❌ Выход", self.root.quit)
        ]

        for text, cmd in actions:
            btn = tk.Button(
                self.root, text=text, font=("Courier", 11), 
                bg="#1a1a1a", fg="#00ff41", 
                activebackground="#333", activeforeground="#00ffff",
                command=cmd, relief="flat", anchor="w", padx=20
            )
            btn.pack(pady=5, fill='x', padx=30)
            self.add_hover_effect(btn)

    def add_hover_effect(self, button):
        def on_enter(e):
            button.config(bg="#00ff41", fg="#000")
        def on_leave(e):
            button.config(bg="#1a1a1a", fg="#00ff41")
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def show_log(self):
        if os.path.exists(self.log_file):
            log_win = tk.Toplevel(self.root)
            log_win.title("Лог программы")
            log_win.geometry("600x400")
            log_win.configure(bg="#0a0a0a")
            text = tk.Text(log_win, bg="#000", fg="#00ff41", font=("Courier", 9))
            text.pack(fill='both', expand=True, padx=10, pady=10)
            with open(self.log_file, 'r', encoding='utf-8') as f:
                text.insert('1.0', f.read())
            text.config(state='disabled')
        else:
            messagebox.showinfo("Лог", "Лог-файл не найден")

    # --- ФУНКЦИИ ИНСТРУМЕНТОВ ---
    def reset_policies(self):
        try:
            path1 = r"HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System"
            path2 = r"HKCU\Software\Policies\Microsoft\Windows\System"
            
            subprocess.run(f'reg delete "{path1}" /v DisableTaskMgr /f', shell=True, capture_output=True)
            subprocess.run(f'reg delete "{path1}" /v DisableRegistryTools /f', shell=True, capture_output=True)
            subprocess.run(f'reg delete "{path2}" /v DisableCMD /f', shell=True, capture_output=True)
            
            self.log("Сброшены политики системы")
            messagebox.showinfo("Успех", "Все системные ограничения сняты!")
        except Exception as e:
            self.log(f"Ошибка при сбросе политик: {str(e)}")
            messagebox.showerror("Ошибка", str(e))

    def show_processes(self):
        if os.name != 'nt':
            messagebox.showinfo("Ошибка", "Список процессов доступен только на Windows")
            return
            
        proc_win = tk.Toplevel(self.root)
        proc_win.title("Task Monitor")
        proc_win.geometry("600x450")
        proc_win.configure(bg="#000")
        
        frame = tk.Frame(proc_win, bg="#000")
        frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        listbox = tk.Listbox(frame, bg="#000", fg="#00ff41", font=("Courier", 9), selectbackground="#333")
        listbox.pack(side='left', fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(frame, orient='vertical', command=listbox.yview)
        scrollbar.pack(side='right', fill='y')
        listbox.config(yscrollcommand=scrollbar.set)
        
        res = subprocess.run('tasklist', shell=True, capture_output=True, text=True, encoding='cp866')
        for line in res.stdout.splitlines():
            listbox.insert('end', line)
        
        def kill_process():
            selected = listbox.curselection()
            if selected:
                line = listbox.get(selected[0])
                parts = line.split()
                if parts:
                    pid = parts[1]
                    proc_name = parts[0]
                    # Защита от завершения критических процессов
                    critical = ['System', 'svchost', 'explorer', 'winlogon', 'csrss', 'services']
                    if any(c in proc_name.lower() for c in critical):
                        messagebox.showerror("Ошибка", f"Процесс {proc_name} критический, его завершение может привести к нестабильности системы!")
                        self.log(f"Попытка завершить критический процесс {proc_name} (PID {pid}) отклонена")
                        return
                    if messagebox.askyesno("Подтверждение", f"Завершить процесс {proc_name} (PID {pid})?"):
                        subprocess.run(f'taskkill /PID {pid} /F', shell=True)
                        self.log(f"Процесс {proc_name} (PID {pid}) завершён")
                        messagebox.showinfo("Успех", f"Процесс {pid} завершён")
                        proc_win.destroy()
                        self.show_processes()
        
        btn_kill = tk.Button(proc_win, text="ЗАВЕРШИТЬ ПРОЦЕСС", command=kill_process, bg="#222", fg="#ff0000", relief="flat")
        btn_kill.pack(pady=5)

    def clean_temp(self):
        if os.name != 'nt':
            messagebox.showinfo("Ошибка", "Очистка TEMP доступна только на Windows")
            return
            
        temp_dir = os.environ.get('TEMP')
        if temp_dir:
            # Прогресс-бар
            progress_win = tk.Toplevel(self.root)
            progress_win.title("Очистка TEMP")
            progress_win.geometry("300x100")
            progress_win.configure(bg="#0a0a0a")
            tk.Label(progress_win, text="Удаление временных файлов...", fg="#00ff41", bg="#0a0a0a").pack(pady=10)
            progress = ttk.Progressbar(progress_win, length=250, mode='indeterminate')
            progress.pack(pady=10)
            progress.start()
            
            deleted = 0
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    try:
                        os.remove(os.path.join(root, file))
                        deleted += 1
                    except:
                        pass
            progress_win.destroy()
            self.log(f"Очистка TEMP: удалено {deleted} файлов")
            messagebox.showinfo("Очистка", f"Удалено {deleted} временных файлов")

    def create_restore_point(self):
        if os.name != 'nt':
            messagebox.showinfo("Ошибка", "Точки восстановления доступны только на Windows")
            return
            
        try:
            subprocess.run('powershell -Command "Checkpoint-Computer -Description \\"UnlockerPoint\\" -RestorePointType MODIFY_SETTINGS"', shell=True)
            self.log("Создана точка восстановления")
            messagebox.showinfo("Точка восстановления", "Запрос отправлен. Проверьте результат в Панели управления")
        except Exception as e:
            self.log(f"Ошибка создания точки восстановления: {str(e)}")
            messagebox.showerror("Ошибка", f"Не удалось создать точку восстановления: {str(e)}")

    def reset_hosts(self):
        if os.name != 'nt':
            messagebox.showinfo("Ошибка", "Сброс hosts доступен только на Windows")
            return
            
        if messagebox.askyesno("Сброс hosts", "Восстановить стандартный файл hosts? Будет создана резервная копия текущего."):
            try:
                hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
                backup_path = hosts_path + ".backup"
                if os.path.exists(hosts_path):
                    shutil.copy2(hosts_path, backup_path)
                with open(hosts_path, 'w') as f:
                    f.write("# Copyright (c) 1993-2009 Microsoft Corp.\n")
                    f.write("127.0.0.1       localhost\n")
                    f.write("::1             localhost\n")
                self.log("Файл hosts сброшен до стандартного")
                messagebox.showinfo("Успех", "Файл hosts сброшен до стандартного.\nРезервная копия: " + backup_path)
            except Exception as e:
                self.log(f"Ошибка сброса hosts: {str(e)}")
                messagebox.showerror("Ошибка", f"Не удалось сбросить hosts:\n{str(e)}")

    def show_scheduler(self):
        # ... (оставляем предыдущую реализацию, но добавляем логирование)
        if os.name != 'nt':
            messagebox.showinfo("Ошибка", "Функция доступна только на Windows")
            return
            
        win = tk.Toplevel(self.root)
        win.title("Планировщик и автозагрузка")
        win.geometry("850x600")
        win.configure(bg="#0a0a0a")
        
        btn_frame = tk.Frame(win, bg="#0a0a0a")
        btn_frame.pack(fill='x', padx=10, pady=5)
        
        notebook = tk.Frame(win, bg="#0a0a0a")
        notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Вкладка 1: Автозагрузка
        frame1 = tk.Frame(notebook, bg="#0a0a0a")
        tk.Label(frame1, text="АВТОЗАГРУЗКА (Run / Startup)", fg="#00ff41", bg="#0a0a0a", font=("Courier", 14, "bold")).pack(pady=10)
        
        listbox1 = tk.Listbox(frame1, bg="#000", fg="#00ff41", font=("Courier", 9), selectbackground="#333")
        listbox1.pack(fill='both', expand=True, padx=10, pady=5)
        
        startup_items = []
        try:
            result = subprocess.run('reg query "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /s', shell=True, capture_output=True, text=True, encoding='cp866')
            for line in result.stdout.splitlines():
                if 'REG_SZ' in line:
                    parts = line.split('REG_SZ')
                    if len(parts) > 1:
                        startup_items.append(('HKCU', parts[0].strip(), parts[1].strip()))
        except: pass
        try:
            result = subprocess.run('reg query "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /s', shell=True, capture_output=True, text=True, encoding='cp866')
            for line in result.stdout.splitlines():
                if 'REG_SZ' in line:
                    parts = line.split('REG_SZ')
                    if len(parts) > 1:
                        startup_items.append(('HKLM', parts[0].strip(), parts[1].strip()))
        except: pass
        startup_dir = os.path.expanduser(r'~\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup')
        if os.path.exists(startup_dir):
            for file in os.listdir(startup_dir):
                if file.endswith('.lnk') or file.endswith('.exe'):
                    startup_items.append(('Startup', file, os.path.join(startup_dir, file)))
        
        for item in startup_items:
            listbox1.insert('end', f"[{item[0]}] {item[1]} -> {item[2]}")
        
        def delete_startup():
            sel = listbox1.curselection()
            if sel:
                item = startup_items[sel[0]]
                if messagebox.askyesno("Удаление", f"Удалить {item[1]} из автозагрузки?"):
                    if item[0] == 'Startup':
                        os.remove(item[2])
                    else:
                        subprocess.run(f'reg delete "{item[0]}\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v "{item[1]}" /f', shell=True)
                    self.log(f"Удалено из автозагрузки: {item[1]}")
                    messagebox.showinfo("Успех", "Запись удалена")
                    win.destroy()
                    self.show_scheduler()
        
        btn_del = tk.Button(frame1, text="Удалить выбранное", command=delete_startup, bg="#222", fg="#ff0000", relief="flat")
        btn_del.pack(pady=5)
        
        # Вкладка 2: Планировщик
        frame2 = tk.Frame(notebook, bg="#0a0a0a")
        tk.Label(frame2, text="ЗАДАНИЯ ПЛАНИРОВЩИКА (Task Scheduler)", fg="#00ff41", bg="#0a0a0a", font=("Courier", 14, "bold")).pack(pady=10)
        
        listbox2 = tk.Listbox(frame2, bg="#000", fg="#00ff41", font=("Courier", 9), selectbackground="#333")
        listbox2.pack(fill='both', expand=True, padx=10, pady=5)
        
        tasks = []
        try:
            result = subprocess.run('schtasks /query /fo LIST', shell=True, capture_output=True, text=True, encoding='cp866')
            lines = result.stdout.splitlines()
            current_task = {}
            for line in lines:
                if 'TaskName:' in line:
                    if current_task:
                        tasks.append(current_task)
                    current_task = {'name': line.split('TaskName:')[1].strip()}
                elif 'Next Run Time:' in line:
                    current_task['next'] = line.split('Next Run Time:')[1].strip()
                elif 'Status:' in line:
                    current_task['status'] = line.split('Status:')[1].strip()
            if current_task:
                tasks.append(current_task)
        except: pass
        
        for task in tasks:
            name = task.get('name', '?')
            status = task.get('status', '?')
            next_run = task.get('next', '?')
            listbox2.insert('end', f"{name} [{status}] -> {next_run}")
        
        def delete_task():
            sel = listbox2.curselection()
            if sel:
                task_name = tasks[sel[0]]['name']
                if messagebox.askyesno("Удаление", f"Удалить задание '{task_name}' из планировщика?"):
                    subprocess.run(f'schtasks /delete /tn "{task_name}" /f', shell=True)
                    self.log(f"Удалено задание планировщика: {task_name}")
                    messagebox.showinfo("Успех", "Задание удалено")
                    win.destroy()
                    self.show_scheduler()
        
        btn_del_task = tk.Button(frame2, text="Удалить задание", command=delete_task, bg="#222", fg="#ff0000", relief="flat")
        btn_del_task.pack(pady=5)
        
        def show_frame1():
            frame1.pack(fill='both', expand=True)
            frame2.pack_forget()
        def show_frame2():
            frame2.pack(fill='both', expand=True)
            frame1.pack_forget()
        
        btn_frame1 = tk.Button(btn_frame, text="📁 Автозагрузка", command=show_frame1, bg="#222", fg="#00ff41", relief="flat")
        btn_frame2 = tk.Button(btn_frame, text="⏰ Планировщик", command=show_frame2, bg="#222", fg="#00ff41", relief="flat")
        btn_frame1.pack(side='left', padx=5)
        btn_frame2.pack(side='left', padx=5)
        
        show_frame1()

if __name__ == "__main__":
    if os.name == 'nt':
        if not is_admin():
            run_as_admin()
            sys.exit()
    root = tk.Tk()
    app = MegaUnlocker(root)
    root.mainloop()