(* Lab 4: hold a water tank at the set point with a contactor.
   Change only ONOFF. The program TEST simulates the tank, 0.1 s for each scan, 60 times faster than real. *)

FUNCTION_BLOCK ONOFF
  VAR_INPUT
    PV, SP, HYS : REAL;         (* temperature, set point, half of the band: +-HYS *)
    ENABLE : BOOL;
    MIN_OFF : TIME;             (* the contactor must rest this long *)
  END_VAR
  VAR_OUTPUT
    HEAT : BOOL;
  END_VAR
  VAR
    REST : TON;
  END_VAR
  REST(IN := NOT HEAT, PT := MIN_OFF);
  IF NOT ENABLE OR PV > SP + HYS THEN
    HEAT := FALSE;
  ELSIF PV < SP - HYS AND (HEAT OR REST.Q) THEN
    HEAT := TRUE;
  END_IF;
END_FUNCTION_BLOCK

(* ---------------- test program: do not change ---------------- *)
PROGRAM TEST
  VAR
    (* DONE: finished tests, FAIL: number of the first failed test (0 = none), CODE: appears when all tests pass *)
    DONE AT %QW0 : INT;
    FAIL AT %QW1 : INT;
    CODE AT %QW2 : INT;
  END_VAR
  VAR
    C : ONOFF;
    T_W : REAL := 25.0;         (* water, degrees C *)
    T_H : REAL := 25.0;         (* heater element *)
    TMIN, TMAX : REAL;
    k, STARTS, SHORT, OFFTIME : INT;
    OLD, ok, GO : BOOL;
    SP : REAL := 80.0;
  END_VAR
  k := k + 1;
  GO := k > 50 AND k < 3600;
  C(PV := T_W, SP := SP, HYS := 2.0, ENABLE := GO, MIN_OFF := T#10s);
  (* plant *)
  IF C.HEAT THEN T_H := T_H + 1.0; END_IF;
  T_H := T_H - (T_H - T_W) * 0.10;
  T_W := T_W + (T_H - T_W) * 0.02 - (T_W - 25.0) * 0.0006;
  (* measurements *)
  IF C.HEAT AND NOT OLD THEN
    STARTS := STARTS + 1;
    IF OFFTIME < 98 THEN SHORT := SHORT + 1; END_IF;
  END_IF;
  IF C.HEAT THEN OFFTIME := 0; ELSE OFFTIME := OFFTIME + 1; END_IF;
  OLD := C.HEAT;
  IF k = 1800 THEN TMIN := T_W; TMAX := T_W; END_IF;
  IF k > 1800 AND k < 3600 THEN TMIN := MIN(TMIN, T_W); TMAX := MAX(TMAX, T_W); END_IF;
  (* tests *)
  ok := TRUE;
  CASE k OF
    40:   DONE := 1; ok := NOT C.HEAT;                          (* 1: disabled = off *)
    200:  DONE := 2; ok := C.HEAT;                              (* 2: a cold tank is heated *)
    3500: DONE := 3; ok := TMIN > 76.0 AND TMAX < 84.0;         (* 3: near the set point *)
    3510: DONE := 4; ok := TMAX - TMIN > 2.5;                   (* 4: there is a band *)
    3520: DONE := 5; ok := SHORT = 0;                           (* 5: the contactor rests 10 s *)
    3530: DONE := 6; ok := STARTS < 25 AND STARTS > 3;          (* 6: few starts *)
    3610: DONE := 7; ok := NOT C.HEAT;                          (* 7: disabled again *)
          IF FAIL = 0 AND ok THEN CODE := 4826; END_IF;
  END_CASE;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 5000 THEN k := 5000; END_IF;
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
