choice = int(input("enter your choice (1-5)"))
if choice == 1:
    print ( "calculate velocity" )

    displacement = int(input( "enter value of displacement" ))

    time = int(input( "enter value of time" ))

    velocity = displacement / time

    print ( "velocity is", velocity )


elif choice == 2:
    print ( "calculate workdone" )

    force = int(input( "enter value of force" ))

    distance = int(input( "enter value distance" ))

    workdone = force * distance

    print ( "work done is", workdone )


elif choice == 3:
    print ( "calculate speed" )

    distance = int(input( "enter value distance" ))

    time = int(input( "enter value time" ))

    speed = distance / time

    print ( "speed is", speed )


elif choice == 4:
    print ( "calculate force" )

    mass = int(input( "enter value mass" ))

    acceleration = int(input( "enter value acceleration" ))

    force = mass * acceleration

    print ( "force is", force )


elif choice == 5:
    print ( "calculate power" )

    workdone = int(input( "enter value workdone" ))

    time = int(input( "enter value time" ))

    power = workdone / time

    print ( "power is", power )

else: print( "please input correct value" )





