# test for communication
import sys
import select
import time

poll_obj = select.poll()
poll_obj.register(sys.stdin, select.POLLIN)

# 'command' is the command that you are waiting for from the PI
# 'ack' is the message that will be sent to confirm it happened correctly
# returns true once it's completed as an internal check for your logic

def get_response(command="DEFAULT", ack="CONFIRM"):
    waiting = True
    while waiting:
        if poll_obj.poll(0):
            pi_command = sys.stdin.readline().strip()

            if pi_command == command:
                print("ACK:", ack)
                return True
                waiting = False

status = get_response("SYS_CHECK", "ALL_GOOD")

time.sleep(5)
print(status)
