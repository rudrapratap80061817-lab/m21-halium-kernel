import glob, re, sys

hits = []
for path in glob.glob("kernel/drivers/gpu/arm/**/*.c", recursive=True):
    with open(path, "r", errors="ignore") as f:
        txt = f.read()
    if "Failed to get pid pointer" in txt and "find_get_pid(" in txt:
        hits.append((path, txt))

if not hits:
    print("ERROR: Failed to get pid pointer not found!")
    sys.exit(1)

for path, txt in hits:
    print("PATCHING:", path)
    if "pid_namespace.h" not in txt:
        txt = txt.replace("#include ", "#include <linux/pid_namespace.h>\n#include ", 1)
    pat = r"find_get_pid\(([^()]+)\)"
    repl = (
        r"({ struct pid *__mp = find_get_pid(\1); "
        r"if (!__mp) { rcu_read_lock(); __mp = get_pid(find_pid_ns(\1, &init_pid_ns)); rcu_read_unlock(); } "
        r"__mp; })"
    )
    new_txt, n = re.subn(pat, repl, txt)
    print(f"Replaced {n} find_get_pid() call(s) in {path}")
    with open(path, "w") as f:
        f.write(new_txt)
