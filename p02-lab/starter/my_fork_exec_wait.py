"""My own minimal POSIX demo (Linux/macOS only): fork -> execv -> waitpid."""
import os, sys
pid = os.fork()                      # duplicate the calling process
if pid == 0:                         # child: same code, new PID
    print(f"CHILD after fork: PID={os.getpid()} PPID={os.getppid()}", flush=True)
    os.execv("/bin/echo", ["echo", "CHILD after execv: program image is now /bin/echo"])
else:                                # parent
    _, status = os.waitpid(pid, 0)   # block until the child exits, then reap it
    print(f"PARENT: waitpid({pid}) returned, exit code {os.waitstatus_to_exitcode(status)}", flush=True)
