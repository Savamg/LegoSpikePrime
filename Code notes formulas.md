## 

## **Common formulas**

**Error= Target \- sensor**  
**correction= kpi \* error**

*Absolute value is used to compare both wheels rotations. This is an encoder.To calculate the error we compare the wheel's absolute value.*

**Error= \|Left wheel rotation\| \- \|Right wheel rotation\|**  
**\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_**

## **Turn with encoders**

**Wheel’s \=**  
  		left\_motor= speed \+ correction  
right\_motor= speed- correction

**Length of the arc / distance I need to travel. \= L**

**$L=\frac{\pi \ *\ D*a\ }{360}$**	  
D= distance between both wheels  
a= angle

We need to know the length of the arc to be able to turn to the desired angle precisely. With this formula:

$Motor\ degrees\ =\ \frac{L*360}{\pi *d}$  
d= diameter of the wheel.

In the desired degrees we can subtract a little number to be more precise (as it is not going to be perfect)

angleCorrection= 5 (we are going to be changing this value after testing)  
Desired degree= angle \- angleCorrection  
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## **Gyro-Based turning.**

Measurements of the gyro

* Yaw : measures rotation in degrees.  
* Pitch  
* Raw

Difference between encoders’ movement and gyro’s movement

1. Encoders move both wheels, the center of the circle is the center of gravity of the robot. Only measures how much the wheel rotates, depending on wheel movement and ground grip, affected by the wheel slip giving slightly different results.  
2. The gyro moves only one wheel, the center of rotation is the wheel that is not moving. Measures how much the robot rotatates.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## **Advanced line follower**

* First basic method (On/Off) : moves in a zigzag method.  
* **P controller:** Makes corrections based on how far the robot is from the setPoint. We need the following:  
  * SetPoint: what the sensor should read at the edge of the line  
  * sensorValue  
  * Error  
  * Correction  
  * Kp: proportional gain  
  * Base speed

