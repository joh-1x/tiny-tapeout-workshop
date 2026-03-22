
/*
      -- 1 --
     |       |
     6       2
     |       |
      -- 7 --
     |       |
     5       3
     |       |
      -- 4 --   . 8
*/

module seg7 (
    input wire [3:0] counter,
    output reg [7:0] segments,
    input wire ena_dot
);

    always @(*) begin
        case(counter)
            //                     7654321
            0:  segments[6:0] = 7'b0111111;
            1:  segments[6:0] = 7'b0000110;
            2:  segments[6:0] = 7'b1011011;
            3:  segments[6:0] = 7'b1001111;
            4:  segments[6:0] = 7'b1100110;
            5:  segments[6:0] = 7'b1101101;
            6:  segments[6:0] = 7'b1111101;
            7:  segments[6:0] = 7'b0000111;
            8:  segments[6:0] = 7'b1111111;
            9:  segments[6:0] = 7'b1101111;
            10: segments[6:0] = 7'b1110111;
            11: segments[6:0] = 7'b1111100;
            12: segments[6:0] = 7'b0111001;
            13: segments[6:0] = 7'b1011110;
            14: segments[6:0] = 7'b1111001;
            15: segments[6:0] = 7'b1110001;
	    default:
                segments[6:0] = 7'b0000000;
        endcase
        segments[7] = ena_dot;
    end

endmodule
