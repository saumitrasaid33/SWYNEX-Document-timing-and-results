`timescale 1ns / 1ps

module tb_digital_controller;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire y;

    integer total;
    integer passed;
    integer failed;

    digital_controller dut (
        .reset   (reset),
        .enable  (enable),
        .input_a (input_a),
        .input_b (input_b),
        .y       (y)
    );

    // Case equality (===) is intentional: it allows the testbench to check
    // the expected X result for the two documented invalid-input tests.
    task run_case;
        input [8*20-1:0] test_id;
        input expected;
        begin
            #5;
            total = total + 1;
            if (y === expected) begin
                passed = passed + 1;
                $display("%s,%b,%b,%b,%b,%b,%b,PASS",
                         test_id, reset, enable, input_a, input_b, expected, y);
            end else begin
                failed = failed + 1;
                $display("%s,%b,%b,%b,%b,%b,%b,FAIL",
                         test_id, reset, enable, input_a, input_b, expected, y);
            end
        end
    endtask

    initial begin
        total  = 0;
        passed = 0;
        failed = 0;

        $display("case_id,reset,enable,input_a,input_b,expected,observed,status");

        // All 16 supplied practice-data.csv cases.
        reset=0; enable=0; input_a=0; input_b=0; run_case("T01", 1'b0);
        reset=0; enable=0; input_a=0; input_b=1; run_case("T02", 1'b0);
        reset=0; enable=0; input_a=1; input_b=0; run_case("T03", 1'b0);
        reset=0; enable=0; input_a=1; input_b=1; run_case("T04", 1'b0);
        reset=0; enable=1; input_a=0; input_b=0; run_case("T05", 1'b0);
        reset=0; enable=1; input_a=0; input_b=1; run_case("T06", 1'b0);
        reset=0; enable=1; input_a=1; input_b=0; run_case("T07", 1'b0);
        reset=0; enable=1; input_a=1; input_b=1; run_case("T08", 1'b1);
        reset=1; enable=0; input_a=0; input_b=0; run_case("T09", 1'b0);
        reset=1; enable=0; input_a=0; input_b=1; run_case("T10", 1'b0);
        reset=1; enable=0; input_a=1; input_b=0; run_case("T11", 1'b0);
        reset=1; enable=0; input_a=1; input_b=1; run_case("T12", 1'b0);
        reset=1; enable=1; input_a=0; input_b=0; run_case("T13", 1'b0);
        reset=1; enable=1; input_a=0; input_b=1; run_case("T14", 1'b0);
        reset=1; enable=1; input_a=1; input_b=0; run_case("T15", 1'b0);
        reset=1; enable=1; input_a=1; input_b=1; run_case("T16", 1'b0);

        // Synthetic missing-input case: blank input_a is represented as Z.
        reset=0; enable=1; input_a=1'bz; input_b=1; run_case("MISSING_A", 1'bx);

        // Synthetic constraint violation: reset must be a known binary value.
        reset=1'bx; enable=1; input_a=1; input_b=1; run_case("INVALID_RESET", 1'bx);

        $display("SUMMARY,total=%0d,passed=%0d,failed=%0d", total, passed, failed);
        if (failed == 0)
            $display("OVERALL,PASS");
        else
            $display("OVERALL,FAIL");

        $finish;
    end

endmodule
