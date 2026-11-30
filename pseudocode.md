# Pseudocode

## Add
START → READ fields → IF roll exists DISPLAY duplicate ELSE validate fields → CREATE profile → APPEND → SAVE → DISPLAY success → STOP

## Search
START → READ roll → FOR each student IF roll matches DISPLAY profile and STOP loop → IF no match DISPLAY not found → STOP

## Update
START → READ roll → FIND student → IF absent DISPLAY not found ELSE READ field/value → VALIDATE → UPDATE → SAVE → DISPLAY success → STOP

## Delete
START → READ roll → FIND student → IF absent DISPLAY not found ELSE ASK confirmation → IF confirmed REMOVE and SAVE → STOP

## Display
START → IF list empty DISPLAY empty message ELSE FOR each record DISPLAY profile → STOP

## Average
START → IF no records DISPLAY no data ELSE CALCULATE each student's average → CALCULATE mean of averages → DISPLAY → STOP

## Highest scorer
START → IF no records DISPLAY no data ELSE FIND student with maximum average → DISPLAY profile → STOP

## Department filter
START → READ department → FIND matching records → IF none DISPLAY no results ELSE DISPLAY each → STOP

## Count
START → COUNT records → DISPLAY count → STOP

## Unique departments and subjects
START → COLLECT department and subject values → CONVERT to sets → DISPLAY sorted unique sets → STOP
