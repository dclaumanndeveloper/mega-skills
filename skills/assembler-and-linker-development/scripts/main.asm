; First module starts at instruction zero.
.import twice
PUSH 1
JZ fallback
CALL twice
JMP done
fallback:
PUSH 0
done:
RET
