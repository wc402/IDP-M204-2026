from robot import * 

## Calibration constants
BASESPEED=80 #Initial motor speed (both motors, pwm %)
SEARCHSPEED=50 #Speed for final, untimed turn segement (pwm%)
REVERSESPEED=60
STEP=1 #Error multiplication factor for line following control (moving forwards)
MAXSTEER=20 #Maximum additional steering for path correction (pwm%)
HALL_THRESHOLD=15 #Change in reading required for a magnet to be deemed present(mV, CALIBRATE)
HALL_DISTANCE=40 #Distance at which Hall reading is taken to determine the polarity of a package (mm, CALIBRATE)
PACKAGE_DISTANCE=420 #Distance sensor reading below which a package is determined to be in a bay (mm, CALIBRATE)
HALL_SETTLE=100 #time delay before taking a hall sensor reading)(ms)
DEBOUNCE = 500 #Debouncing delay for button(ms)
JUNCTION_LOOPS=10 #Number of times a junction must be detected before it can be acted upon
CLEAR_LOOPS=10 #Number of times outer sensors must be clear for before a new junction can be detected
TIMEOUT90=1000 #ms for initial, timed segment of 90 degree turn
TIMEOUT_SPIN=3500 #ms for initial, timed segment of 180 degree turn
TIMEOUT_FORWARD=600 # time to move wheels forward onto junction for a turn (ms)
REVERSE_MS=1500 #time to reverse before going forwards to correct line following (ms)
FORWARD_MS=300 #time to go forwards during reversing to correct line following (ms)
SERVO_GRAB_CAL_TABLE = [ #Used to calibrate servo motors
    (0,   5332),
    (27,  11897),
    (54,  18960),
    (81,  26003),
    (108, 32781),
    (135, 39680),
    (162, 46165),
    (189, 51563),
    (216, 56142),
    (243, 60008),
    (270, 62970)
]

## State definition
(STOPPED, IDLE, FOLLOW_LINE, AT_JUNCTION, REVERSING, TURNING, DETECTING_PACKAGE, GRABBING, RELEASING, WAITING)=range(10) #Possible states
STRAIGHT, LEFT, RIGHT, SPIN, COLLECT, DROP, REVERSE, WAIT = range(8) #Possible route actions

#Route mapping
N=6

#PICKUP
start_ramp = [WAIT] #assuming WAIT includes moving forward once green
pickup_on_left = [LEFT, COLLECT, RIGHT]*N #assuming COLLECT is followed by REVERSE
pickup_on_right = [RIGHT, COLLECT, LEFT]*N #assuming COLLECT is followed by REVERSE
pickup_start = [REVERSE] * (N+2)
pass_drop = [STRAIGHT, STRAIGHT]
left_corner_start = [RIGHT, STRAIGHT, LEFT, REVERSE]
right_corner_start = [LEFT, STRAIGHT, RIGHT, REVERSE]

#LEFT DROP
start_left = [LEFT, STRAIGHT, RIGHT]
left_drop1 = [RIGHT, DROP, RIGHT] #assuming DROP is followed by REVERSE
left_drop2 = [STRAIGHT, RIGHT, DROP, RIGHT, STRAIGHT] #assuming DROP is followed by REVERSE
left_start = [LEFT, STRAIGHT, LEFT]

#RIGHT DROP
start_right = [RIGHT, STRAIGHT, LEFT]
right_drop1 = [LEFT, DROP, LEFT] #assuming DROP is followed by REVERSE
right_drop2 = [STRAIGHT, LEFT, DROP, LEFT, STRAIGHT] #assuming DROP is followed by REVERSE
right_start = [RIGHT, STRAIGHT, RIGHT]

#DROPOFF ROUTE
left_dropoff = start_left + left_drop1 + left_start #removed left_drop2 for now
right_dropoff = start_right + right_drop1 + right_start #removed right_drop2 for now
dropoff_route = left_dropoff + right_dropoff

upper_left = [STRAIGHT] + start_ramp + pickup_on_left + pickup_start + dropoff_route
upper_right = start_ramp + pickup_on_right + pickup_start + dropoff_route
lower_left = [REVERSE] + start_left + pass_drop + pickup_on_right + pickup_start + [REVERSE] + left_corner_start + dropoff_route
lower_right = [REVERSE] + start_right + pass_drop + pickup_on_left + pickup_start + [REVERSE] + right_corner_start + dropoff_route

#start on central junction
#route = upper_left + upper_right + lower_left + lower_right

if __name__=="__main__":
    robot=Robot()
    robot.test_servo()
    robot.run()












