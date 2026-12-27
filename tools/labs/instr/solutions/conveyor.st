(* Lab 6: start a conveyor. START: the horn sounds for 3 s, then the motor runs until a stop condition.
   Change only CONVEYOR. *)

FUNCTION_BLOCK CONVEYOR
  VAR_INPUT
    START : BOOL;               (* push button, only its edge counts *)
    STOP_OK : BOOL;             (* normally closed stop button: FALSE = pressed or wire broken *)
    THERMAL_OK : BOOL;          (* FALSE = the motor protection has tripped *)
    PART : BOOL;                (* light barrier at the end *)
  END_VAR
  VAR_OUTPUT
    HORN, MOTOR : BOOL;
    COUNT : INT;                (* parts since the last start *)
  END_VAR
  VAR
    WARN : TON;
    ES, EP : R_TRIG;            (* edges of START and PART *)
    WANT : BOOL;                (* the memory: somebody wants the conveyor to run *)
  END_VAR
  ES(CLK := START);
  EP(CLK := PART);
  IF ES.Q AND NOT WANT THEN
    WANT := TRUE;
    COUNT := 0;
  END_IF;
  IF NOT STOP_OK OR NOT THERMAL_OK THEN
    WANT := FALSE;
  END_IF;
  WARN(IN := WANT, PT := T#3s);
  MOTOR := WANT AND WARN.Q;
  HORN := WANT AND NOT WARN.Q;
  IF MOTOR AND EP.Q THEN
    COUNT := COUNT + 1;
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
    C : CONVEYOR;
    k : INT;
    ok, B_START, B_STOP, TH, PA : BOOL;
  END_VAR
  k := k + 1;
  B_START := (k >= 10 AND k < 15) OR (k >= 150 AND k < 400) OR (k >= 520 AND k < 525) OR (k >= 620 AND k < 625);
  B_STOP := NOT ((k >= 100 AND k < 105) OR (k >= 300 AND k < 303) OR (k >= 535 AND k < 537) OR (k >= 618 AND k < 630));
  TH := NOT (k >= 450 AND k < 500);
  IF k = 410 THEN B_START := TRUE; END_IF;
  PA := (k >= 20 AND k < 25) OR (k >= 60 AND k < 66) OR (k >= 70 AND k < 76) OR (k >= 80 AND k < 95);
  C(START := B_START, STOP_OK := B_STOP, THERMAL_OK := TH, PART := PA);
  ok := TRUE;
  CASE k OF
    5:   DONE := 1; ok := NOT C.MOTOR AND NOT C.HORN;             (* 1: quiet after power on *)
    20:  DONE := 2; ok := C.HORN AND NOT C.MOTOR;                 (* 2: the horn first *)
    45:  DONE := 3; ok := C.MOTOR AND NOT C.HORN;                 (* 3: the motor runs, button released *)
    98:  DONE := 4; ok := C.COUNT = 3;                            (* 4: three parts while it runs *)
    102: DONE := 5; ok := NOT C.MOTOR;                            (* 5: stop *)
    140: DONE := 6; ok := NOT C.MOTOR AND NOT C.HORN;             (* 6: it stays off *)
    200: DONE := 7; ok := C.MOTOR AND C.COUNT = 0;                (* 7: new start, counter at zero *)
    360: DONE := 8; ok := NOT C.MOTOR AND NOT C.HORN;             (* 8: a held START does not start again *)
    445: DONE := 9; ok := C.MOTOR;                                (* 9: pressed again: it runs *)
    452: DONE := 10; ok := NOT C.MOTOR;                           (* 10: motor protection *)
    515: DONE := 11; ok := NOT C.MOTOR AND NOT C.HORN;            (* 11: no start by itself when it is cool *)
    600: DONE := 12; ok := NOT C.MOTOR AND NOT C.HORN;            (* 12: stop during the horn *)
    680: DONE := 13; ok := NOT C.MOTOR AND NOT C.HORN;            (* 13: stop wins over start *)
         IF FAIL = 0 AND ok THEN CODE := 7259; END_IF;
  END_CASE;
  IF NOT ok AND FAIL = 0 THEN FAIL := DONE; END_IF;
  IF k > 1000 THEN k := 1000; END_IF;
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM Inst0 WITH Main : TEST;
  END_RESOURCE
END_CONFIGURATION
