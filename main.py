import discord
import os
import json
import random
import threading
import traceback
import re
from discord import app_commands
from typing import Literal,Optional

TOKEN = os.environ.get("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_TOKENが設定されていません")

def check_divisor(num):
    i = num
    divisor_list = []
    while i > 1:
        check = num/i
        if isinstance(check, int):
            divisor_list.append(check)
            i = i-1
        else:
            i = i-1
    divisor_list.append(num)
    return divisor_list

def big_divisor(num1,num2):
    biggest_divisor = 1
    i = 0
    div_list1 = check_divisor(num1)
    div_list2 = check_divisor(num2)
    if len(div_list1) < len(div_list2):
        while i != len(div_list1):
            check = num2/div_list1[i]
            if isinstance(check, int):
                biggest_divisor = div_list1[i]
                i = i+1
            else:
                i = i+1
    else:
        while i != len(div_list2):
            check = num1/div_list2[i]
            if isinstance(check, int):
                biggest_divisor = div_list2[i]
                i = i+1
            else:
                i = i+1
    return biggest_divisor

def mathq(level, operation)
   if level == 1
        match operation:
            case 1:
                num1 = random.randint(1, 100)
                num2 = random.randint(1, 100)
                result = num1+num2
                q_txt = f"{num1}+{num2}は？"
            case 2:
                num1 = random.randint(1, 100)
                num2 = random.randint(1, num1)
                result = num1-num2
                q_txt = f"{num1}-{num2}は？"
            case 3:
                num1 = random.randint(1,10)
                num2 = random.randint(1,100)
                result = num1*num2
                q_txt = f"{num1}×{num2}は？"
            case 4:
                num1 = random.randint(1, 100)
                divisor_list = check_divisor(num1)
                num2 = divisor_list[random.randint(1, len(divisor_list))-1]
                result = num1/num2
                q_txt = f"{num1}÷{num2}は？"
            return q_txt, result
    elif level == 2:
        match operation:
            case 1:
                num1 = random.randint(1, 100)
                num2 = random.randint(1, 100)
                results = []
                results.append(num1+num2)
                results.append(num1-num2)
                results.append(num1*num2)
                if num2 in check_divisor(num1):
                    results.append(num1/num2)
                op_symbols = ["+", "-", "×", "÷"]
                op_decide1 = random.randint(0, len(results)-1)
                op_decide2 = random.randint(0, len(results)-1)
                while op_decide1 == op_decide2:
                    op_decide2 = random.randint(0, len(results)-1)
                result = f"x={num1},y={num2}"
                q_txt = " x{op_symbols[op_decide1]}y={results[op_decide1]}\n x{op_symbols[op_decide2]}y={results[op_decide2]}"
            case 2:
                num1 = random.randint(-10, 10)
                num2 = ranodm.randint(-10, 10)
                coefficient1 = random.randint(1, 2)
                coefficient2 = random.randint(1, 2)
                if coefficient1*coefficient2 == 1:
                    result = f"x={num1},{num2}"
                    if -num1-num2 < 0:
                        if -num1*-num2 < 0:
                            q_txt = f"x²+{-num1-num2}{num1*num2}"
                        else:
                            q_txt = f"x²+{-num1-num2}+{num1*num2}"
                    else:
                        if -num1*-num2 < 0:
                            q_txt = f"x²{-num1-num2}{num1*num2}"
                        else:
                            q_txt = f"x²{-num1-num2}+{num1*num2}"
                else:
                    check1 = num1/coefficient1
                    check2 = num2/coefficient2
                    if isinstance(check1, int):
                        if isinstance(check2, int):
                            result = f"x={check1},{check2}"
                        else:
                            result = f"x={check1},{num2}/{coefficient2}"
                    else:
                        result = f"x={num1}/{coefficient1},{num2}/{coefficient2}"
                    if -num1*coefficient1-num2*coefficient2 < 0:
                        if -num1*-num2 < 0:
                            q_txt = f"{coefficient1*coefficient2}x²+{-num1*coefficient1-num2*coefficient2}{num1*num2}"
                        else:
                            q_txt = f"{coefficient1*coefficient2}x²+{-num1*coefficient1-num2*coefficient2}+{num1*num2}"
                    else:
                        if -num1*-num2 < 0:
                            q_txt = f"{coefficient1*coefficient2}x²{-num1*coefficient1-num2*coefficient2}{num1*num2}"
                        else:
                            q_txt = f"{coefficient1*coefficient2}x²{-num1*coefficient1-num2*coefficient2}+{num1*num2}"
            case 3:
                num1 = random.randint(-20, 20)
                num2 = random.randint(-20, 20)
                num3 = random.randint(-20, 20)
                num4 = random.randint(-20, 20)
                while num3 == num1:
                    num3 = random.randint(-20, 20)
                while num4 == num2:
                    num4 = random.randint(-20, 20)
                q_txt = f"2点A({num1},{num2}),B({num3},{num4})を通る直線の方程式を求めよ"
                if num1-num3 > 0:
                    num13 = num1-num3
                    hyphen13 = True
                else:
                    num13 = num3-num1
                    hyphen13 = False
                if num2-nunm4 > 0:
                    num24 = num2-4
                    hyphen13 = True
                else:
                    num24 = num4-num2
                    hyphen24 = False
                common = common_big_divisor(num13,num24)
                if isinstance(num24%num13 == 0):
                    incline = (num2-num4)/(num1-num3)
                else:
                    if num2-4/num1-3 < 0:
                        incline = f"-({num24/common}/{num13/common})"
                    else:
                        incline = f"({num24/common}/{num13/common})"
                    check = num2-num1*(num2-num4)/(num1-num3)
                    if isinstance(check, int):
                        if check > 0:
                            section = f"+{check}"
                        else:
                            section = check
                    else:
                        sect_frac = num13/common
                        if check > 0:
                            section = f"+{sect_frac*num2-sect_frac*num1*((num2-num4)/(num1-num3))}/{sect_frac}"
                        else:
                            section = f"{sect_frac*num2-sect_frac*num1*((num2-num4)/(num1-num3))}/{sect_frac}"
                    if int(section) == 0:
                        result = f"y={incline}x"
                    else:
                        result = f"y={incline}x{section}"
            case 4:

#メモ
op = operation or random.randit(1, 4)
lev = level or random.randit(1, )


client.run(TOKEN)
