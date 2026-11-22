
// Automatic Box Drawing Program
// Starting row = 81
// Height = 20 rows
// Width = 32 pixels

@18976
D=A
@R13
M=D

@20
D=A
@R14
M=D

@R15
M=-1

(ROW)

// Draw first word
@R15
D=M
@R13
A=M
M=D

// Move to second word
@R13
M=M+1

// Draw second word
@R15
D=M
@R13
A=M
M=D

// Move to next screen row
@31
D=A
@R13
M=D+M

// Decrease row counter
@R14
MD=M-1
@ROW
D;JGT

// Stop here and keep the box visible
(END)
@END
0;JMP
