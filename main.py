import tkinter as tk

"""
Project: DucTicTacToeV1
Author: DUCNGUYEN-creator
Copyright: 2026 © DUCNGUYEN-creator
"""

__author__ = "DUCNGUYEN"
__copyright__ = "2026 © DUCNGUYEN - creator"

from tkinter import messagebox

# --- HẰNG SỐ MÀU SẮC ---
COLOR_BG_MAIN = "#ffffff"
COLOR_BG_BUTTON = "#ffffff"
COLOR_BG_HOVER = "#f1f3f5"
COLOR_BG_LAST_MOVE = "#e9f5ff"
COLOR_BG_PREV_MOVE = "#fcfcfc"
COLOR_BG_WIN = "#d4edda"
COLOR_BG_WIN_FINAL = "#b8e0c2"
COLOR_TEXT_X = "#007bff"
COLOR_TEXT_O = "#dc3545"
COLOR_TEXT_WIN = "#155724"


class DucTicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DUC_TICTACTOEV1")
        self.root.geometry("600x750")
        self.root.configure(bg=COLOR_BG_MAIN)

        self.score_x = 0
        self.score_o = 0
        self.target_score = tk.IntVar(value=3)

        self.starting_player = "X"  # Người bắt đầu ván đấu (sẽ luân phiên)
        self.current_player = "X"
        self.moves_played = 0

        self.size = 3
        self.win_req = 3
        self.board = []
        self.buttons = []
        self.game_active = False
        self.last_clicked_pos = None

        self.setup_main_menu()

    def setup_main_menu(self):
        # Reset toàn bộ trạng thái về mặc định cho "Fresh Start"
        self.score_x = 0
        self.score_o = 0
        self.target_score.set(3)
        self.starting_player = "X"
        self.current_player = "X"
        self.game_active = False
        self.last_clicked_pos = None

        self.clear_window()
        self.menu_frame = tk.Frame(self.root, bg=COLOR_BG_MAIN)
        self.menu_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(self.menu_frame, text="DUC_TICTACTOEV1", font=("Segoe UI", 28, "bold"), bg=COLOR_BG_MAIN,
                 fg="#1a1a1a").pack(pady=10)

        target_frame = tk.Frame(self.menu_frame, bg=COLOR_BG_MAIN)
        target_frame.pack(pady=15)
        tk.Label(target_frame, text="Thể thức trận đấu:", font=("Segoe UI", 12, "bold"), bg=COLOR_BG_MAIN).pack(
            anchor="w", pady=(0, 5))

        tk.Radiobutton(target_frame, text="BO3 (Chạm 2 trước)", variable=self.target_score, value=2, bg=COLOR_BG_MAIN,
                       font=("Segoe UI", 10)).pack(anchor="w", pady=2)
        tk.Radiobutton(target_frame, text="BO5 (Chạm 3 trước)", variable=self.target_score, value=3, bg=COLOR_BG_MAIN,
                       font=("Segoe UI", 10)).pack(anchor="w", pady=2)
        tk.Radiobutton(target_frame, text="BO7 (Chạm 4 trước)", variable=self.target_score, value=4, bg=COLOR_BG_MAIN,
                       font=("Segoe UI", 10)).pack(anchor="w", pady=2)

        style = {"font": ("Segoe UI", 12, "bold"), "width": 25, "height": 2, "relief": "flat", "cursor": "hand2"}
        tk.Button(self.menu_frame, text="Chế độ 3x3 (3 để thắng)", bg="#007bff", fg="white",
                  command=lambda: self.start_game(3, 3), **style).pack(pady=10)
        tk.Button(self.menu_frame, text="Chế độ 8x8 (4 để thắng)", bg="#28a745", fg="white",
                  command=lambda: self.start_game(8, 4), **style).pack(pady=10)

    def start_game(self, size, win_req):
        self.size = size
        self.win_req = win_req
        self.build_game_ui()
        self.new_round()

    def new_round(self):
        self.current_player = self.starting_player  # Lấy người đi trước theo lượt luân phiên
        self.board = [["" for _ in range(self.size)] for _ in range(self.size)]
        self.moves_played = 0
        self.game_active = True
        self.last_clicked_pos = None

        if self.buttons:
            for r in range(self.size):
                for c in range(self.size):
                    self.buttons[r][c].config(text="", bg=COLOR_BG_BUTTON, state="normal", cursor="hand2")

        self.update_score_display()
        # Hiển thị rõ ai là người mở màn hiệp này
        self.lbl_status.config(
            text=f"{self.current_player} đi trước • Lượt của: {self.current_player}",
            fg="#666"
        )

    def build_game_ui(self):
        self.clear_window()
        self.score_frame = tk.Frame(self.root, bg="#f8f9fa", pady=15)
        self.score_frame.pack(fill="x")

        target = self.target_score.get()
        tk.Label(self.score_frame, text=f"Mục tiêu: {target} điểm", font=("Segoe UI", 10, "italic"), bg="#f8f9fa",
                 fg="#6c757d").pack()

        self.lbl_score = tk.Label(self.score_frame, text="", font=("Segoe UI", 22, "bold"), bg="#f8f9fa")
        self.lbl_score.pack()

        self.lbl_status = tk.Label(self.score_frame, text="", font=("Segoe UI", 12, "bold"), bg="#f8f9fa")
        self.lbl_status.pack()

        self.game_frame = tk.Frame(self.root, bg="#dee2e6", padx=5, pady=5)
        self.game_frame.pack(pady=20)

        self.buttons = [[None for _ in range(self.size)] for _ in range(self.size)]
        btn_font = ("Segoe UI", 12 if self.size == 8 else 20, "bold")
        btn_w, btn_h = (4, 2) if self.size == 8 else (6, 3)

        for r in range(self.size):
            for c in range(self.size):
                btn = tk.Button(self.game_frame, text="", font=btn_font, width=btn_w, height=btn_h,
                                bg=COLOR_BG_BUTTON, relief="flat", cursor="hand2",
                                command=lambda row=r, col=c: self.handle_move(row, col))
                btn.grid(row=r, column=c, padx=2, pady=2)
                btn.bind("<Enter>", lambda e, row=r, col=c: self.on_hover_enter(e, row, col))
                btn.bind("<Leave>", lambda e, row=r, col=c: self.on_hover_leave(e, row, col))
                self.buttons[r][c] = btn

        tk.Button(self.root, text="Quay lại Menu", font=("Segoe UI", 10), command=self.setup_main_menu,
                  relief="flat", bg="#6c757d", fg="white", padx=20, cursor="hand2").pack(pady=10)

    def on_hover_enter(self, event, r, c):
        if not self.game_active: return
        if self.board[r][c] == "":
            event.widget.config(bg=COLOR_BG_HOVER)

    def on_hover_leave(self, event, r, c):
        if not self.game_active: return
        # Fix logic chuẩn "nước suối" của anh Đức
        if self.board[r][c] == "":
            event.widget.config(bg=COLOR_BG_BUTTON)
        else:
            if (r, c) == self.last_clicked_pos:
                event.widget.config(bg=COLOR_BG_LAST_MOVE)
            else:
                event.widget.config(bg=COLOR_BG_PREV_MOVE)

    def update_score_display(self):
        self.lbl_score.config(text=f"X: {self.score_x}  |  O: {self.score_o}")
        if self.score_x > self.score_o:
            self.lbl_score.config(fg=COLOR_TEXT_X)
        elif self.score_o > self.score_x:
            self.lbl_score.config(fg=COLOR_TEXT_O)
        else:
            self.lbl_score.config(fg="#333")

    def handle_move(self, r, c):
        if not self.game_active or self.board[r][c] != "": return

        if self.last_clicked_pos:
            lr, lc = self.last_clicked_pos
            self.buttons[lr][lc].config(bg=COLOR_BG_PREV_MOVE)

        self.board[r][c] = self.current_player
        self.last_clicked_pos = (r, c)
        self.moves_played += 1

        color = COLOR_TEXT_X if self.current_player == "X" else COLOR_TEXT_O
        self.buttons[r][c].config(text=self.current_player, fg=color, bg=COLOR_BG_LAST_MOVE)

        win_path = self.check_win_path(r, c)

        if win_path:
            self.game_active = False
            self.process_win(win_path)
        elif self.moves_played == self.size * self.size:
            self.game_active = False
            self.root.update_idletasks()
            self.root.after(200, self.next_round_after_draw)
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.lbl_status.config(text=f"Lượt của: {self.current_player}")

    def next_round_after_draw(self):
        messagebox.showinfo("Hòa hiệp đấu", "Hiệp này hòa! Đấu lại hiệp này.")
        self.new_round()

    def check_win_path(self, r, c):
        symbol = self.board[r][c]
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        for dr, dc in directions:
            path = [(r, c)]
            for i in range(1, self.win_req):
                nr, nc = r + dr * i, c + dc * i
                if 0 <= nr < self.size and 0 <= nc < self.size and self.board[nr][nc] == symbol:
                    path.append((nr, nc))
                else:
                    break
            for i in range(1, self.win_req):
                nr, nc = r - dr * i, c - dc * i
                if 0 <= nr < self.size and 0 <= nc < self.size and self.board[nr][nc] == symbol:
                    path.append((nr, nc))
                else:
                    break
            if len(path) >= self.win_req:
                path.sort(key=lambda p: (p[0] - r) * dr + (p[1] - c) * dc)
                return path
        return None

    def process_win(self, win_path):
        for (r, c) in win_path:
            final_color = COLOR_BG_WIN_FINAL if (r, c) == self.last_clicked_pos else COLOR_BG_WIN
            self.buttons[r][c].config(bg=final_color, fg=COLOR_TEXT_WIN, state="disabled")

        for r in range(self.size):
            for c in range(self.size):
                self.buttons[r][c].config(state="disabled", cursor="arrow")

        self.root.update_idletasks()
        if self.current_player == "X":
            self.score_x += 1
        else:
            self.score_o += 1

        self.update_score_display()

        # Luân phiên người đi trước cho hiệp sau
        self.starting_player = "O" if self.starting_player == "X" else "X"

        if self.score_x >= self.target_score.get() or self.score_o >= self.target_score.get():
            self.lbl_status.config(text=f"CHÚC MỪNG {self.current_player}!", fg="#28a745")
            self.root.after(600, self.show_final_winner)
        else:
            self.root.after(300, self.next_round_after_win)

    def next_round_after_win(self):
        messagebox.showinfo("Kết thúc hiệp", f"{self.current_player} thắng hiệp này!")
        self.new_round()

    def show_final_winner(self):
        messagebox.showinfo("VÔ ĐỊCH!", f"Tuyệt vời! {self.current_player} đã chiến thắng chung cuộc!")
        self.setup_main_menu()

    def clear_window(self):
        for widget in self.root.winfo_children(): widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = DucTicTacToeApp(root)
    root.mainloop()