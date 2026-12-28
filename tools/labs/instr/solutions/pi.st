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
    KP : REAL := 1.875;
    TI : REAL := 24.0;           (* s *)
    I : REAL := 40.0;           (* integral part, % *)
    E, U : REAL;
  END_VAR
  E := SP - PV;
  U := KP * E + I;
  IF (U < 100.0 OR E < 0.0) AND (U > 0.0 OR E > 0.0) THEN
    I := I + KP * E * TS / TI;
  END_IF;
  OUT := LIMIT(0.0, KP * E + I, 100.0);
END_FUNCTION_BLOCK
