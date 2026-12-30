`timescale 1ns / 1ps

// Task 3 reuses the Task 2 combinational digital-controller logic.
// Active-HIGH reset has priority; output is enabled only when reset=0,
// enable=1, input_a=1 and input_b=1.
module digital_controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire y
);

    assign y = (~reset) & enable & input_a & input_b;

endmodule
