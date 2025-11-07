import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import networkx as nx


graph = {} 

def bfs_recommendations(start_user):
    if start_user not in graph:
        return []

    visited = set()
    queue = [(start_user, 0)]
    recommendations = set()

    while queue:
        user, level = queue.pop(0)
        if level >= 2:
            continue

        for friend in graph[user]:
            if friend not in visited:
                visited.add(friend)
                queue.append((friend, level + 1))
                if level == 1 and friend != start_user and friend not in graph[start_user]:
                    recommendations.add(friend)

    return list(recommendations)

def add_user():
    user = user_entry.get().strip()
    if not user:
        messagebox.showwarning("⚠️ Input Error", "Please enter a user name.")
        return

    if user not in graph:
        graph[user] = []
        messagebox.showinfo("✅ Success", f"User '{user}' added successfully.")
        update_user_list()
        user_entry.delete(0, tk.END)
    else:
        messagebox.showinfo("ℹ️ Info", f"User '{user}' already exists.")


def add_friendship():
    user1 = user1_entry.get().strip()
    user2 = user2_entry.get().strip()

    if user1 not in graph or user2 not in graph:
        messagebox.showwarning(" Error", "Both users must exist before adding friendship.")
        return
    if user1 == user2:
        messagebox.showwarning(" Error", "A user cannot be friends with themselves.")
        return

    if user2 not in graph[user1]:
        graph[user1].append(user2)
        graph[user2].append(user1)
        messagebox.showinfo("✅ Success", f"Friendship added between {user1} and {user2}.")
        user1_entry.delete(0, tk.END)
        user2_entry.delete(0, tk.END)
    else:
        messagebox.showinfo(" Info", f"{user1} and {user2} are already friends.")





def show_recommendations():
    user = selected_user.get()
    if not user:
        messagebox.showwarning("⚠️ Error", "Select a user first.")
        return

    recs = bfs_recommendations(user)
    if recs:
        messagebox.showinfo(" Friend Recommendations",
                            f"Recommended friends for {user}:\n\n⭐ " + "\n⭐ ".join(recs))
    else:
        messagebox.showinfo(" Friend Recommendations", f"No new recommendations for {user}.")


def visualize_network():
    if not graph:
        messagebox.showinfo(" Info", "No users to display.")
        return

    G = nx.Graph()
    for user, friends in graph.items():
        for friend in friends:
            G.add_edge(user, friend)

    plt.figure(figsize=(6, 5))
    nx.draw(G, with_labels=True, node_color='#00C4FF', node_size=2000,
            font_size=10, font_weight='bold', edge_color='#333333')
    plt.title("🌐 Social Network Graph", fontsize=14, fontweight="bold", color="#333333")
    plt.show()


def update_user_list():
    user_menu['menu'].delete(0, 'end')
    for user in graph.keys():
        user_menu['menu'].add_command(label=user, command=tk._setit(selected_user, user))

root = tk.Tk()
root.title("🌐 AI Friend Recommendation System (BFS Algorithm)")
root.geometry("750x620")

# Gradient background
bg = tk.Canvas(root, width=800, height=620)
bg.pack(fill="both", expand=True)
bg.create_rectangle(0, 0, 800, 620, fill="#0f2027", outline="")
bg.create_rectangle(0, 0, 800, 620, fill="#203a43", outline="")
bg.create_rectangle(0, 0, 800, 620, fill="#2c5364", outline="")


title_label = tk.Label(root,
    text="🤖 FRIEND RECOMMENDATION SYSTEM (BFS)",
    font=("Century Gothic", 17, "bold"),
    bg="#2c5364", fg="#00FFD1"
)
title_label.place(x=70, y=20)


def create_card(y, title):
    frame = tk.Frame(root, bg="#ffffff", bd=0, relief="flat", highlightbackground="#00FFD1", highlightthickness=2)
    tk.Label(frame, text=title, font=("Century Gothic", 12, "bold"),
             bg="#00C4FF", fg="white", width=35, pady=4).pack()
    frame.place(x=80, y=y, width=600, height=100)
    return frame

frame1 = create_card(80, "➕ Add New User")
tk.Label(frame1, text="User Name:", font=("Century Gothic", 10), bg="white").place(x=30, y=45)
user_entry = ttk.Entry(frame1, width=25)
user_entry.place(x=130, y=45)
add_user_btn = tk.Button(frame1, text="Add User", bg="#00FFD1", fg="black",
                         font=("Century Gothic", 10, "bold"), relief="flat", command=add_user)
add_user_btn.place(x=400, y=43, width=120)

frame2 = create_card(200, "🔗 Add Friendship Connection")
tk.Label(frame2, text="User 1:", font=("Century Gothic", 10), bg="white").place(x=25, y=45)
user1_entry = ttk.Entry(frame2, width=15)
user1_entry.place(x=90, y=45)
tk.Label(frame2, text="User 2:", font=("Century Gothic", 10), bg="white").place(x=230, y=45)
user2_entry = ttk.Entry(frame2, width=15)
user2_entry.place(x=295, y=45)
add_friend_btn = tk.Button(frame2, text="Add Friendship", bg="#00FFD1", fg="black",
                           font=("Century Gothic", 10, "bold"), relief="flat", command=add_friendship)
add_friend_btn.place(x=430, y=43, width=140)


frame3 = create_card(320, " Get Friend Recommendations")
tk.Label(frame3, text="Select User:", font=("Century Gothic", 10), bg="white").place(x=30, y=45)
selected_user = tk.StringVar()
user_menu = ttk.OptionMenu(frame3, selected_user, "")
user_menu.place(x=140, y=45, width=150)
show_btn = tk.Button(frame3, text="Show Recommendations", bg="#00FFD1", fg="black",
                     font=("Century Gothic", 10, "bold"), relief="flat", command=show_recommendations)
show_btn.place(x=320, y=43, width=200)


visual_btn = tk.Button(root, text="📊 VISUALIZE NETWORK GRAPH", command=visualize_network,
                       bg="#00FFD1", fg="black", font=("Century Gothic", 12, "bold"),
                       relief="flat", activebackground="#00C4FF", cursor="hand2")
visual_btn.place(x=180, y=460, width=380, height=40)

footer = tk.Label(root,
    text=" BFS, Tkinter & Matplotlib",
    font=("Century Gothic", 9, "italic"),
    bg="#2c5364", fg="white"
)
footer.place(x=180, y=560)

root.mainloop()
