(* Lab 3: scale a 4 to 20 mA signal, find a broken wire, compute and count the flow.
   Change only SCALE and FLOW. The program TEST feeds them and shows the result. *)

FUNCTION_BLOCK SCALE
  VAR_INPUT
    mA : REAL;                  (* measured current *)
    LO, HI : REAL;              (* value at 4 mA and at 20 mA *)
  END_VAR
  VAR_OUTPUT
    PV : REAL;                  (* scaled value; it keeps the last good value during a fault *)
    FAULT : BOOL;               (* TRUE below 3.6 mA or above 21.0 mA *)
  END_VAR
  (* TODO *)
  PV := mA;
  FAULT := FALSE;
END_FUNCTION_BLOCK

FUNCTION_BLOCK FLOW
  VAR_INPUT
    DP, DP_MAX : REAL;          (* pressure difference of an orifice, kPa *)
    Q_MAX : REAL;               (* flow at DP_MAX, m3/h *)
    OK : BOOL;                  (* FALSE: signal fault, do not count *)
    TS : REAL;                  (* time of one scan, s *)
  END_VAR
  VAR_OUTPUT
    Q : REAL;                   (* m3/h, 0 below 1% of DP_MAX *)
    TOTAL : REAL;               (* m3 *)
  END_VAR
  (* TODO: the flow follows the square root of the pressure difference *)
  Q := Q_MAX * DP / DP_MAX;
END_FUNCTION_BLOCK

(* ---------------- cables to the live plant: made by plant.py, do not change ---------------- *)
PROGRAM LIVE
  VAR
    DP_MA AT %MW0 : INT;                (* delta p transmitter, 0 to 25 kPa, in microampere *)
    LAMP AT %QX1.0 : BOOL;
    Q10 AT %QW10 : INT;                 (* flow, 0.01 m3/h *)
    T10 AT %QW11 : INT;                 (* total, 0.001 m3 *)
  END_VAR
  VAR
    S : SCALE;
    F : FLOW;
  END_VAR
  S(mA := INT_TO_REAL(DP_MA) / 1000.0, LO := 0.0, HI := 25.0);
  F(DP := S.PV, DP_MAX := 25.0, Q_MAX := 80.0, OK := NOT S.FAULT, TS := 0.1);
  LAMP := S.FAULT;
  Q10 := REAL_TO_INT(F.Q * 100.0);
  T10 := REAL_TO_INT(F.TOTAL * 1000.0) MOD 30000;
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : LIVE;
  END_RESOURCE
END_CONFIGURATION
