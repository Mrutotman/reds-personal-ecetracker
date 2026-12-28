(* Lab 5, last part: the PI controller of your calculation, now in a PLC, on a live heat exchanger.
   This plant is faster than the one in step.csv: K = 0.80 degrees C for each %, T = 24 s, dead time L = 8 s.
   Compute Kp and Ti with the same lambda rule, and write the controller. *)

FUNCTION_BLOCK PI
  VAR_INPUT
    PV, SP : REAL;              (* temperature and set point, degrees C *)
    TS : REAL;                  (* time of one scan, s *)
  END_VAR
  VAR_OUTPUT
    OUT : REAL;                 (* steam valve, 0 to 100 % *)
  END_VAR
  VAR
    KP : REAL := 1.0;
    TI : REAL := 99.0;           (* s *)
    I : REAL := 40.0;           (* integral part, % *)
    E, U : REAL;
  END_VAR
  (* TODO: E, the integral part, the sum U, the limits 0 to 100 %, and no windup: the integral stands still while the valve is at a limit *)
  E := SP - PV;
  OUT := 40.0 + KP * E;
END_FUNCTION_BLOCK
