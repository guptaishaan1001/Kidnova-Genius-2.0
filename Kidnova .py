import csv
import json
import math
import os
import random
import textwrap
import time
from datetime import date, timedelta
import tkinter as tk
from tkinter import filedialog, messagebox
from threading import Thread


ACADEMY_CARDS = [
    ('Maths', 'Easy', '10 + 2 = ?', '12', 'Calculate 10 + 2: the answer is 12.'),
    ('Maths', 'Easy', '10 - 9 = ?', '1', 'Calculate 10 - 9: the answer is 1.'),
    ('Maths', 'Easy', '10 * 16 = ?', '160', 'Calculate 10 * 16: the answer is 160.'),
    ('Maths', 'Easy', '10 / 23 = ?', '0.4', 'Calculate 10 / 23: the answer is 0.4.'),
    ('Maths', 'Easy', '10 % 30 = ?', '10', 'Calculate 10 % 30: the answer is 10.'),
    ('Maths', 'Easy', '11 + 37 = ?', '48', 'Calculate 11 + 37: the answer is 48.'),
    ('Maths', 'Easy', '11 - 4 = ?', '7', 'Calculate 11 - 4: the answer is 7.'),
    ('Maths', 'Easy', '11 * 11 = ?', '121', 'Calculate 11 * 11: the answer is 121.'),
    ('Maths', 'Easy', '11 / 18 = ?', '0.6', 'Calculate 11 / 18: the answer is 0.6.'),
    ('Maths', 'Easy', '11 % 25 = ?', '11', 'Calculate 11 % 25: the answer is 11.'),
    ('Maths', 'Easy', '12 + 32 = ?', '44', 'Calculate 12 + 32: the answer is 44.'),
    ('Maths', 'Easy', '12 - 39 = ?', '-27', 'Calculate 12 - 39: the answer is -27.'),
    ('Maths', 'Easy', '12 * 6 = ?', '72', 'Calculate 12 * 6: the answer is 72.'),
    ('Maths', 'Easy', '12 / 13 = ?', '0.9', 'Calculate 12 / 13: the answer is 0.9.'),
    ('Maths', 'Easy', '12 % 20 = ?', '12', 'Calculate 12 % 20: the answer is 12.'),
    ('Maths', 'Easy', '13 + 27 = ?', '40', 'Calculate 13 + 27: the answer is 40.'),
    ('Maths', 'Easy', '13 - 34 = ?', '-21', 'Calculate 13 - 34: the answer is -21.'),
    ('Maths', 'Easy', '13 * 41 = ?', '533', 'Calculate 13 * 41: the answer is 533.'),
    ('Maths', 'Easy', '13 / 8 = ?', '1.6', 'Calculate 13 / 8: the answer is 1.6.'),
    ('Maths', 'Easy', '13 % 15 = ?', '13', 'Calculate 13 % 15: the answer is 13.'),
    ('Maths', 'Easy', '14 + 22 = ?', '36', 'Calculate 14 + 22: the answer is 36.'),
    ('Maths', 'Easy', '14 - 29 = ?', '-15', 'Calculate 14 - 29: the answer is -15.'),
    ('Maths', 'Easy', '14 * 36 = ?', '504', 'Calculate 14 * 36: the answer is 504.'),
    ('Maths', 'Easy', '14 / 3 = ?', '4.7', 'Calculate 14 / 3: the answer is 4.7.'),
    ('Maths', 'Easy', '14 % 10 = ?', '4', 'Calculate 14 % 10: the answer is 4.'),
    ('Maths', 'Easy', '15 + 17 = ?', '32', 'Calculate 15 + 17: the answer is 32.'),
    ('Maths', 'Easy', '15 - 24 = ?', '-9', 'Calculate 15 - 24: the answer is -9.'),
    ('Maths', 'Easy', '15 * 31 = ?', '465', 'Calculate 15 * 31: the answer is 465.'),
    ('Maths', 'Easy', '15 / 38 = ?', '0.4', 'Calculate 15 / 38: the answer is 0.4.'),
    ('Maths', 'Easy', '15 % 5 = ?', '0', 'Calculate 15 % 5: the answer is 0.'),
    ('Maths', 'Easy', '16 + 12 = ?', '28', 'Calculate 16 + 12: the answer is 28.'),
    ('Maths', 'Easy', '16 - 19 = ?', '-3', 'Calculate 16 - 19: the answer is -3.'),
    ('Maths', 'Easy', '16 * 26 = ?', '416', 'Calculate 16 * 26: the answer is 416.'),
    ('Maths', 'Easy', '16 / 33 = ?', '0.5', 'Calculate 16 / 33: the answer is 0.5.'),
    ('Maths', 'Easy', '16 % 40 = ?', '16', 'Calculate 16 % 40: the answer is 16.'),
    ('Maths', 'Easy', '17 + 7 = ?', '24', 'Calculate 17 + 7: the answer is 24.'),
    ('Maths', 'Easy', '17 - 14 = ?', '3', 'Calculate 17 - 14: the answer is 3.'),
    ('Maths', 'Easy', '17 * 21 = ?', '357', 'Calculate 17 * 21: the answer is 357.'),
    ('Maths', 'Easy', '17 / 28 = ?', '0.6', 'Calculate 17 / 28: the answer is 0.6.'),
    ('Maths', 'Easy', '17 % 35 = ?', '17', 'Calculate 17 % 35: the answer is 17.'),
    ('Maths', 'Easy', '18 + 2 = ?', '20', 'Calculate 18 + 2: the answer is 20.'),
    ('Maths', 'Easy', '18 - 9 = ?', '9', 'Calculate 18 - 9: the answer is 9.'),
    ('Maths', 'Easy', '18 * 16 = ?', '288', 'Calculate 18 * 16: the answer is 288.'),
    ('Maths', 'Easy', '18 / 23 = ?', '0.8', 'Calculate 18 / 23: the answer is 0.8.'),
    ('Maths', 'Easy', '18 % 30 = ?', '18', 'Calculate 18 % 30: the answer is 18.'),
    ('Maths', 'Easy', '19 + 37 = ?', '56', 'Calculate 19 + 37: the answer is 56.'),
    ('Maths', 'Easy', '19 - 4 = ?', '15', 'Calculate 19 - 4: the answer is 15.'),
    ('Maths', 'Easy', '19 * 11 = ?', '209', 'Calculate 19 * 11: the answer is 209.'),
    ('Maths', 'Easy', '19 / 18 = ?', '1.1', 'Calculate 19 / 18: the answer is 1.1.'),
    ('Maths', 'Easy', '19 % 25 = ?', '19', 'Calculate 19 % 25: the answer is 19.'),
    ('Maths', 'Easy', '20 + 32 = ?', '52', 'Calculate 20 + 32: the answer is 52.'),
    ('Maths', 'Easy', '20 - 39 = ?', '-19', 'Calculate 20 - 39: the answer is -19.'),
    ('Maths', 'Easy', '20 * 6 = ?', '120', 'Calculate 20 * 6: the answer is 120.'),
    ('Maths', 'Easy', '20 / 13 = ?', '1.5', 'Calculate 20 / 13: the answer is 1.5.'),
    ('Maths', 'Easy', '20 % 20 = ?', '0', 'Calculate 20 % 20: the answer is 0.'),
    ('Maths', 'Easy', '21 + 27 = ?', '48', 'Calculate 21 + 27: the answer is 48.'),
    ('Maths', 'Easy', '21 - 34 = ?', '-13', 'Calculate 21 - 34: the answer is -13.'),
    ('Maths', 'Easy', '21 * 41 = ?', '861', 'Calculate 21 * 41: the answer is 861.'),
    ('Maths', 'Easy', '21 / 8 = ?', '2.6', 'Calculate 21 / 8: the answer is 2.6.'),
    ('Maths', 'Easy', '21 % 15 = ?', '6', 'Calculate 21 % 15: the answer is 6.'),
    ('Maths', 'Easy', '22 + 22 = ?', '44', 'Calculate 22 + 22: the answer is 44.'),
    ('Maths', 'Easy', '22 - 29 = ?', '-7', 'Calculate 22 - 29: the answer is -7.'),
    ('Maths', 'Easy', '22 * 36 = ?', '792', 'Calculate 22 * 36: the answer is 792.'),
    ('Maths', 'Easy', '22 / 3 = ?', '7.3', 'Calculate 22 / 3: the answer is 7.3.'),
    ('Maths', 'Easy', '22 % 10 = ?', '2', 'Calculate 22 % 10: the answer is 2.'),
    ('Maths', 'Easy', '23 + 17 = ?', '40', 'Calculate 23 + 17: the answer is 40.'),
    ('Maths', 'Easy', '23 - 24 = ?', '-1', 'Calculate 23 - 24: the answer is -1.'),
    ('Maths', 'Easy', '23 * 31 = ?', '713', 'Calculate 23 * 31: the answer is 713.'),
    ('Maths', 'Easy', '23 / 38 = ?', '0.6', 'Calculate 23 / 38: the answer is 0.6.'),
    ('Maths', 'Easy', '23 % 5 = ?', '3', 'Calculate 23 % 5: the answer is 3.'),
    ('Maths', 'Easy', '24 + 12 = ?', '36', 'Calculate 24 + 12: the answer is 36.'),
    ('Maths', 'Easy', '24 - 19 = ?', '5', 'Calculate 24 - 19: the answer is 5.'),
    ('Maths', 'Easy', '24 * 26 = ?', '624', 'Calculate 24 * 26: the answer is 624.'),
    ('Maths', 'Easy', '24 / 33 = ?', '0.7', 'Calculate 24 / 33: the answer is 0.7.'),
    ('Maths', 'Easy', '24 % 40 = ?', '24', 'Calculate 24 % 40: the answer is 24.'),
    ('Maths', 'Easy', '25 + 7 = ?', '32', 'Calculate 25 + 7: the answer is 32.'),
    ('Maths', 'Easy', '25 - 14 = ?', '11', 'Calculate 25 - 14: the answer is 11.'),
    ('Maths', 'Easy', '25 * 21 = ?', '525', 'Calculate 25 * 21: the answer is 525.'),
    ('Maths', 'Easy', '25 / 28 = ?', '0.9', 'Calculate 25 / 28: the answer is 0.9.'),
    ('Maths', 'Easy', '25 % 35 = ?', '25', 'Calculate 25 % 35: the answer is 25.'),
    ('Maths', 'Easy', '26 + 2 = ?', '28', 'Calculate 26 + 2: the answer is 28.'),
    ('Maths', 'Easy', '26 - 9 = ?', '17', 'Calculate 26 - 9: the answer is 17.'),
    ('Maths', 'Easy', '26 * 16 = ?', '416', 'Calculate 26 * 16: the answer is 416.'),
    ('Maths', 'Easy', '26 / 23 = ?', '1.1', 'Calculate 26 / 23: the answer is 1.1.'),
    ('Maths', 'Easy', '26 % 30 = ?', '26', 'Calculate 26 % 30: the answer is 26.'),
    ('Maths', 'Easy', '27 + 37 = ?', '64', 'Calculate 27 + 37: the answer is 64.'),
    ('Maths', 'Easy', '27 - 4 = ?', '23', 'Calculate 27 - 4: the answer is 23.'),
    ('Maths', 'Easy', '27 * 11 = ?', '297', 'Calculate 27 * 11: the answer is 297.'),
    ('Maths', 'Easy', '27 / 18 = ?', '1.5', 'Calculate 27 / 18: the answer is 1.5.'),
    ('Maths', 'Easy', '27 % 25 = ?', '2', 'Calculate 27 % 25: the answer is 2.'),
    ('Maths', 'Easy', '28 + 32 = ?', '60', 'Calculate 28 + 32: the answer is 60.'),
    ('Maths', 'Easy', '28 - 39 = ?', '-11', 'Calculate 28 - 39: the answer is -11.'),
    ('Maths', 'Easy', '28 * 6 = ?', '168', 'Calculate 28 * 6: the answer is 168.'),
    ('Maths', 'Easy', '28 / 13 = ?', '2.2', 'Calculate 28 / 13: the answer is 2.2.'),
    ('Maths', 'Easy', '28 % 20 = ?', '8', 'Calculate 28 % 20: the answer is 8.'),
    ('Maths', 'Easy', '29 + 27 = ?', '56', 'Calculate 29 + 27: the answer is 56.'),
    ('Maths', 'Easy', '29 - 34 = ?', '-5', 'Calculate 29 - 34: the answer is -5.'),
    ('Maths', 'Easy', '29 * 41 = ?', '1189', 'Calculate 29 * 41: the answer is 1189.'),
    ('Maths', 'Easy', '29 / 8 = ?', '3.6', 'Calculate 29 / 8: the answer is 3.6.'),
    ('Maths', 'Easy', '29 % 15 = ?', '14', 'Calculate 29 % 15: the answer is 14.'),
    ('Maths', 'Easy', '30 + 22 = ?', '52', 'Calculate 30 + 22: the answer is 52.'),
    ('Maths', 'Easy', '30 - 29 = ?', '1', 'Calculate 30 - 29: the answer is 1.'),
    ('Maths', 'Easy', '30 * 36 = ?', '1080', 'Calculate 30 * 36: the answer is 1080.'),
    ('Maths', 'Easy', '30 / 3 = ?', '10', 'Calculate 30 / 3: the answer is 10.'),
    ('Maths', 'Easy', '30 % 10 = ?', '0', 'Calculate 30 % 10: the answer is 0.'),
    ('Maths', 'Easy', '31 + 17 = ?', '48', 'Calculate 31 + 17: the answer is 48.'),
    ('Maths', 'Easy', '31 - 24 = ?', '7', 'Calculate 31 - 24: the answer is 7.'),
    ('Maths', 'Easy', '31 * 31 = ?', '961', 'Calculate 31 * 31: the answer is 961.'),
    ('Maths', 'Easy', '31 / 38 = ?', '0.8', 'Calculate 31 / 38: the answer is 0.8.'),
    ('Maths', 'Easy', '31 % 5 = ?', '1', 'Calculate 31 % 5: the answer is 1.'),
    ('Maths', 'Easy', '32 + 12 = ?', '44', 'Calculate 32 + 12: the answer is 44.'),
    ('Maths', 'Easy', '32 - 19 = ?', '13', 'Calculate 32 - 19: the answer is 13.'),
    ('Maths', 'Easy', '32 * 26 = ?', '832', 'Calculate 32 * 26: the answer is 832.'),
    ('Maths', 'Easy', '32 / 33 = ?', '1.0', 'Calculate 32 / 33: the answer is 1.0.'),
    ('Maths', 'Easy', '32 % 40 = ?', '32', 'Calculate 32 % 40: the answer is 32.'),
    ('Maths', 'Easy', '33 + 7 = ?', '40', 'Calculate 33 + 7: the answer is 40.'),
    ('Maths', 'Easy', '33 - 14 = ?', '19', 'Calculate 33 - 14: the answer is 19.'),
    ('Maths', 'Easy', '33 * 21 = ?', '693', 'Calculate 33 * 21: the answer is 693.'),
    ('Maths', 'Easy', '33 / 28 = ?', '1.2', 'Calculate 33 / 28: the answer is 1.2.'),
    ('Maths', 'Easy', '33 % 35 = ?', '33', 'Calculate 33 % 35: the answer is 33.'),
    ('Maths', 'Easy', '34 + 2 = ?', '36', 'Calculate 34 + 2: the answer is 36.'),
    ('Maths', 'Easy', '34 - 9 = ?', '25', 'Calculate 34 - 9: the answer is 25.'),
    ('Maths', 'Easy', '34 * 16 = ?', '544', 'Calculate 34 * 16: the answer is 544.'),
    ('Maths', 'Easy', '34 / 23 = ?', '1.5', 'Calculate 34 / 23: the answer is 1.5.'),
    ('Maths', 'Easy', '34 % 30 = ?', '4', 'Calculate 34 % 30: the answer is 4.'),
    ('Maths', 'Easy', '35 + 37 = ?', '72', 'Calculate 35 + 37: the answer is 72.'),
    ('Maths', 'Easy', '35 - 4 = ?', '31', 'Calculate 35 - 4: the answer is 31.'),
    ('Maths', 'Easy', '35 * 11 = ?', '385', 'Calculate 35 * 11: the answer is 385.'),
    ('Maths', 'Easy', '35 / 18 = ?', '1.9', 'Calculate 35 / 18: the answer is 1.9.'),
    ('Maths', 'Easy', '35 % 25 = ?', '10', 'Calculate 35 % 25: the answer is 10.'),
    ('Maths', 'Easy', '36 + 32 = ?', '68', 'Calculate 36 + 32: the answer is 68.'),
    ('Maths', 'Easy', '36 - 39 = ?', '-3', 'Calculate 36 - 39: the answer is -3.'),
    ('Maths', 'Easy', '36 * 6 = ?', '216', 'Calculate 36 * 6: the answer is 216.'),
    ('Maths', 'Easy', '36 / 13 = ?', '2.8', 'Calculate 36 / 13: the answer is 2.8.'),
    ('Maths', 'Easy', '36 % 20 = ?', '16', 'Calculate 36 % 20: the answer is 16.'),
    ('Maths', 'Easy', '37 + 27 = ?', '64', 'Calculate 37 + 27: the answer is 64.'),
    ('Maths', 'Easy', '37 - 34 = ?', '3', 'Calculate 37 - 34: the answer is 3.'),
    ('Maths', 'Easy', '37 * 41 = ?', '1517', 'Calculate 37 * 41: the answer is 1517.'),
    ('Maths', 'Easy', '37 / 8 = ?', '4.6', 'Calculate 37 / 8: the answer is 4.6.'),
    ('Maths', 'Easy', '37 % 15 = ?', '7', 'Calculate 37 % 15: the answer is 7.'),
    ('Maths', 'Easy', '38 + 22 = ?', '60', 'Calculate 38 + 22: the answer is 60.'),
    ('Maths', 'Easy', '38 - 29 = ?', '9', 'Calculate 38 - 29: the answer is 9.'),
    ('Maths', 'Easy', '38 * 36 = ?', '1368', 'Calculate 38 * 36: the answer is 1368.'),
    ('Maths', 'Easy', '38 / 3 = ?', '12.7', 'Calculate 38 / 3: the answer is 12.7.'),
    ('Maths', 'Easy', '38 % 10 = ?', '8', 'Calculate 38 % 10: the answer is 8.'),
    ('Maths', 'Easy', '39 + 17 = ?', '56', 'Calculate 39 + 17: the answer is 56.'),
    ('Maths', 'Easy', '39 - 24 = ?', '15', 'Calculate 39 - 24: the answer is 15.'),
    ('Maths', 'Easy', '39 * 31 = ?', '1209', 'Calculate 39 * 31: the answer is 1209.'),
    ('Maths', 'Easy', '39 / 38 = ?', '1.0', 'Calculate 39 / 38: the answer is 1.0.'),
    ('Maths', 'Easy', '39 % 5 = ?', '4', 'Calculate 39 % 5: the answer is 4.'),
    ('Maths', 'Easy', '40 + 12 = ?', '52', 'Calculate 40 + 12: the answer is 52.'),
    ('Maths', 'Easy', '40 - 19 = ?', '21', 'Calculate 40 - 19: the answer is 21.'),
    ('Maths', 'Easy', '40 * 26 = ?', '1040', 'Calculate 40 * 26: the answer is 1040.'),
    ('Maths', 'Easy', '40 / 33 = ?', '1.2', 'Calculate 40 / 33: the answer is 1.2.'),
    ('Maths', 'Easy', '40 % 40 = ?', '0', 'Calculate 40 % 40: the answer is 0.'),
    ('Maths', 'Easy', '41 + 7 = ?', '48', 'Calculate 41 + 7: the answer is 48.'),
    ('Maths', 'Easy', '41 - 14 = ?', '27', 'Calculate 41 - 14: the answer is 27.'),
    ('Maths', 'Easy', '41 * 21 = ?', '861', 'Calculate 41 * 21: the answer is 861.'),
    ('Maths', 'Easy', '41 / 28 = ?', '1.5', 'Calculate 41 / 28: the answer is 1.5.'),
    ('Maths', 'Easy', '41 % 35 = ?', '6', 'Calculate 41 % 35: the answer is 6.'),
    ('Maths', 'Easy', '42 + 2 = ?', '44', 'Calculate 42 + 2: the answer is 44.'),
    ('Maths', 'Easy', '42 - 9 = ?', '33', 'Calculate 42 - 9: the answer is 33.'),
    ('Maths', 'Easy', '42 * 16 = ?', '672', 'Calculate 42 * 16: the answer is 672.'),
    ('Maths', 'Easy', '42 / 23 = ?', '1.8', 'Calculate 42 / 23: the answer is 1.8.'),
    ('Maths', 'Easy', '42 % 30 = ?', '12', 'Calculate 42 % 30: the answer is 12.'),
    ('Maths', 'Easy', '43 + 37 = ?', '80', 'Calculate 43 + 37: the answer is 80.'),
    ('Maths', 'Easy', '43 - 4 = ?', '39', 'Calculate 43 - 4: the answer is 39.'),
    ('Maths', 'Easy', '43 * 11 = ?', '473', 'Calculate 43 * 11: the answer is 473.'),
    ('Maths', 'Easy', '43 / 18 = ?', '2.4', 'Calculate 43 / 18: the answer is 2.4.'),
    ('Maths', 'Easy', '43 % 25 = ?', '18', 'Calculate 43 % 25: the answer is 18.'),
    ('Maths', 'Easy', '44 + 32 = ?', '76', 'Calculate 44 + 32: the answer is 76.'),
    ('Maths', 'Easy', '44 - 39 = ?', '5', 'Calculate 44 - 39: the answer is 5.'),
    ('Maths', 'Easy', '44 * 6 = ?', '264', 'Calculate 44 * 6: the answer is 264.'),
    ('Maths', 'Easy', '44 / 13 = ?', '3.4', 'Calculate 44 / 13: the answer is 3.4.'),
    ('Maths', 'Easy', '44 % 20 = ?', '4', 'Calculate 44 % 20: the answer is 4.'),
    ('Maths', 'Easy', '45 + 27 = ?', '72', 'Calculate 45 + 27: the answer is 72.'),
    ('Maths', 'Easy', '45 - 34 = ?', '11', 'Calculate 45 - 34: the answer is 11.'),
    ('Maths', 'Easy', '45 * 41 = ?', '1845', 'Calculate 45 * 41: the answer is 1845.'),
    ('Maths', 'Easy', '45 / 8 = ?', '5.6', 'Calculate 45 / 8: the answer is 5.6.'),
    ('Maths', 'Easy', '45 % 15 = ?', '0', 'Calculate 45 % 15: the answer is 0.'),
    ('Maths', 'Medium', '46 + 22 = ?', '68', 'Calculate 46 + 22: the answer is 68.'),
    ('Maths', 'Medium', '46 - 29 = ?', '17', 'Calculate 46 - 29: the answer is 17.'),
    ('Maths', 'Medium', '46 * 36 = ?', '1656', 'Calculate 46 * 36: the answer is 1656.'),
    ('Maths', 'Medium', '46 / 3 = ?', '15.3', 'Calculate 46 / 3: the answer is 15.3.'),
    ('Maths', 'Medium', '46 % 10 = ?', '6', 'Calculate 46 % 10: the answer is 6.'),
    ('Maths', 'Medium', '47 + 17 = ?', '64', 'Calculate 47 + 17: the answer is 64.'),
    ('Maths', 'Medium', '47 - 24 = ?', '23', 'Calculate 47 - 24: the answer is 23.'),
    ('Maths', 'Medium', '47 * 31 = ?', '1457', 'Calculate 47 * 31: the answer is 1457.'),
    ('Maths', 'Medium', '47 / 38 = ?', '1.2', 'Calculate 47 / 38: the answer is 1.2.'),
    ('Maths', 'Medium', '47 % 5 = ?', '2', 'Calculate 47 % 5: the answer is 2.'),
    ('Maths', 'Medium', '48 + 12 = ?', '60', 'Calculate 48 + 12: the answer is 60.'),
    ('Maths', 'Medium', '48 - 19 = ?', '29', 'Calculate 48 - 19: the answer is 29.'),
    ('Maths', 'Medium', '48 * 26 = ?', '1248', 'Calculate 48 * 26: the answer is 1248.'),
    ('Maths', 'Medium', '48 / 33 = ?', '1.5', 'Calculate 48 / 33: the answer is 1.5.'),
    ('Maths', 'Medium', '48 % 40 = ?', '8', 'Calculate 48 % 40: the answer is 8.'),
    ('Maths', 'Medium', '49 + 7 = ?', '56', 'Calculate 49 + 7: the answer is 56.'),
    ('Maths', 'Medium', '49 - 14 = ?', '35', 'Calculate 49 - 14: the answer is 35.'),
    ('Maths', 'Medium', '49 * 21 = ?', '1029', 'Calculate 49 * 21: the answer is 1029.'),
    ('Maths', 'Medium', '49 / 28 = ?', '1.8', 'Calculate 49 / 28: the answer is 1.8.'),
    ('Maths', 'Medium', '49 % 35 = ?', '14', 'Calculate 49 % 35: the answer is 14.'),
    ('Maths', 'Medium', '50 + 2 = ?', '52', 'Calculate 50 + 2: the answer is 52.'),
    ('Maths', 'Medium', '50 - 9 = ?', '41', 'Calculate 50 - 9: the answer is 41.'),
    ('Maths', 'Medium', '50 * 16 = ?', '800', 'Calculate 50 * 16: the answer is 800.'),
    ('Maths', 'Medium', '50 / 23 = ?', '2.2', 'Calculate 50 / 23: the answer is 2.2.'),
    ('Maths', 'Medium', '50 % 30 = ?', '20', 'Calculate 50 % 30: the answer is 20.'),
    ('Maths', 'Medium', '51 + 37 = ?', '88', 'Calculate 51 + 37: the answer is 88.'),
    ('Maths', 'Medium', '51 - 4 = ?', '47', 'Calculate 51 - 4: the answer is 47.'),
    ('Maths', 'Medium', '51 * 11 = ?', '561', 'Calculate 51 * 11: the answer is 561.'),
    ('Maths', 'Medium', '51 / 18 = ?', '2.8', 'Calculate 51 / 18: the answer is 2.8.'),
    ('Maths', 'Medium', '51 % 25 = ?', '1', 'Calculate 51 % 25: the answer is 1.'),
    ('Maths', 'Medium', '52 + 32 = ?', '84', 'Calculate 52 + 32: the answer is 84.'),
    ('Maths', 'Medium', '52 - 39 = ?', '13', 'Calculate 52 - 39: the answer is 13.'),
    ('Maths', 'Medium', '52 * 6 = ?', '312', 'Calculate 52 * 6: the answer is 312.'),
    ('Maths', 'Medium', '52 / 13 = ?', '4', 'Calculate 52 / 13: the answer is 4.'),
    ('Maths', 'Medium', '52 % 20 = ?', '12', 'Calculate 52 % 20: the answer is 12.'),
    ('Maths', 'Medium', '53 + 27 = ?', '80', 'Calculate 53 + 27: the answer is 80.'),
    ('Maths', 'Medium', '53 - 34 = ?', '19', 'Calculate 53 - 34: the answer is 19.'),
    ('Maths', 'Medium', '53 * 41 = ?', '2173', 'Calculate 53 * 41: the answer is 2173.'),
    ('Maths', 'Medium', '53 / 8 = ?', '6.6', 'Calculate 53 / 8: the answer is 6.6.'),
    ('Maths', 'Medium', '53 % 15 = ?', '8', 'Calculate 53 % 15: the answer is 8.'),
    ('Maths', 'Medium', '54 + 22 = ?', '76', 'Calculate 54 + 22: the answer is 76.'),
    ('Maths', 'Medium', '54 - 29 = ?', '25', 'Calculate 54 - 29: the answer is 25.'),
    ('Maths', 'Medium', '54 * 36 = ?', '1944', 'Calculate 54 * 36: the answer is 1944.'),
    ('Maths', 'Medium', '54 / 3 = ?', '18', 'Calculate 54 / 3: the answer is 18.'),
    ('Maths', 'Medium', '54 % 10 = ?', '4', 'Calculate 54 % 10: the answer is 4.'),
    ('Maths', 'Medium', '55 + 17 = ?', '72', 'Calculate 55 + 17: the answer is 72.'),
    ('Maths', 'Medium', '55 - 24 = ?', '31', 'Calculate 55 - 24: the answer is 31.'),
    ('Maths', 'Medium', '55 * 31 = ?', '1705', 'Calculate 55 * 31: the answer is 1705.'),
    ('Maths', 'Medium', '55 / 38 = ?', '1.4', 'Calculate 55 / 38: the answer is 1.4.'),
    ('Maths', 'Medium', '55 % 5 = ?', '0', 'Calculate 55 % 5: the answer is 0.'),
    ('Maths', 'Medium', '56 + 12 = ?', '68', 'Calculate 56 + 12: the answer is 68.'),
    ('Maths', 'Medium', '56 - 19 = ?', '37', 'Calculate 56 - 19: the answer is 37.'),
    ('Maths', 'Medium', '56 * 26 = ?', '1456', 'Calculate 56 * 26: the answer is 1456.'),
    ('Maths', 'Medium', '56 / 33 = ?', '1.7', 'Calculate 56 / 33: the answer is 1.7.'),
    ('Maths', 'Medium', '56 % 40 = ?', '16', 'Calculate 56 % 40: the answer is 16.'),
    ('Maths', 'Medium', '57 + 7 = ?', '64', 'Calculate 57 + 7: the answer is 64.'),
    ('Maths', 'Medium', '57 - 14 = ?', '43', 'Calculate 57 - 14: the answer is 43.'),
    ('Maths', 'Medium', '57 * 21 = ?', '1197', 'Calculate 57 * 21: the answer is 1197.'),
    ('Maths', 'Medium', '57 / 28 = ?', '2.0', 'Calculate 57 / 28: the answer is 2.0.'),
    ('Maths', 'Medium', '57 % 35 = ?', '22', 'Calculate 57 % 35: the answer is 22.'),
    ('Maths', 'Medium', '58 + 2 = ?', '60', 'Calculate 58 + 2: the answer is 60.'),
    ('Maths', 'Medium', '58 - 9 = ?', '49', 'Calculate 58 - 9: the answer is 49.'),
    ('Maths', 'Medium', '58 * 16 = ?', '928', 'Calculate 58 * 16: the answer is 928.'),
    ('Maths', 'Medium', '58 / 23 = ?', '2.5', 'Calculate 58 / 23: the answer is 2.5.'),
    ('Maths', 'Medium', '58 % 30 = ?', '28', 'Calculate 58 % 30: the answer is 28.'),
    ('Maths', 'Medium', '59 + 37 = ?', '96', 'Calculate 59 + 37: the answer is 96.'),
    ('Maths', 'Medium', '59 - 4 = ?', '55', 'Calculate 59 - 4: the answer is 55.'),
    ('Maths', 'Medium', '59 * 11 = ?', '649', 'Calculate 59 * 11: the answer is 649.'),
    ('Maths', 'Medium', '59 / 18 = ?', '3.3', 'Calculate 59 / 18: the answer is 3.3.'),
    ('Maths', 'Medium', '59 % 25 = ?', '9', 'Calculate 59 % 25: the answer is 9.'),
    ('Maths', 'Medium', '60 + 32 = ?', '92', 'Calculate 60 + 32: the answer is 92.'),
    ('Maths', 'Medium', '60 - 39 = ?', '21', 'Calculate 60 - 39: the answer is 21.'),
    ('Maths', 'Medium', '60 * 6 = ?', '360', 'Calculate 60 * 6: the answer is 360.'),
    ('Maths', 'Medium', '60 / 13 = ?', '4.6', 'Calculate 60 / 13: the answer is 4.6.'),
    ('Maths', 'Medium', '60 % 20 = ?', '0', 'Calculate 60 % 20: the answer is 0.'),
    ('Maths', 'Medium', '61 + 27 = ?', '88', 'Calculate 61 + 27: the answer is 88.'),
    ('Maths', 'Medium', '61 - 34 = ?', '27', 'Calculate 61 - 34: the answer is 27.'),
    ('Maths', 'Medium', '61 * 41 = ?', '2501', 'Calculate 61 * 41: the answer is 2501.'),
    ('Maths', 'Medium', '61 / 8 = ?', '7.6', 'Calculate 61 / 8: the answer is 7.6.'),
    ('Maths', 'Medium', '61 % 15 = ?', '1', 'Calculate 61 % 15: the answer is 1.'),
    ('Maths', 'Medium', '62 + 22 = ?', '84', 'Calculate 62 + 22: the answer is 84.'),
    ('Maths', 'Medium', '62 - 29 = ?', '33', 'Calculate 62 - 29: the answer is 33.'),
    ('Maths', 'Medium', '62 * 36 = ?', '2232', 'Calculate 62 * 36: the answer is 2232.'),
    ('Maths', 'Medium', '62 / 3 = ?', '20.7', 'Calculate 62 / 3: the answer is 20.7.'),
    ('Maths', 'Medium', '62 % 10 = ?', '2', 'Calculate 62 % 10: the answer is 2.'),
    ('Maths', 'Medium', '63 + 17 = ?', '80', 'Calculate 63 + 17: the answer is 80.'),
    ('Maths', 'Medium', '63 - 24 = ?', '39', 'Calculate 63 - 24: the answer is 39.'),
    ('Maths', 'Medium', '63 * 31 = ?', '1953', 'Calculate 63 * 31: the answer is 1953.'),
    ('Maths', 'Medium', '63 / 38 = ?', '1.7', 'Calculate 63 / 38: the answer is 1.7.'),
    ('Maths', 'Medium', '63 % 5 = ?', '3', 'Calculate 63 % 5: the answer is 3.'),
    ('Maths', 'Medium', '64 + 12 = ?', '76', 'Calculate 64 + 12: the answer is 76.'),
    ('Maths', 'Medium', '64 - 19 = ?', '45', 'Calculate 64 - 19: the answer is 45.'),
    ('Maths', 'Medium', '64 * 26 = ?', '1664', 'Calculate 64 * 26: the answer is 1664.'),
    ('Maths', 'Medium', '64 / 33 = ?', '1.9', 'Calculate 64 / 33: the answer is 1.9.'),
    ('Maths', 'Medium', '64 % 40 = ?', '24', 'Calculate 64 % 40: the answer is 24.'),
    ('Maths', 'Medium', '65 + 7 = ?', '72', 'Calculate 65 + 7: the answer is 72.'),
    ('Maths', 'Medium', '65 - 14 = ?', '51', 'Calculate 65 - 14: the answer is 51.'),
    ('Maths', 'Medium', '65 * 21 = ?', '1365', 'Calculate 65 * 21: the answer is 1365.'),
    ('Maths', 'Medium', '65 / 28 = ?', '2.3', 'Calculate 65 / 28: the answer is 2.3.'),
    ('Maths', 'Medium', '65 % 35 = ?', '30', 'Calculate 65 % 35: the answer is 30.'),
    ('Maths', 'Medium', '66 + 2 = ?', '68', 'Calculate 66 + 2: the answer is 68.'),
    ('Maths', 'Medium', '66 - 9 = ?', '57', 'Calculate 66 - 9: the answer is 57.'),
    ('Maths', 'Medium', '66 * 16 = ?', '1056', 'Calculate 66 * 16: the answer is 1056.'),
    ('Maths', 'Medium', '66 / 23 = ?', '2.9', 'Calculate 66 / 23: the answer is 2.9.'),
    ('Maths', 'Medium', '66 % 30 = ?', '6', 'Calculate 66 % 30: the answer is 6.'),
    ('Maths', 'Medium', '67 + 37 = ?', '104', 'Calculate 67 + 37: the answer is 104.'),
    ('Maths', 'Medium', '67 - 4 = ?', '63', 'Calculate 67 - 4: the answer is 63.'),
    ('Maths', 'Medium', '67 * 11 = ?', '737', 'Calculate 67 * 11: the answer is 737.'),
    ('Maths', 'Medium', '67 / 18 = ?', '3.7', 'Calculate 67 / 18: the answer is 3.7.'),
    ('Maths', 'Medium', '67 % 25 = ?', '17', 'Calculate 67 % 25: the answer is 17.'),
    ('Maths', 'Medium', '68 + 32 = ?', '100', 'Calculate 68 + 32: the answer is 100.'),
    ('Maths', 'Medium', '68 - 39 = ?', '29', 'Calculate 68 - 39: the answer is 29.'),
    ('Maths', 'Medium', '68 * 6 = ?', '408', 'Calculate 68 * 6: the answer is 408.'),
    ('Maths', 'Medium', '68 / 13 = ?', '5.2', 'Calculate 68 / 13: the answer is 5.2.'),
    ('Maths', 'Medium', '68 % 20 = ?', '8', 'Calculate 68 % 20: the answer is 8.'),
    ('Maths', 'Medium', '69 + 27 = ?', '96', 'Calculate 69 + 27: the answer is 96.'),
    ('Maths', 'Medium', '69 - 34 = ?', '35', 'Calculate 69 - 34: the answer is 35.'),
    ('Maths', 'Medium', '69 * 41 = ?', '2829', 'Calculate 69 * 41: the answer is 2829.'),
    ('Maths', 'Medium', '69 / 8 = ?', '8.6', 'Calculate 69 / 8: the answer is 8.6.'),
    ('Maths', 'Medium', '69 % 15 = ?', '9', 'Calculate 69 % 15: the answer is 9.'),
    ('Maths', 'Medium', '70 + 22 = ?', '92', 'Calculate 70 + 22: the answer is 92.'),
    ('Maths', 'Medium', '70 - 29 = ?', '41', 'Calculate 70 - 29: the answer is 41.'),
    ('Maths', 'Medium', '70 * 36 = ?', '2520', 'Calculate 70 * 36: the answer is 2520.'),
    ('Maths', 'Medium', '70 / 3 = ?', '23.3', 'Calculate 70 / 3: the answer is 23.3.'),
    ('Maths', 'Medium', '70 % 10 = ?', '0', 'Calculate 70 % 10: the answer is 0.'),
    ('Maths', 'Medium', '71 + 17 = ?', '88', 'Calculate 71 + 17: the answer is 88.'),
    ('Maths', 'Medium', '71 - 24 = ?', '47', 'Calculate 71 - 24: the answer is 47.'),
    ('Maths', 'Medium', '71 * 31 = ?', '2201', 'Calculate 71 * 31: the answer is 2201.'),
    ('Maths', 'Medium', '71 / 38 = ?', '1.9', 'Calculate 71 / 38: the answer is 1.9.'),
    ('Maths', 'Medium', '71 % 5 = ?', '1', 'Calculate 71 % 5: the answer is 1.'),
    ('Maths', 'Medium', '72 + 12 = ?', '84', 'Calculate 72 + 12: the answer is 84.'),
    ('Maths', 'Medium', '72 - 19 = ?', '53', 'Calculate 72 - 19: the answer is 53.'),
    ('Maths', 'Medium', '72 * 26 = ?', '1872', 'Calculate 72 * 26: the answer is 1872.'),
    ('Maths', 'Medium', '72 / 33 = ?', '2.2', 'Calculate 72 / 33: the answer is 2.2.'),
    ('Maths', 'Medium', '72 % 40 = ?', '32', 'Calculate 72 % 40: the answer is 32.'),
    ('Maths', 'Medium', '73 + 7 = ?', '80', 'Calculate 73 + 7: the answer is 80.'),
    ('Maths', 'Medium', '73 - 14 = ?', '59', 'Calculate 73 - 14: the answer is 59.'),
    ('Maths', 'Medium', '73 * 21 = ?', '1533', 'Calculate 73 * 21: the answer is 1533.'),
    ('Maths', 'Medium', '73 / 28 = ?', '2.6', 'Calculate 73 / 28: the answer is 2.6.'),
    ('Maths', 'Medium', '73 % 35 = ?', '3', 'Calculate 73 % 35: the answer is 3.'),
    ('Maths', 'Medium', '74 + 2 = ?', '76', 'Calculate 74 + 2: the answer is 76.'),
    ('Maths', 'Medium', '74 - 9 = ?', '65', 'Calculate 74 - 9: the answer is 65.'),
    ('Maths', 'Medium', '74 * 16 = ?', '1184', 'Calculate 74 * 16: the answer is 1184.'),
    ('Maths', 'Medium', '74 / 23 = ?', '3.2', 'Calculate 74 / 23: the answer is 3.2.'),
    ('Maths', 'Medium', '74 % 30 = ?', '14', 'Calculate 74 % 30: the answer is 14.'),
    ('Maths', 'Medium', '75 + 37 = ?', '112', 'Calculate 75 + 37: the answer is 112.'),
    ('Maths', 'Medium', '75 - 4 = ?', '71', 'Calculate 75 - 4: the answer is 71.'),
    ('Maths', 'Medium', '75 * 11 = ?', '825', 'Calculate 75 * 11: the answer is 825.'),
    ('Maths', 'Medium', '75 / 18 = ?', '4.2', 'Calculate 75 / 18: the answer is 4.2.'),
    ('Maths', 'Medium', '75 % 25 = ?', '0', 'Calculate 75 % 25: the answer is 0.'),
    ('Maths', 'Medium', '76 + 32 = ?', '108', 'Calculate 76 + 32: the answer is 108.'),
    ('Maths', 'Medium', '76 - 39 = ?', '37', 'Calculate 76 - 39: the answer is 37.'),
    ('Maths', 'Medium', '76 * 6 = ?', '456', 'Calculate 76 * 6: the answer is 456.'),
    ('Maths', 'Medium', '76 / 13 = ?', '5.8', 'Calculate 76 / 13: the answer is 5.8.'),
    ('Maths', 'Medium', '76 % 20 = ?', '16', 'Calculate 76 % 20: the answer is 16.'),
    ('Maths', 'Medium', '77 + 27 = ?', '104', 'Calculate 77 + 27: the answer is 104.'),
    ('Maths', 'Medium', '77 - 34 = ?', '43', 'Calculate 77 - 34: the answer is 43.'),
    ('Maths', 'Medium', '77 * 41 = ?', '3157', 'Calculate 77 * 41: the answer is 3157.'),
    ('Maths', 'Medium', '77 / 8 = ?', '9.6', 'Calculate 77 / 8: the answer is 9.6.'),
    ('Maths', 'Medium', '77 % 15 = ?', '2', 'Calculate 77 % 15: the answer is 2.'),
    ('Maths', 'Medium', '78 + 22 = ?', '100', 'Calculate 78 + 22: the answer is 100.'),
    ('Maths', 'Medium', '78 - 29 = ?', '49', 'Calculate 78 - 29: the answer is 49.'),
    ('Maths', 'Medium', '78 * 36 = ?', '2808', 'Calculate 78 * 36: the answer is 2808.'),
    ('Maths', 'Medium', '78 / 3 = ?', '26', 'Calculate 78 / 3: the answer is 26.'),
    ('Maths', 'Medium', '78 % 10 = ?', '8', 'Calculate 78 % 10: the answer is 8.'),
    ('Maths', 'Medium', '79 + 17 = ?', '96', 'Calculate 79 + 17: the answer is 96.'),
    ('Maths', 'Medium', '79 - 24 = ?', '55', 'Calculate 79 - 24: the answer is 55.'),
    ('Maths', 'Medium', '79 * 31 = ?', '2449', 'Calculate 79 * 31: the answer is 2449.'),
    ('Maths', 'Medium', '79 / 38 = ?', '2.1', 'Calculate 79 / 38: the answer is 2.1.'),
    ('Maths', 'Medium', '79 % 5 = ?', '4', 'Calculate 79 % 5: the answer is 4.'),
    ('Maths', 'Medium', '80 + 12 = ?', '92', 'Calculate 80 + 12: the answer is 92.'),
    ('Maths', 'Medium', '80 - 19 = ?', '61', 'Calculate 80 - 19: the answer is 61.'),
    ('Maths', 'Medium', '80 * 26 = ?', '2080', 'Calculate 80 * 26: the answer is 2080.'),
    ('Maths', 'Medium', '80 / 33 = ?', '2.4', 'Calculate 80 / 33: the answer is 2.4.'),
    ('Maths', 'Medium', '80 % 40 = ?', '0', 'Calculate 80 % 40: the answer is 0.'),
    ('Maths', 'Medium', '81 + 7 = ?', '88', 'Calculate 81 + 7: the answer is 88.'),
    ('Maths', 'Medium', '81 - 14 = ?', '67', 'Calculate 81 - 14: the answer is 67.'),
    ('Maths', 'Medium', '81 * 21 = ?', '1701', 'Calculate 81 * 21: the answer is 1701.'),
    ('Maths', 'Medium', '81 / 28 = ?', '2.9', 'Calculate 81 / 28: the answer is 2.9.'),
    ('Maths', 'Medium', '81 % 35 = ?', '11', 'Calculate 81 % 35: the answer is 11.'),
    ('Maths', 'Medium', '82 + 2 = ?', '84', 'Calculate 82 + 2: the answer is 84.'),
    ('Maths', 'Medium', '82 - 9 = ?', '73', 'Calculate 82 - 9: the answer is 73.'),
    ('Maths', 'Medium', '82 * 16 = ?', '1312', 'Calculate 82 * 16: the answer is 1312.'),
    ('Maths', 'Medium', '82 / 23 = ?', '3.6', 'Calculate 82 / 23: the answer is 3.6.'),
    ('Maths', 'Medium', '82 % 30 = ?', '22', 'Calculate 82 % 30: the answer is 22.'),
    ('Maths', 'Medium', '83 + 37 = ?', '120', 'Calculate 83 + 37: the answer is 120.'),
    ('Maths', 'Medium', '83 - 4 = ?', '79', 'Calculate 83 - 4: the answer is 79.'),
    ('Maths', 'Medium', '83 * 11 = ?', '913', 'Calculate 83 * 11: the answer is 913.'),
    ('Maths', 'Medium', '83 / 18 = ?', '4.6', 'Calculate 83 / 18: the answer is 4.6.'),
    ('Maths', 'Medium', '83 % 25 = ?', '8', 'Calculate 83 % 25: the answer is 8.'),
    ('Maths', 'Medium', '84 + 32 = ?', '116', 'Calculate 84 + 32: the answer is 116.'),
    ('Maths', 'Medium', '84 - 39 = ?', '45', 'Calculate 84 - 39: the answer is 45.'),
    ('Maths', 'Medium', '84 * 6 = ?', '504', 'Calculate 84 * 6: the answer is 504.'),
    ('Maths', 'Medium', '84 / 13 = ?', '6.5', 'Calculate 84 / 13: the answer is 6.5.'),
    ('Maths', 'Medium', '84 % 20 = ?', '4', 'Calculate 84 % 20: the answer is 4.'),
    ('Maths', 'Medium', '85 + 27 = ?', '112', 'Calculate 85 + 27: the answer is 112.'),
    ('Maths', 'Medium', '85 - 34 = ?', '51', 'Calculate 85 - 34: the answer is 51.'),
    ('Maths', 'Medium', '85 * 41 = ?', '3485', 'Calculate 85 * 41: the answer is 3485.'),
    ('Maths', 'Medium', '85 / 8 = ?', '10.6', 'Calculate 85 / 8: the answer is 10.6.'),
    ('Maths', 'Medium', '85 % 15 = ?', '10', 'Calculate 85 % 15: the answer is 10.'),
    ('Maths', 'Medium', '86 + 22 = ?', '108', 'Calculate 86 + 22: the answer is 108.'),
    ('Maths', 'Medium', '86 - 29 = ?', '57', 'Calculate 86 - 29: the answer is 57.'),
    ('Maths', 'Medium', '86 * 36 = ?', '3096', 'Calculate 86 * 36: the answer is 3096.'),
    ('Maths', 'Medium', '86 / 3 = ?', '28.7', 'Calculate 86 / 3: the answer is 28.7.'),
    ('Maths', 'Medium', '86 % 10 = ?', '6', 'Calculate 86 % 10: the answer is 6.'),
    ('Maths', 'Medium', '87 + 17 = ?', '104', 'Calculate 87 + 17: the answer is 104.'),
    ('Maths', 'Medium', '87 - 24 = ?', '63', 'Calculate 87 - 24: the answer is 63.'),
    ('Maths', 'Medium', '87 * 31 = ?', '2697', 'Calculate 87 * 31: the answer is 2697.'),
    ('Maths', 'Medium', '87 / 38 = ?', '2.3', 'Calculate 87 / 38: the answer is 2.3.'),
    ('Maths', 'Medium', '87 % 5 = ?', '2', 'Calculate 87 % 5: the answer is 2.'),
    ('Maths', 'Medium', '88 + 12 = ?', '100', 'Calculate 88 + 12: the answer is 100.'),
    ('Maths', 'Medium', '88 - 19 = ?', '69', 'Calculate 88 - 19: the answer is 69.'),
    ('Maths', 'Medium', '88 * 26 = ?', '2288', 'Calculate 88 * 26: the answer is 2288.'),
    ('Maths', 'Medium', '88 / 33 = ?', '2.7', 'Calculate 88 / 33: the answer is 2.7.'),
    ('Maths', 'Medium', '88 % 40 = ?', '8', 'Calculate 88 % 40: the answer is 8.'),
    ('Maths', 'Medium', '89 + 7 = ?', '96', 'Calculate 89 + 7: the answer is 96.'),
    ('Maths', 'Medium', '89 - 14 = ?', '75', 'Calculate 89 - 14: the answer is 75.'),
    ('Maths', 'Medium', '89 * 21 = ?', '1869', 'Calculate 89 * 21: the answer is 1869.'),
    ('Maths', 'Medium', '89 / 28 = ?', '3.2', 'Calculate 89 / 28: the answer is 3.2.'),
    ('Maths', 'Medium', '89 % 35 = ?', '19', 'Calculate 89 % 35: the answer is 19.'),
    ('Maths', 'Hard', '90 + 2 = ?', '92', 'Calculate 90 + 2: the answer is 92.'),
    ('Maths', 'Hard', '90 - 9 = ?', '81', 'Calculate 90 - 9: the answer is 81.'),
    ('Maths', 'Hard', '90 * 16 = ?', '1440', 'Calculate 90 * 16: the answer is 1440.'),
    ('Maths', 'Hard', '90 / 23 = ?', '3.9', 'Calculate 90 / 23: the answer is 3.9.'),
    ('Maths', 'Hard', '90 % 30 = ?', '0', 'Calculate 90 % 30: the answer is 0.'),
    ('Maths', 'Hard', '91 + 37 = ?', '128', 'Calculate 91 + 37: the answer is 128.'),
    ('Maths', 'Hard', '91 - 4 = ?', '87', 'Calculate 91 - 4: the answer is 87.'),
    ('Maths', 'Hard', '91 * 11 = ?', '1001', 'Calculate 91 * 11: the answer is 1001.'),
    ('Maths', 'Hard', '91 / 18 = ?', '5.1', 'Calculate 91 / 18: the answer is 5.1.'),
    ('Maths', 'Hard', '91 % 25 = ?', '16', 'Calculate 91 % 25: the answer is 16.'),
    ('Maths', 'Hard', '92 + 32 = ?', '124', 'Calculate 92 + 32: the answer is 124.'),
    ('Maths', 'Hard', '92 - 39 = ?', '53', 'Calculate 92 - 39: the answer is 53.'),
    ('Maths', 'Hard', '92 * 6 = ?', '552', 'Calculate 92 * 6: the answer is 552.'),
    ('Maths', 'Hard', '92 / 13 = ?', '7.1', 'Calculate 92 / 13: the answer is 7.1.'),
    ('Maths', 'Hard', '92 % 20 = ?', '12', 'Calculate 92 % 20: the answer is 12.'),
    ('Maths', 'Hard', '93 + 27 = ?', '120', 'Calculate 93 + 27: the answer is 120.'),
    ('Maths', 'Hard', '93 - 34 = ?', '59', 'Calculate 93 - 34: the answer is 59.'),
    ('Maths', 'Hard', '93 * 41 = ?', '3813', 'Calculate 93 * 41: the answer is 3813.'),
    ('Maths', 'Hard', '93 / 8 = ?', '11.6', 'Calculate 93 / 8: the answer is 11.6.'),
    ('Maths', 'Hard', '93 % 15 = ?', '3', 'Calculate 93 % 15: the answer is 3.'),
    ('Maths', 'Hard', '94 + 22 = ?', '116', 'Calculate 94 + 22: the answer is 116.'),
    ('Maths', 'Hard', '94 - 29 = ?', '65', 'Calculate 94 - 29: the answer is 65.'),
    ('Maths', 'Hard', '94 * 36 = ?', '3384', 'Calculate 94 * 36: the answer is 3384.'),
    ('Maths', 'Hard', '94 / 3 = ?', '31.3', 'Calculate 94 / 3: the answer is 31.3.'),
    ('Maths', 'Hard', '94 % 10 = ?', '4', 'Calculate 94 % 10: the answer is 4.'),
    ('Maths', 'Hard', '95 + 17 = ?', '112', 'Calculate 95 + 17: the answer is 112.'),
    ('Maths', 'Hard', '95 - 24 = ?', '71', 'Calculate 95 - 24: the answer is 71.'),
    ('Maths', 'Hard', '95 * 31 = ?', '2945', 'Calculate 95 * 31: the answer is 2945.'),
    ('Maths', 'Hard', '95 / 38 = ?', '2.5', 'Calculate 95 / 38: the answer is 2.5.'),
    ('Maths', 'Hard', '95 % 5 = ?', '0', 'Calculate 95 % 5: the answer is 0.'),
    ('Maths', 'Hard', '96 + 12 = ?', '108', 'Calculate 96 + 12: the answer is 108.'),
    ('Maths', 'Hard', '96 - 19 = ?', '77', 'Calculate 96 - 19: the answer is 77.'),
    ('Maths', 'Hard', '96 * 26 = ?', '2496', 'Calculate 96 * 26: the answer is 2496.'),
    ('Maths', 'Hard', '96 / 33 = ?', '2.9', 'Calculate 96 / 33: the answer is 2.9.'),
    ('Maths', 'Hard', '96 % 40 = ?', '16', 'Calculate 96 % 40: the answer is 16.'),
    ('Maths', 'Hard', '97 + 7 = ?', '104', 'Calculate 97 + 7: the answer is 104.'),
    ('Maths', 'Hard', '97 - 14 = ?', '83', 'Calculate 97 - 14: the answer is 83.'),
    ('Maths', 'Hard', '97 * 21 = ?', '2037', 'Calculate 97 * 21: the answer is 2037.'),
    ('Maths', 'Hard', '97 / 28 = ?', '3.5', 'Calculate 97 / 28: the answer is 3.5.'),
    ('Maths', 'Hard', '97 % 35 = ?', '27', 'Calculate 97 % 35: the answer is 27.'),
    ('Maths', 'Hard', '98 + 2 = ?', '100', 'Calculate 98 + 2: the answer is 100.'),
    ('Maths', 'Hard', '98 - 9 = ?', '89', 'Calculate 98 - 9: the answer is 89.'),
    ('Maths', 'Hard', '98 * 16 = ?', '1568', 'Calculate 98 * 16: the answer is 1568.'),
    ('Maths', 'Hard', '98 / 23 = ?', '4.3', 'Calculate 98 / 23: the answer is 4.3.'),
    ('Maths', 'Hard', '98 % 30 = ?', '8', 'Calculate 98 % 30: the answer is 8.'),
    ('Maths', 'Hard', '99 + 37 = ?', '136', 'Calculate 99 + 37: the answer is 136.'),
    ('Maths', 'Hard', '99 - 4 = ?', '95', 'Calculate 99 - 4: the answer is 95.'),
    ('Maths', 'Hard', '99 * 11 = ?', '1089', 'Calculate 99 * 11: the answer is 1089.'),
    ('Maths', 'Hard', '99 / 18 = ?', '5.5', 'Calculate 99 / 18: the answer is 5.5.'),
    ('Maths', 'Hard', '99 % 25 = ?', '24', 'Calculate 99 % 25: the answer is 24.'),
    ('Maths', 'Hard', '100 + 32 = ?', '132', 'Calculate 100 + 32: the answer is 132.'),
    ('Maths', 'Hard', '100 - 39 = ?', '61', 'Calculate 100 - 39: the answer is 61.'),
    ('Maths', 'Hard', '100 * 6 = ?', '600', 'Calculate 100 * 6: the answer is 600.'),
    ('Maths', 'Hard', '100 / 13 = ?', '7.7', 'Calculate 100 / 13: the answer is 7.7.'),
    ('Maths', 'Hard', '100 % 20 = ?', '0', 'Calculate 100 % 20: the answer is 0.'),
    ('Maths', 'Hard', '101 + 27 = ?', '128', 'Calculate 101 + 27: the answer is 128.'),
    ('Maths', 'Hard', '101 - 34 = ?', '67', 'Calculate 101 - 34: the answer is 67.'),
    ('Maths', 'Hard', '101 * 41 = ?', '4141', 'Calculate 101 * 41: the answer is 4141.'),
    ('Maths', 'Hard', '101 / 8 = ?', '12.6', 'Calculate 101 / 8: the answer is 12.6.'),
    ('Maths', 'Hard', '101 % 15 = ?', '11', 'Calculate 101 % 15: the answer is 11.'),
    ('Maths', 'Hard', '102 + 22 = ?', '124', 'Calculate 102 + 22: the answer is 124.'),
    ('Maths', 'Hard', '102 - 29 = ?', '73', 'Calculate 102 - 29: the answer is 73.'),
    ('Maths', 'Hard', '102 * 36 = ?', '3672', 'Calculate 102 * 36: the answer is 3672.'),
    ('Maths', 'Hard', '102 / 3 = ?', '34', 'Calculate 102 / 3: the answer is 34.'),
    ('Maths', 'Hard', '102 % 10 = ?', '2', 'Calculate 102 % 10: the answer is 2.'),
    ('Maths', 'Hard', '103 + 17 = ?', '120', 'Calculate 103 + 17: the answer is 120.'),
    ('Maths', 'Hard', '103 - 24 = ?', '79', 'Calculate 103 - 24: the answer is 79.'),
    ('Maths', 'Hard', '103 * 31 = ?', '3193', 'Calculate 103 * 31: the answer is 3193.'),
    ('Maths', 'Hard', '103 / 38 = ?', '2.7', 'Calculate 103 / 38: the answer is 2.7.'),
    ('Maths', 'Hard', '103 % 5 = ?', '3', 'Calculate 103 % 5: the answer is 3.'),
    ('Maths', 'Hard', '104 + 12 = ?', '116', 'Calculate 104 + 12: the answer is 116.'),
    ('Maths', 'Hard', '104 - 19 = ?', '85', 'Calculate 104 - 19: the answer is 85.'),
    ('Maths', 'Hard', '104 * 26 = ?', '2704', 'Calculate 104 * 26: the answer is 2704.'),
    ('Maths', 'Hard', '104 / 33 = ?', '3.2', 'Calculate 104 / 33: the answer is 3.2.'),
    ('Maths', 'Hard', '104 % 40 = ?', '24', 'Calculate 104 % 40: the answer is 24.'),
    ('Maths', 'Hard', '105 + 7 = ?', '112', 'Calculate 105 + 7: the answer is 112.'),
    ('Maths', 'Hard', '105 - 14 = ?', '91', 'Calculate 105 - 14: the answer is 91.'),
    ('Maths', 'Hard', '105 * 21 = ?', '2205', 'Calculate 105 * 21: the answer is 2205.'),
    ('Maths', 'Hard', '105 / 28 = ?', '3.8', 'Calculate 105 / 28: the answer is 3.8.'),
    ('Maths', 'Hard', '105 % 35 = ?', '0', 'Calculate 105 % 35: the answer is 0.'),
    ('Maths', 'Hard', '106 + 2 = ?', '108', 'Calculate 106 + 2: the answer is 108.'),
    ('Maths', 'Hard', '106 - 9 = ?', '97', 'Calculate 106 - 9: the answer is 97.'),
    ('Maths', 'Hard', '106 * 16 = ?', '1696', 'Calculate 106 * 16: the answer is 1696.'),
    ('Maths', 'Hard', '106 / 23 = ?', '4.6', 'Calculate 106 / 23: the answer is 4.6.'),
    ('Maths', 'Hard', '106 % 30 = ?', '16', 'Calculate 106 % 30: the answer is 16.'),
    ('Maths', 'Hard', '107 + 37 = ?', '144', 'Calculate 107 + 37: the answer is 144.'),
    ('Maths', 'Hard', '107 - 4 = ?', '103', 'Calculate 107 - 4: the answer is 103.'),
    ('Maths', 'Hard', '107 * 11 = ?', '1177', 'Calculate 107 * 11: the answer is 1177.'),
    ('Maths', 'Hard', '107 / 18 = ?', '5.9', 'Calculate 107 / 18: the answer is 5.9.'),
    ('Maths', 'Hard', '107 % 25 = ?', '7', 'Calculate 107 % 25: the answer is 7.'),
    ('Maths', 'Hard', '108 + 32 = ?', '140', 'Calculate 108 + 32: the answer is 140.'),
    ('Maths', 'Hard', '108 - 39 = ?', '69', 'Calculate 108 - 39: the answer is 69.'),
    ('Maths', 'Hard', '108 * 6 = ?', '648', 'Calculate 108 * 6: the answer is 648.'),
    ('Maths', 'Hard', '108 / 13 = ?', '8.3', 'Calculate 108 / 13: the answer is 8.3.'),
    ('Maths', 'Hard', '108 % 20 = ?', '8', 'Calculate 108 % 20: the answer is 8.'),
    ('Maths', 'Hard', '109 + 27 = ?', '136', 'Calculate 109 + 27: the answer is 136.'),
    ('Maths', 'Hard', '109 - 34 = ?', '75', 'Calculate 109 - 34: the answer is 75.'),
    ('Maths', 'Hard', '109 * 41 = ?', '4469', 'Calculate 109 * 41: the answer is 4469.'),
    ('Maths', 'Hard', '109 / 8 = ?', '13.6', 'Calculate 109 / 8: the answer is 13.6.'),
    ('Maths', 'Hard', '109 % 15 = ?', '4', 'Calculate 109 % 15: the answer is 4.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Easy', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Easy', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Easy', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Easy', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Easy', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Easy', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Easy', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Easy', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Easy', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Easy', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Science', 'Medium', 'What organ pumps blood?', 'Heart', 'The heart pumps blood around the body.'),
    ('Science', 'Medium', 'What planet is known as the Red Planet?', 'Mars', 'Mars appears red because of iron-rich dust.'),
    ('Science', 'Medium', 'What gas do plants absorb?', 'Carbon dioxide', 'Plants absorb carbon dioxide during photosynthesis.'),
    ('Science', 'Medium', 'What gas do humans need to breathe?', 'Oxygen', 'Humans need oxygen for cellular respiration.'),
    ('Science', 'Medium', 'What is H2O commonly called?', 'Water', 'H2O is the chemical formula for water.'),
    ('Science', 'Medium', 'What force pulls objects down?', 'Gravity', 'Gravity attracts objects with mass.'),
    ('Science', 'Medium', 'What part of a plant absorbs water?', 'Roots', 'Roots absorb water and minerals from soil.'),
    ('Science', 'Medium', 'What is the largest ocean?', 'Pacific Ocean', 'The Pacific Ocean is the largest ocean.'),
    ('Science', 'Medium', 'How many bones are in an adult human body?', '206', 'A typical adult skeleton has 206 bones.'),
    ('Science', 'Medium', 'What is the boiling point of water at sea level?', '100 degrees Celsius', 'Water boils at 100 degrees Celsius at standard pressure.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Easy', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Easy', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Easy', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Easy', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Easy', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Easy', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Easy', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Easy', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Easy', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Easy', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Medium', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Medium', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Medium', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Medium', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Medium', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Medium', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Medium', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Medium', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Medium', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Medium', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Coding', 'Hard', 'Which language is used for web page structure?', 'HTML', 'HTML structures web content.'),
    ('Coding', 'Hard', 'Which symbol starts many Python comments?', '#', 'A hash symbol begins a single-line Python comment.'),
    ('Coding', 'Hard', 'What does CSS control?', 'Page appearance', 'CSS controls visual styling.'),
    ('Coding', 'Hard', 'What loop repeats a known number of times?', 'for loop', 'A for loop repeats over a sequence or range.'),
    ('Coding', 'Hard', 'What keyword defines a Python function?', 'def', 'The def keyword starts a Python function.'),
    ('Coding', 'Hard', 'What value means nothing in Python?', 'None', 'None represents no value.'),
    ('Coding', 'Hard', 'What is 2 == 2 in Python?', 'True', 'The == operator compares values and returns True.'),
    ('Coding', 'Hard', 'What data type stores text?', 'string', 'Strings store textual information.'),
    ('Coding', 'Hard', 'What symbol groups a Python list?', 'Square brackets', 'Python lists use square brackets.'),
    ('Coding', 'Hard', 'What operator joins strings?', '+', 'The plus operator concatenates strings.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Easy', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Easy', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Easy', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Easy', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Easy', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Easy', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Easy', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Easy', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Easy', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Easy', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('Artificial Intelligence', 'Medium', 'What does AI stand for?', 'Artificial Intelligence', 'AI means Artificial Intelligence.'),
    ('Artificial Intelligence', 'Medium', 'What is machine learning?', 'Systems that learn patterns from data', 'Machine learning finds patterns in data.'),
    ('Artificial Intelligence', 'Medium', 'What is a neural network inspired by?', 'The human brain', 'Neural networks are loosely inspired by brain networks.'),
    ('Artificial Intelligence', 'Medium', 'What is training data?', 'Examples used to teach a model', 'Training data provides examples for learning.'),
    ('Artificial Intelligence', 'Medium', 'What is a chatbot?', 'A program that converses through text', 'A chatbot is designed for text conversation.'),
    ('Artificial Intelligence', 'Medium', 'What should AI decisions be?', 'Fair and explainable', 'AI should be tested for fairness and clarity.'),
    ('Artificial Intelligence', 'Medium', 'What is a prompt?', 'Instructions given to an AI system', 'A prompt tells an AI what task to perform.'),
    ('Artificial Intelligence', 'Medium', 'What is an algorithm?', 'A step-by-step procedure', 'An algorithm is a defined sequence of steps.'),
    ('Artificial Intelligence', 'Medium', 'What is computer vision?', 'Understanding images with computers', 'Computer vision helps computers interpret images.'),
    ('Artificial Intelligence', 'Medium', 'What is model bias?', 'Systematic unfair model behavior', 'Bias is unfair systematic behavior in model outputs.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Easy', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Easy', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Easy', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Easy', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Medium', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Easy', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Medium', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Easy', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Medium', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Easy', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
    ('English', 'Medium', 'Which word means happy?', 'Glad', 'Glad is a word meaning happy.'),
    ('English', 'Medium', 'Which punctuation ends a question?', 'Question mark', 'A question mark ends a direct question.'),
    ('Hindi', 'Easy', 'What does नमस्ते mean?', 'Hello or greetings', 'Namaste is commonly used as a greeting.'),
    ('Hindi', 'Medium', 'What is बहुवचन?', 'Plural', 'बहुवचन means more than one.'),
    ('Social Studies', 'Medium', 'What document describes a country laws?', 'Constitution', 'A constitution states fundamental government rules.'),
    ('Social Studies', 'Easy', 'Who is a citizen?', 'A member of a country', 'A citizen belongs to a country with rights and duties.'),
    ('Information Technology', 'Medium', 'What does CPU stand for?', 'Central Processing Unit', 'CPU means Central Processing Unit.'),
    ('Information Technology', 'Medium', 'What does RAM store temporarily?', 'Active data', 'RAM temporarily stores data in active use.'),
    ('General Knowledge', 'Easy', 'What is the largest continent?', 'Asia', 'Asia is the largest continent.'),
    ('General Knowledge', 'Medium', 'Which country has the Taj Mahal?', 'India', 'The Taj Mahal is in India.'),
]

def get_academy_cards(subject=None, level=None):
    return [
        card for card in ACADEMY_CARDS
        if (subject is None or card[0] == subject)
        and (level is None or card[1] == level)
    ]

try:
    import winsound
except ImportError:
    winsound = None

# ============================================================
# Made with Python and Tkinter
# No extra packages required!
# ============================================================

APP_NAME = "KIDNOVA 200.0"
QUESTION_TIME_LIMIT = 16
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kidnova_scores.json")
QUESTION_BANK_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "kidnova_question_bank.json",
)
HOME_MUSIC_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "kidnova_home_theme.wav",
)
TIMER_TICK_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "kidnova_timer_tick.wav",
)

BG = "#11152B"
PANEL = "#202747"
CARD = "#29345C"
PURPLE = "#8B5CF6"
BLUE = "#38BDF8"
GREEN = "#34D399"
YELLOW = "#FBBF24"
RED = "#FB7185"
WHITE = "#FFFFFF"
MUTED = "#B8C2E0"

THEME_PALETTES = {
    "Midnight": {
        "BG": "#11152B", "PANEL": "#202747", "CARD": "#29345C",
        "PURPLE": "#8B5CF6", "BLUE": "#38BDF8", "GREEN": "#34D399",
        "YELLOW": "#FBBF24", "RED": "#FB7185", "WHITE": "#FFFFFF",
        "MUTED": "#B8C2E0",
    },
    "High Contrast": {
        "BG": "#000000", "PANEL": "#101010", "CARD": "#202020",
        "PURPLE": "#C084FC", "BLUE": "#00E5FF", "GREEN": "#00FF88",
        "YELLOW": "#FFFF00", "RED": "#FF496C", "WHITE": "#FFFFFF",
        "MUTED": "#E5E7EB",
    },
    "Ocean": {
        "BG": "#071B2E", "PANEL": "#10334A", "CARD": "#16445D",
        "PURPLE": "#B794F4", "BLUE": "#67E8F9", "GREEN": "#6EE7B7",
        "YELLOW": "#FDE68A", "RED": "#FDA4AF", "WHITE": "#F0F9FF",
        "MUTED": "#B9D7E8",
    },
}
SOUND_EFFECTS_ENABLED = True


def apply_palette(theme_name):
    palette = THEME_PALETTES.get(theme_name, THEME_PALETTES["Midnight"])
    globals().update(palette)


def get_nova_rank(xp):
    xp = max(0, int(xp))
    if xp >= 5000:
        return "NOVA LEGEND"
    if xp >= 2500:
        return "GALAXY MASTER"
    if xp >= 1500:
        return "STAR CHAMPION"
    if xp >= 800:
        return "SUPER EXPLORER"
    if xp >= 400:
        return "BRIGHT EXPLORER"
    if xp >= 150:
        return "CURIOUS ACHIEVER"
    return "RISING NOVA"


SUBJECTS = [
    "Maths",
    "Science",
    "Coding",
    "Artificial Intelligence",
    "English",
    "Hindi",
    "Social Studies",
    "Information Technology",
    "General Knowledge",
]

LEVELS = ["Easy", "Medium", "Hard", "All Levels"]
COUNTS = [10, 20, 50, 100, 500]

CAMPAIGN_STAGES = [
    (
        "SPARKS VALLEY",
        "The Number Bridge",
        "Maths",
        "Rebuild the bridge by solving the valley's number puzzles.",
        "",
    ),
    (
        "SPARKS VALLEY",
        "The Curious Grove",
        "Science",
        "Help the tiny explorers discover what makes the grove thrive.",
        "",
    ),
    (
        "SPARKS VALLEY",
        "The Clockwork Gate",
        "Coding",
        "Untangle the code and open the gate guarded by the Clockwork Golem.",
        "Clockwork Golem",
    ),
    (
        "SIGNAL CITY",
        "Beacon Breakthrough",
        "Information Technology",
        "Bring the city's silent signals back to life.",
        "",
    ),
    (
        "SIGNAL CITY",
        "The Kindness Protocol",
        "Artificial Intelligence",
        "Teach Nova's helper to make thoughtful, fair decisions.",
        "",
    ),
    (
        "SIGNAL CITY",
        "The Grand Quizworks",
        "General Knowledge",
        "Outsmart the curious Quizmaster and power the city library.",
        "Quizmaster",
    ),
    (
        "STORY SKYLANDS",
        "The Lost Library",
        "English",
        "Restore the story pages scattered across the floating library.",
        "",
    ),
    (
        "STORY SKYLANDS",
        "Rainbow Word Bazaar",
        "Hindi",
        "Find the missing words and bring color back to the bazaar.",
        "",
    ),
    (
        "STORY SKYLANDS",
        "Time-Map Rescue",
        "Social Studies",
        "Use clues from people and places to face the Storm Dragon.",
        "Storm Dragon",
    ),
]

CUSTOM_PACK_FORMAT = "kidnova-question-pack"
CUSTOM_PACK_VERSION = 1
MAX_CUSTOM_QUESTIONS = 500
MAX_CUSTOM_PACK_QUESTIONS = 100

PILOT_ITEMS = [
    ("Nova", 0, "#38BDF8", "Your original KIDNOVA pilot."),
    ("Comet", 100, "#F97316", "A bright trailblazer for fast learners."),
    ("Moonbeam", 175, "#A78BFA", "A calm explorer of tricky questions."),
    ("Pixel", 275, "#34D399", "A playful specialist in curious ideas."),
    ("Aurora", 400, "#F472B6", "A rare light for frontier champions."),
]

DAILY_CONTRACTS = [
    (
        "warm_up",
        "Bright Start",
        "Answer 5 questions correctly today.",
        "correct_answers",
        5,
        10,
        25,
    ),
    (
        "finish_line",
        "Finish Line",
        "Complete 2 quizzes today.",
        "completed_quizzes",
        2,
        15,
        35,
    ),
    (
        "sharp_mind",
        "Sharp Mind",
        "Score 80% or higher in a quiz today.",
        "high_score_quizzes",
        1,
        20,
        45,
    ),
]


def validate_creator_question(item, pack_name=None):
    if not isinstance(item, dict):
        raise ValueError("Each question must be a JSON object.")

    pack = pack_name if pack_name is not None else item.get("pack")
    question = item.get("question")
    options = item.get("options")
    answer = item.get("answer")
    explanation = item.get("explanation")
    subject = item.get("subject")
    difficulty = item.get("difficulty")
    if not isinstance(pack, str) or not 1 <= len(pack.strip()) <= 40:
        raise ValueError("Pack names must contain 1 to 40 characters.")
    if not isinstance(question, str) or not 5 <= len(question.strip()) <= 300:
        raise ValueError("Questions must contain 5 to 300 characters.")
    if (
        not isinstance(options, list)
        or len(options) != 4
        or not all(
            isinstance(option, str)
            and 1 <= len(option.strip()) <= 180
            for option in options
        )
        or len({option.strip().casefold() for option in options}) != 4
    ):
        raise ValueError("Each question needs four distinct answers (1-180 characters each).")
    if (
        not isinstance(answer, int)
        or isinstance(answer, bool)
        or not 0 <= answer < 4
    ):
        raise ValueError("Choose one of the four answers as correct.")
    if not isinstance(explanation, str) or len(explanation.strip()) > 1000:
        raise ValueError("Explanations must be 1000 characters or fewer.")
    if subject not in SUBJECTS:
        raise ValueError("Choose a supported subject.")
    if difficulty not in ("Easy", "Medium", "Hard"):
        raise ValueError("Choose Easy, Medium, or Hard difficulty.")

    cleaned_pack = pack.strip()
    if any(ord(character) < 32 for character in cleaned_pack):
        raise ValueError("Pack names cannot contain control characters.")
    return {
        "pack": cleaned_pack,
        "subject": subject,
        "question": question.strip(),
        "options": [option.strip() for option in options],
        "answer": answer,
        "explanation": explanation.strip(),
        "difficulty": difficulty,
    }


def parse_creator_pack(data):
    if (
        not isinstance(data, dict)
        or data.get("format") != CUSTOM_PACK_FORMAT
        or type(data.get("version")) is not int
        or data["version"] != CUSTOM_PACK_VERSION
    ):
        raise ValueError("This is not a supported KIDNOVA question pack.")
    pack_name = data.get("pack_name")
    if not isinstance(pack_name, str) or not 1 <= len(pack_name.strip()) <= 40:
        raise ValueError("The pack needs a name between 1 and 40 characters.")
    raw_questions = data.get("questions")
    if (
        not isinstance(raw_questions, list)
        or not 1 <= len(raw_questions) <= MAX_CUSTOM_PACK_QUESTIONS
    ):
        raise ValueError(
            f"Packs must contain 1 to {MAX_CUSTOM_PACK_QUESTIONS} questions."
        )

    questions = []
    seen = set()
    for number, item in enumerate(raw_questions, start=1):
        try:
            question = validate_creator_question(item, pack_name.strip())
        except ValueError as error:
            raise ValueError(f"Question {number}: {error}") from error
        key = question["question"].casefold()
        if key in seen:
            raise ValueError(f"Question {number} duplicates another question in this pack.")
        seen.add(key)
        questions.append(question)
    return pack_name.strip(), questions


def complete_campaign_stage(scores, stage_index, percentage):
    if not 0 <= stage_index < len(CAMPAIGN_STAGES):
        raise ValueError("Campaign stage index is out of range.")

    campaign = scores["campaign"]
    if "completed_100" not in campaign:
        campaign["completed_100"] = []
    stars_earned = (
        3 if percentage >= 90
        else 2 if percentage >= 70
        else 1 if percentage >= 50
        else 0
    )
    previous_stars = campaign["stage_stars"][stage_index]
    campaign["stage_stars"][stage_index] = max(previous_stars, stars_earned)
    new_stars = campaign["stage_stars"][stage_index] - previous_stars
    if new_stars:
        scores["coins"] = round(scores["coins"] + new_stars * 10, 1)
        scores["xp"] += new_stars * 30

    stage_cleared = percentage >= 100
    if stage_cleared:
        if stage_index not in campaign["completed_100"]:
            campaign["completed_100"].append(stage_index)
            campaign["completed_100"].sort()
        campaign["unlocked_stage"] = min(
            len(CAMPAIGN_STAGES) - 1,
            max(campaign["unlocked_stage"], stage_index + 1),
        )
    _, _, _, _, boss = CAMPAIGN_STAGES[stage_index]
    relic_earned = (
        bool(boss)
        and stage_cleared
        and stage_index not in campaign["relics"]
    )
    if relic_earned:
        campaign["relics"].append(stage_index)
        campaign["relics"].sort()
        scores["coins"] = round(scores["coins"] + 25, 1)
        scores["xp"] += 75

    return {
        "stars_earned": stars_earned,
        "best_stars": campaign["stage_stars"][stage_index],
        "next_stage_unlocked": (
            stage_cleared and stage_index < len(CAMPAIGN_STAGES) - 1
        ),
        "campaign_complete": (
            stage_cleared and stage_index == len(CAMPAIGN_STAGES) - 1
        ),
        "relic_earned": relic_earned,
    }


# Each question:
# (question, [opt1, opt2, opt3, opt4], correct_index, explanation, difficulty)
RAW_BANK = {
    "Maths": [
        # Original KIDNOVA 2.0 questions
        ("What is 12 + 8?", ["18", "20", "22", "24"], 1, "12 + 8 = 20.", "Easy"),
        ("What is 9 x 7?", ["56", "63", "72", "49"], 1, "9 multiplied by 7 equals 63.", "Easy"),
        ("What is 144 divided by 12?", ["10", "11", "12", "14"], 2, "12 x 12 = 144, so the answer is 12.", "Easy"),
        ("What is 25% of 200?", ["25", "40", "50", "75"], 2, "25% means one quarter. 200 divided by 4 is 50.", "Medium"),
        ("What is the square of 15?", ["125", "200", "225", "250"], 2, "15 x 15 = 225.", "Medium"),
        ("What is 3/4 of 80?", ["40", "50", "60", "70"], 2, "80 divided by 4 is 20. 20 x 3 = 60.", "Medium"),
        ("What is 17 squared?", ["279", "289", "299", "309"], 1, "17 x 17 = 289.", "Hard"),
        ("What is the cube of 5?", ["25", "75", "100", "125"], 3, "5 x 5 x 5 = 125.", "Hard"),
        ("If x + 15 = 40, what is x?", ["15", "20", "25", "30"], 2, "Subtract 15 from both sides: x = 40 - 15 = 25.", "Medium"),
        ("What is 2 to the power of 5?", ["16", "24", "32", "64"], 2, "2 x 2 x 2 x 2 x 2 = 32.", "Hard"),

        # Corrected & expanded Maths questions
        ("What is 15 + 27?", ["32", "42", "52", "40"], 1, "15 + 27 = 42.", "Easy"),
        ("What is 84 - 39?", ["45", "55", "43", "49"], 0, "84 - 39 = 45.", "Easy"),
        ("What is 13 x 8?", ["96", "104", "108", "114"], 1, "13 x 8 = 104.", "Easy"),
        ("What is 156 divided by 12?", ["12", "13", "14", "15"], 1, "12 x 13 = 156.", "Easy"),
        ("What is 25 x 12?", ["200", "250", "300", "350"], 2, "25 x 12 = 25 x (10 + 2) = 250 + 50 = 300.", "Easy"),
        ("What is 3 cubed?", ["9", "18", "27", "36"], 2, "3 x 3 x 3 = 27.", "Easy"),
        ("What is 999 + 1001?", ["1990", "2000", "2010", "2100"], 1, "999 + 1 = 1000, and 1000 + 1000 = 2000.", "Easy"),
        ("What is 5.5 + 4.5?", ["9", "10", "11", "12"], 1, "5 + 4 = 9 and 0.5 + 0.5 = 1, giving 10.", "Easy"),
        ("How many degrees are in a right angle?", ["45 deg", "60 deg", "90 deg", "180 deg"], 2, "A right angle is a quarter turn, measuring exactly 90 degrees.", "Easy"),
        ("What is the Roman numeral for 50?", ["L", "C", "D", "X"], 0, "L represents 50 in Roman numerals (X=10, L=50, C=100, D=500).", "Easy"),
        ("How many sides does a hexagon have?", ["5", "6", "7", "8"], 1, "'Hexa' means six, so a hexagon has 6 sides.", "Easy"),
        ("What is 1 kilometre in metres?", ["100", "500", "1000", "10000"], 2, "'Kilo' means thousand: 1 km = 1000 m.", "Easy"),
        ("What is 0.5 as a fraction?", ["1/4", "1/2", "3/4", "1/5"], 1, "0.5 = 5/10 = 1/2.", "Easy"),
        ("What is 81 divided by 9?", ["7", "8", "9", "10"], 2, "9 x 9 = 81, so 81 / 9 = 9.", "Easy"),
        ("What is 7 squared?", ["14", "42", "49", "56"], 2, "7 x 7 = 49.", "Easy"),
        ("What is 45 + 67?", ["102", "112", "122", "132"], 1, "45 + 67 = 112.", "Easy"),
        ("What is 500 divided by 25?", ["10", "15", "20", "25"], 2, "25 x 20 = 500.", "Easy"),
        ("How many minutes are in 3 hours?", ["120", "150", "180", "200"], 2, "3 x 60 = 180 minutes.", "Easy"),
        ("What is 100 divided by 4?", ["20", "25", "30", "40"], 1, "100 / 4 = 25.", "Easy"),

        ("What is 30% of 150?", ["30", "35", "45", "50"], 2, "150 x 30 / 100 = 45.", "Medium"),
        ("What is the LCM of 6 and 8?", ["12", "18", "24", "48"], 2, "24 is the smallest number divisible by both 6 and 8.", "Medium"),
        ("What is the HCF of 24 and 36?", ["6", "8", "12", "18"], 2, "12 is the greatest common factor of 24 and 36.", "Medium"),
        ("What is 2/5 of 100?", ["20", "30", "40", "50"], 2, "100 / 5 = 20; 20 x 2 = 40.", "Medium"),
        ("Solve: 5x = 45.", ["5", "8", "9", "10"], 2, "Divide both sides by 5: x = 9.", "Medium"),
        ("What is the perimeter of a square with side 9 cm?", ["18 cm", "27 cm", "36 cm", "81 cm"], 2, "Perimeter = 4 x side = 4 x 9 = 36 cm.", "Medium"),
        ("What is the area of a rectangle 8 cm long and 5 cm wide?", ["13 cm2", "26 cm2", "40 cm2", "80 cm2"], 2, "Area = length x width = 8 x 5 = 40 cm2.", "Medium"),
        ("What is the sum of the angles of a triangle?", ["90 deg", "180 deg", "270 deg", "360 deg"], 1, "The three interior angles of any flat triangle add up to 180 degrees.", "Medium"),
        ("What is 2.5 + 3.75?", ["5.25", "6.25", "6.75", "7.25"], 1, "2.50 + 3.75 = 6.25.", "Medium"),
        ("What is the average of 10, 20 and 30?", ["15", "20", "25", "30"], 1, "Average = (10 + 20 + 30) / 3 = 60 / 3 = 20.", "Medium"),
        ("What is 30% of 200?", ["30", "40", "60", "80"], 2, "30% of 200 = 0.3 x 200 = 60.", "Medium"),
        ("What is 7 x 8 + 12?", ["56", "60", "68", "72"], 2, "Multiply before adding: 7 x 8 = 56, then 56 + 12 = 68.", "Medium"),
        ("What is 3/4 of 100?", ["25", "50", "75", "80"], 2, "100 / 4 x 3 = 75.", "Medium"),
        ("What is the perimeter of a square with side 8 cm?", ["16 cm", "24 cm", "32 cm", "64 cm"], 2, "Perimeter = 4 x 8 = 32 cm.", "Medium"),
        ("What is the area of a rectangle 10 cm long and 5 cm wide?", ["15 cm2", "30 cm2", "50 cm2", "100 cm2"], 2, "Area = 10 x 5 = 50 cm2.", "Medium"),
        ("What is 17 x 6?", ["92", "102", "112", "122"], 1, "17 x 6 = 102.", "Medium"),
        ("What is 1000 - 675?", ["225", "325", "375", "425"], 1, "1000 - 675 = 325.", "Medium"),
        ("What is 125 x 8?", ["800", "900", "1000", "1200"], 2, "125 x 8 = 1000.", "Medium"),
        ("What is 20% of 150?", ["20", "25", "30", "35"], 2, "150 x 20 / 100 = 30.", "Medium"),

        ("What is the square root of 196?", ["12", "13", "14", "16"], 2, "14 x 14 = 196.", "Hard"),
        ("What is 0.75 as a fraction in simplest form?", ["1/2", "2/3", "3/4", "4/5"], 2, "0.75 = 75/100 = 3/4.", "Hard"),
        ("What is 15% of 400?", ["40", "50", "60", "80"], 2, "400 x 15 / 100 = 60.", "Hard"),
        ("What is the smallest prime number?", ["0", "1", "2", "3"], 2, "A prime number has exactly two positive factors (1 and itself). 1 has only one factor, so 2 is the smallest prime.", "Hard"),
        ("What is 2 to the power of 6?", ["32", "48", "64", "128"], 2, "2^6 = 2 x 2 x 2 x 2 x 2 x 2 = 64.", "Hard"),
        ("What is the next number in the sequence: 3, 6, 12, 24, ?", ["36", "42", "48", "60"], 2, "Each number is doubled: 24 x 2 = 48.", "Hard"),
        ("If 3x + 5 = 20, what is x?", ["3", "4", "5", "6"], 2, "Subtract 5 to get 3x = 15, then divide by 3: x = 5.", "Hard"),
        ("A train travels 240 km in 4 hours. What is its average speed?", ["50 km/h", "60 km/h", "70 km/h", "80 km/h"], 1, "Speed = Distance / Time = 240 / 4 = 60 km/h.", "Hard"),
        ("What is the greatest common divisor (GCD) of 36 and 48?", ["6", "8", "12", "18"], 2, "12 is the largest number dividing both 36 and 48.", "Hard"),
        ("An item costs Rs 800 with a 25% discount. What is the sale price?", ["Rs 550", "Rs 600", "Rs 650", "Rs 700"], 1, "25% of 800 is 200 discount; 800 - 200 = Rs 600.", "Hard"),
        ("What is the area of a right triangle with base 10 cm and height 6 cm?", ["16 cm2", "30 cm2", "60 cm2", "120 cm2"], 1, "Area = 1/2 x base x height = 0.5 x 10 x 6 = 30 cm2.", "Hard"),
        ("What is 0.75 + 1/8 as a decimal?", ["0.825", "0.85", "0.875", "0.90"], 2, "1/8 = 0.125; 0.75 + 0.125 = 0.875.", "Hard"),
        ("How many edges does a cube have?", ["6", "8", "12", "16"], 2, "A cube has 6 faces, 8 vertices, and 12 edges.", "Hard"),
        ("At 3:00, what is the smaller angle between the hour and minute hands?", ["60 deg", "75 deg", "90 deg", "120 deg"], 2, "3 hours out of 12 around a 360-degree circle = 90 degrees.", "Hard"),
        ("What is the cube of 4?", ["16", "32", "64", "128"], 2, "4 x 4 x 4 = 64.", "Hard"),
        ("What is 13 x 13?", ["156", "169", "179", "196"], 1, "13 x 13 = 169.", "Hard"),
        ("What is 9 squared?", ["18", "27", "72", "81"], 3, "9 x 9 = 81.", "Hard"),
        ("What is 6 cubed?", ["36", "108", "216", "256"], 2, "6 x 6 x 6 = 216.", "Hard"),
    ],

    "Science": [
        ("Which planet is called the Red Planet?", ["Earth", "Mars", "Venus", "Jupiter"], 1, "Mars looks reddish because of iron oxide on its surface.", "Easy"),
        ("What gas do plants absorb?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], 2, "Plants absorb carbon dioxide during photosynthesis.", "Easy"),
        ("What is the boiling point of water at sea level?", ["50 C", "75 C", "100 C", "150 C"], 2, "Pure water normally boils at 100 C at sea level.", "Easy"),
        ("Which organ pumps blood?", ["Lungs", "Brain", "Heart", "Kidney"], 2, "The heart pumps blood around the body.", "Easy"),
        ("What is the chemical formula of water?", ["CO2", "O2", "H2O", "NaCl"], 2, "Each water molecule contains 2 hydrogen atoms and 1 oxygen atom (H2O).", "Easy"),
        ("Which force pulls objects towards Earth?", ["Friction", "Gravity", "Magnetism", "Electricity"], 1, "Gravity attracts objects towards Earth's centre.", "Easy"),
        ("Which part of a plant absorbs most water from the soil?", ["Flower", "Leaf", "Root", "Fruit"], 2, "Roots absorb water and minerals from the soil.", "Easy"),
        ("Which gas is essential for human respiration?", ["Carbon dioxide", "Oxygen", "Helium", "Neon"], 1, "Human cells use oxygen to release energy during respiration.", "Easy"),
        ("Which planet is the largest in our solar system?", ["Earth", "Jupiter", "Neptune", "Mars"], 1, "Jupiter is the largest planet in our solar system.", "Easy"),
        ("Which organ helps humans breathe?", ["Stomach", "Lungs", "Liver", "Heart"], 1, "The lungs exchange oxygen and carbon dioxide.", "Easy"),
        ("What is the freezing point of pure water?", ["0 C", "10 C", "50 C", "100 C"], 0, "Pure water freezes at 0 C under standard pressure.", "Easy"),
        ("Which material is attracted strongly by a magnet?", ["Wood", "Plastic", "Iron", "Glass"], 2, "Iron is a magnetic material.", "Easy"),
        ("Which state of matter has a fixed shape and fixed volume?", ["Gas", "Liquid", "Solid", "Plasma"], 2, "A solid has a fixed shape and volume.", "Easy"),
        ("Which animal is a mammal?", ["Crocodile", "Dolphin", "Shark", "Frog"], 1, "Dolphins are warm-blooded mammals that breathe air with lungs.", "Easy"),
        ("Which planet is closest to the Sun?", ["Venus", "Mercury", "Earth", "Mars"], 1, "Mercury is the closest planet to the Sun.", "Easy"),

        ("What is the chemical symbol for gold?", ["Ag", "Au", "Go", "Gd"], 1, "Gold has the chemical symbol Au (from Latin aurum).", "Medium"),
        ("What is the centre of an atom called?", ["Electron", "Nucleus", "Cell", "Molecule"], 1, "The nucleus contains protons and neutrons.", "Medium"),
        ("Which vitamin can our skin make in sunlight?", ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"], 3, "UVB sunlight helps the skin produce vitamin D.", "Medium"),
        ("Which blood cells help fight infection?", ["Red cells", "White cells", "Platelets", "Plasma"], 1, "White blood cells (leukocytes) help defend the body against germs.", "Medium"),
        ("What is the basic structural unit of living organisms?", ["Atom", "Cell", "Organ", "Tissue"], 1, "The cell is the basic structural and functional unit of life.", "Medium"),
        ("What is the nearest star to Earth?", ["Sirius", "Polaris", "The Sun", "Alpha Centauri"], 2, "The Sun is Earth's nearest star.", "Medium"),
        ("Which gas makes up about 78% of Earth's atmosphere?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], 1, "Nitrogen makes up about 78% of Earth's atmosphere.", "Medium"),
        ("Which instrument measures temperature?", ["Barometer", "Thermometer", "Speedometer", "Compass"], 1, "A thermometer measures temperature.", "Medium"),
        ("What is the process of liquid changing into gas called?", ["Freezing", "Condensation", "Evaporation", "Melting"], 2, "Evaporation changes a liquid into a gas.", "Medium"),
        ("What is the study of plants called?", ["Zoology", "Botany", "Geology", "Astronomy"], 1, "Botany is the scientific study of plants; zoology studies animals.", "Medium"),

        ("What is the SI unit of force?", ["Joule", "Watt", "Newton", "Pascal"], 2, "Force is measured in newtons (N).", "Hard"),
        ("What is the speed of light approximately?", ["300,000 km/s", "30 km/s", "3,000 km/s", "30,000 km/s"], 0, "Light travels at about 300,000 kilometres per second in vacuum.", "Hard"),
        ("Which part of the eye controls how much light enters?", ["Retina", "Iris", "Lens", "Cornea"], 1, "The iris adjusts pupil size to control incoming light.", "Hard"),
        ("Which subatomic particles are inside the nucleus of an atom?", ["Electrons only", "Protons and neutrons", "Protons and electrons", "Neutrons and electrons"], 1, "Protons and neutrons form the nucleus; electrons orbit outside.", "Hard"),
        ("What is the hardest naturally occurring mineral?", ["Iron", "Gold", "Diamond", "Quartz"], 2, "Diamond ranks 10 on the Mohs hardness scale.", "Hard"),
        ("Why is Venus hotter than Mercury despite being farther from the Sun?", ["More volcanoes", "Thick CO2 atmosphere trapping heat", "Faster rotation", "No atmosphere"], 1, "Venus's dense carbon dioxide atmosphere causes a strong greenhouse effect.", "Hard"),
        ("Which organelle is known as the powerhouse of a eukaryotic cell?", ["Nucleus", "Ribosome", "Mitochondrion", "Chloroplast"], 2, "Mitochondria produce most of the cell's ATP energy.", "Hard"),
        ("What happens to the speed of light entering water from air?", ["Speeds up", "Slows down", "Stays identical", "Stops"], 1, "Light slows down in optically denser water and refracts.", "Hard"),
        ("Which metal is liquid at room temperature (~25 C)?", ["Sodium", "Mercury", "Aluminium", "Zinc"], 1, "Mercury has a melting point of about -38.8 C.", "Hard"),
        ("What is the chemical symbol for Iron?", ["Ir", "In", "Fe", "Fr"], 2, "Fe comes from the Latin name ferrum.", "Hard"),
        ("Which layer of Earth's atmosphere contains most of the ozone layer?", ["Troposphere", "Stratosphere", "Mesosphere", "Thermosphere"], 1, "The stratosphere contains the ozone layer that absorbs harmful UV rays.", "Hard"),
    ],

    "Coding": [
        ("Which language is this game written in?", ["Java", "Python", "C++", "HTML"], 1, "This game is written in Python.", "Easy"),
        ("Which symbol is used for comments in Python?", ["//", "#", "/*", "$"], 1, "A Python comment starts with #.", "Easy"),
        ("Which function displays text in Python?", ["show()", "write()", "print()", "display()"], 2, "print() displays text or values on the screen.", "Easy"),
        ("What is a list in Python?", ["A collection of items", "A loop", "A function", "An error"], 0, "A list stores multiple ordered items in one variable.", "Easy"),
        ("Which keyword defines a function in Python?", ["func", "define", "def", "function"], 2, "Python uses the def keyword to define functions.", "Easy"),
        ("Which brackets are used to create a Python list?", ["{}", "()", "[]", "<>"], 2, "Square brackets [] create lists in Python.", "Easy"),
        ("Which keyword is used to make a decision?", ["if", "print", "import", "class"], 0, "The if statement checks a condition.", "Easy"),
        ("What does input() do?", ["Displays a picture", "Accepts user input", "Closes Python", "Deletes a file"], 1, "input() reads text entered by the user.", "Easy"),
        ("Which keyword imports a module?", ["include", "using", "import", "load"], 2, "Python uses import to load modules.", "Easy"),
        ("What is a bug in programming?", ["A computer mouse", "An error in a program", "A keyboard key", "A file"], 1, "A bug is an error or defect in a program.", "Easy"),
        ("Which language styles web pages?", ["HTML", "CSS", "Python", "SQL"], 1, "CSS controls visual styling of web pages.", "Easy"),
        ("Which language structures web page content?", ["HTML", "CSS", "Python", "C++"], 0, "HTML defines structure and content on web pages.", "Easy"),

        ("What does len([1,2,3]) return?", ["2", "3", "4", "1"], 1, "There are three items in the list, so len() returns 3.", "Medium"),
        ("Which loop repeats while a condition is true?", ["if", "for", "while", "def"], 2, "A while loop continues as long as its condition is true.", "Medium"),
        ("What is the result of 10 // 3?", ["3.33", "3", "4", "1"], 1, "// performs floor division, giving the integer quotient 3.", "Medium"),
        ("Which data type stores True or False?", ["String", "Integer", "Boolean", "Float"], 2, "Boolean values are True and False.", "Medium"),
        ("Which keyword exits a loop immediately?", ["stop", "exit", "break", "skip"], 2, "break immediately exits the nearest enclosing loop.", "Medium"),
        ("What is the output of print(2 + 3 * 4)?", ["20", "14", "24", "18"], 1, "Multiplication happens before addition: 3 * 4 = 12, then 2 + 12 = 14.", "Medium"),
        ("Which function converts a value to an integer?", ["str()", "float()", "int()", "list()"], 2, "int() converts a suitable value to an integer.", "Medium"),
        ("What does == check in Python?", ["Assignment", "Equality", "Addition", "Division"], 1, "== checks whether two values are equal; = assigns a value.", "Medium"),
        ("What does range(5) generate?", ["1 to 5", "0 to 4", "0 to 5", "5 to 10"], 1, "range(5) generates 0, 1, 2, 3 and 4.", "Medium"),
        ("What is the output of 10 % 3 in Python?", ["0", "1", "2", "3"], 1, "10 divided by 3 leaves a remainder of 1.", "Medium"),
        ("What is debugging?", ["Finding and fixing errors", "Writing a story", "Deleting Python", "Drawing images"], 0, "Debugging is finding and fixing program errors.", "Medium"),

        ("What does break do inside a loop?", ["Starts a loop", "Ends the loop", "Prints text", "Creates a list"], 1, "break immediately exits the nearest loop.", "Hard"),
        ("Which keyword sends a value back from a function?", ["print", "return", "break", "pass"], 1, "return sends a result back to the caller and exits the function.", "Hard"),
        ("What does a dictionary store?", ["Only numbers", "Key-value pairs", "Only letters", "Images"], 1, "A Python dictionary stores key-value pairs.", "Hard"),
        ("What is the output of: nums = [10, 20, 30, 40]; print(nums[-2])?", ["10", "20", "30", "Error"], 2, "Negative index -2 accesses the second item from the end (30).", "Hard"),
        ("What is the output of: print('abc' * 3)?", ["abc3", "abcabcabc", "Error", "9"], 1, "Multiplying a string by 3 repeats it three times.", "Hard"),
        ("What does 'continue' do inside a loop?", ["Stops program", "Skips to next iteration", "Deletes list", "Creates function"], 1, "continue skips remaining code in the current loop pass.", "Hard"),
        ("Which collection stores only unique values?", ["List", "Tuple", "Set", "String"], 2, "A set automatically removes duplicate items.", "Hard"),
        ("What is the output of: print(bool('False'))?", ["False", "True", "None", "Error"], 1, "Any non-empty string in Python evaluates to True.", "Hard"),
        ("What is the output of: [x * 2 for x in range(3)]?", ["[0, 2, 4]", "[2, 4, 6]", "[0, 1, 2]", "[1, 2, 3]"], 0, "x takes values 0, 1, 2; multiplying each by 2 gives [0, 2, 4].", "Hard"),
        ("Which error occurs if you access index 5 of a 3-item list?", ["ValueError", "TypeError", "IndexError", "KeyError"], 2, "IndexError occurs when a list index is out of valid range.", "Hard"),
        ("What does 'try ... except' help with?", ["Faster loops", "Handling runtime errors", "Importing files", "Encrypting text"], 1, "try-except catches exceptions so the program handles errors safely.", "Hard"),
    ],

    "Artificial Intelligence": [
        ("What does AI stand for?", ["Automatic Internet", "Artificial Intelligence", "Advanced Input", "Applied Information"], 1, "AI stands for Artificial Intelligence.", "Easy"),
        ("Which is an example of AI?", ["A wooden chair", "A smart voice assistant", "A pencil", "A paper notebook"], 1, "Voice assistants use AI to understand and respond to requests.", "Easy"),
        ("What is machine learning?", ["A type of machine", "Computers learning patterns from data", "A keyboard", "A computer game"], 1, "Machine learning helps computers learn patterns from data.", "Easy"),
        ("What is a chatbot?", ["A conversation program", "A printer", "A camera", "A battery"], 0, "A chatbot communicates with people through text or voice.", "Easy"),
        ("Can AI systems make mistakes?", ["Never", "Yes", "Only at night", "Only without internet"], 1, "AI can produce incorrect or misleading answers.", "Easy"),
        ("What is a prompt?", ["An instruction given to an AI", "A computer virus", "A monitor", "A power cable"], 0, "A prompt tells an AI what task to perform.", "Easy"),
        ("What should you do before trusting important AI advice?", ["Believe everything", "Verify it with reliable sources", "Share your password", "Ignore all evidence"], 1, "Important information should be checked against trustworthy sources.", "Easy"),
        ("What is a dataset?", ["A collection of data", "A computer screen", "A keyboard", "A battery"], 0, "A dataset is an organised collection of data.", "Easy"),
        ("Should you share passwords with an AI chatbot?", ["Yes, always", "No", "Only on weekends", "Only short passwords"], 1, "Keep passwords and sensitive personal data private.", "Easy"),

        ("What is training data?", ["Data used to teach a model", "A computer screen", "A mouse", "A password"], 0, "Training data helps an AI model learn patterns.", "Medium"),
        ("What is image recognition?", ["Playing music", "Identifying objects in images", "Typing letters", "Charging a phone"], 1, "Image recognition identifies objects or patterns in pictures.", "Medium"),
        ("What is an AI model?", ["A learned mathematical system", "A monitor", "A cable", "A keyboard"], 0, "An AI model learns patterns from data to make predictions or generate outputs.", "Medium"),
        ("Can AI always be correct?", ["Yes, always", "No, it can make mistakes", "Only on Sundays", "Only offline"], 1, "AI can make mistakes, so important information should be checked.", "Medium"),
        ("What is natural language processing (NLP)?", ["Understanding human language with computers", "Repairing computers", "Drawing circuits", "Cleaning data only"], 0, "NLP helps computers process and generate human language.", "Medium"),
        ("What is generative AI designed to do?", ["Only store files", "Create new content", "Only calculate sums", "Repair hardware"], 1, "Generative AI creates new text, images, audio, and other content.", "Medium"),
        ("What does speech recognition do?", ["Turns spoken words into text or commands", "Prints photos", "Charges a phone", "Deletes files"], 0, "Speech recognition identifies spoken words.", "Medium"),
        ("Which is an example of computer vision?", ["Recognising a cat in a photo", "Typing a password", "Playing a song", "Charging a laptop"], 0, "Computer vision helps computers interpret images and video.", "Medium"),
        ("Why is privacy important when using AI tools?", ["To protect personal information", "To make screens brighter", "To increase volume", "To change colours"], 0, "Avoid sharing sensitive personal information unnecessarily.", "Medium"),

        ("What is a neural network inspired by?", ["The human brain", "A bicycle", "A tree", "A television"], 0, "Artificial neural networks are loosely inspired by biological neural networks.", "Hard"),
        ("What is bias in AI?", ["An unfair pattern in results", "A screen brightness setting", "A computer virus", "A file format"], 0, "Bias can cause an AI system to produce unfair or skewed results.", "Hard"),
        ("What is a hallucination in generative AI?", ["A correct calculation", "An invented or incorrect output", "A hardware upgrade", "A computer game"], 1, "An AI hallucination is plausible-sounding output that is false or unsupported.", "Hard"),
        ("Does AI have human feelings just because it uses emotional language?", ["Yes, always", "No, language alone does not prove feelings", "Only on weekends", "Only when online"], 1, "Generating emotional language does not prove an AI has feelings.", "Hard"),
        ("What is overfitting in machine learning?", ["Memorising training data too closely and failing on new data", "Computer overheating", "Small dataset", "Fast execution"], 0, "Overfitting happens when a model fits noise in training data instead of generalising.", "Hard"),
        ("What is reinforcement learning?", ["Learning via trial-and-error rewards and penalties", "Copying files", "Reading a dictionary", "Compressing video"], 0, "Reinforcement learning improves actions using reward feedback.", "Hard"),
        ("What is deep learning?", ["Machine learning with multi-layer neural networks", "Learning underwater", "A video game", "A printer"], 0, "Deep learning uses multi-layer neural networks.", "Hard"),
        ("What does ethical AI focus on?", ["Fairness, privacy, safety, and accountability", "Zero rules", "Skipping testing", "Games only"], 0, "Ethical AI considers responsible design, fairness, safety, and privacy.", "Hard"),
    ],

    "English": [
        ("What is the plural of 'child'?", ["Childs", "Children", "Childes", "Child"], 1, "The plural of child is children.", "Easy"),
        ("Which word is a noun?", ["Run", "Beautiful", "Teacher", "Quickly"], 2, "Teacher is a noun because it names a person.", "Easy"),
        ("Choose the correct spelling.", ["Beutiful", "Beautifull", "Beautiful", "Butiful"], 2, "Beautiful is the correct spelling.", "Easy"),
        ("What is the opposite of 'ancient'?", ["Old", "Modern", "Historic", "Past"], 1, "Modern means belonging to recent or current times.", "Easy"),
        ("Which punctuation ends a question?", [".", "!", "?", ","], 2, "A question mark ends a direct question.", "Easy"),
        ("Which word is a pronoun?", ["Ravi", "They", "School", "Beautiful"], 1, "They is a pronoun used instead of a noun.", "Easy"),
        ("Choose the correct article: _ apple.", ["A", "An", "The only", "No article"], 1, "An is used before a vowel sound.", "Easy"),

        ("Which is a synonym of 'happy'?", ["Sad", "Angry", "Joyful", "Tired"], 2, "Joyful has a similar meaning to happy.", "Medium"),
        ("Which tense is 'I have eaten'?", ["Simple past", "Present perfect", "Future", "Simple present"], 1, "Have eaten is in the present perfect tense.", "Medium"),
        ("Identify the adjective: 'A bright star shines.'", ["Star", "Shines", "Bright", "A"], 2, "Bright describes the noun star, so it is an adjective.", "Medium"),
        ("What is the past tense of 'go'?", ["Goed", "Gone", "Went", "Going"], 2, "The simple past tense of go is went.", "Medium"),
        ("What is the opposite of generous?", ["Kind", "Selfish", "Helpful", "Friendly"], 1, "Selfish is an opposite of generous.", "Medium"),
        ("Which sentence is in the future tense?", ["I ate lunch.", "I eat lunch.", "I will eat lunch.", "I am eating lunch."], 2, "Will eat expresses a future action.", "Medium"),
        ("What is the collective noun for a group of lions?", ["Herd", "Pride", "Flock", "Bunch"], 1, "A group of lions is called a pride.", "Medium"),
        ("Which is an adverb?", ["Quickly", "Quick", "Runner", "Beauty"], 0, "Quickly describes how an action happens.", "Medium"),
        ("What is a synonym of enormous?", ["Tiny", "Huge", "Weak", "Narrow"], 1, "Enormous means very large.", "Medium"),
        ("Which is a conjunction?", ["And", "Beautiful", "Run", "Under"], 0, "And joins words, phrases, or clauses.", "Medium"),
        ("What is the plural of mouse?", ["Mouses", "Mice", "Mousees", "Mices"], 1, "The plural of mouse is mice.", "Medium"),

        ("What is the comparative of 'good'?", ["Gooder", "Best", "Better", "More good"], 2, "The comparative form of good is better; best is superlative.", "Hard"),
        ("What is the correct past participle of write?", ["Wrote", "Written", "Writing", "Writes"], 1, "Written is the past participle of write.", "Hard"),
        ("Which sentence uses an apostrophe correctly?", ["The dogs tail wagged.", "The dog's tail wagged.", "The dogs' tail wagged.", "The dog tail's wagged."], 1, "Dog's shows possession by one dog.", "Hard"),
        ("Identify the figure of speech: 'The classroom was a zoo.'", ["Simile", "Metaphor", "Alliteration", "Onomatopoeia"], 1, "A metaphor directly compares two things without 'like' or 'as'.", "Hard"),
        ("Choose the right word: 'The weather will _ our trip.'", ["effect", "affect", "affection", "effective"], 1, "Affect is typically a verb meaning to influence.", "Hard"),
        ("What is the passive voice of: 'The chef cooked the meal.'?", ["The meal is cooked.", "The meal was cooked by the chef.", "The meal cooked.", "The chef was cooking."], 1, "Past simple active becomes past simple passive ('was cooked').", "Hard"),
        ("Which word is a subordinating conjunction?", ["And", "But", "Although", "Or"], 2, "Although introduces a dependent clause.", "Hard"),
        ("What does 'bite the bullet' mean?", ["Eat something hard", "Face a hard situation bravely", "Run away", "Shout loudly"], 1, "It means to endure a difficult situation with courage.", "Hard"),
    ],

    "Hindi": [
        ("हिंदी वर्णमाला में स्वर कौन सा है?", ["क", "म", "अ", "त"], 2, "अ हिंदी वर्णमाला का स्वर है।", "Easy"),
        ("'दिन' का विलोम शब्द क्या है?", ["सुबह", "रात", "दोपहर", "समय"], 1, "दिन का विलोम रात है।", "Easy"),
        ("'जल' का समानार्थी शब्द क्या है?", ["आग", "पानी", "हवा", "मिट्टी"], 1, "जल का समानार्थी शब्द पानी है।", "Easy"),
        ("'विद्यालय' का अर्थ क्या है?", ["अस्पताल", "स्कूल", "बाजार", "घर"], 1, "विद्यालय का अर्थ स्कूल है।", "Easy"),
        ("'कमल' किसका उदाहरण है?", ["पक्षी", "फूल", "फल", "जानवर"], 1, "कमल एक फूल है।", "Easy"),
        ("'लाभ' का विलोम क्या है?", ["धन", "हानि", "फायदा", "आय"], 1, "लाभ का विलोम हानि है।", "Easy"),
        ("'मधुर' का अर्थ क्या है?", ["कड़वा", "मीठा", "खट्टा", "नमकीन"], 1, "मधुर का अर्थ मीठा या सुरीला है।", "Easy"),
        ("'सत्य' का विलोम क्या है?", ["धर्म", "असत्य", "न्याय", "ज्ञान"], 1, "सत्य का विलोम असत्य है।", "Easy"),
        ("'अंधकार' का विलोम क्या है?", ["रात", "प्रकाश", "छाया", "बादल"], 1, "अंधकार का विलोम प्रकाश है।", "Easy"),
        ("'पृथ्वी' का समानार्थी शब्द क्या है?", ["धरती", "सूर्य", "चंद्रमा", "तारा"], 0, "धरती पृथ्वी का समानार्थी शब्द है।", "Easy"),
        ("'लड़का' का स्त्रीलिंग क्या है?", ["लड़की", "बालक", "पुरुष", "भाई"], 0, "लड़का का स्त्रीलिंग लड़की है।", "Easy"),

        ("'सुंदर' का विलोम क्या है?", ["अच्छा", "खूबसूरत", "कुरूप", "मधुर"], 2, "सुंदर का विलोम कुरूप है।", "Medium"),
        ("'पुस्तक' का बहुवचन क्या है?", ["पुस्तकें", "पुस्तकों", "पुस्तका", "पुस्तकी"], 0, "पुस्तक का सामान्य बहुवचन पुस्तकें है।", "Medium"),
        ("'सूर्य' का समानार्थी शब्द कौन सा है?", ["चंद्रमा", "रवि", "तारा", "बादल"], 1, "रवि सूर्य का समानार्थी शब्द है।", "Medium"),
        ("'ईमानदार' का विलोम क्या है?", ["सच्चा", "बेईमान", "अच्छा", "सरल"], 1, "ईमानदार का विलोम बेईमान है।", "Medium"),
        ("'आकाश' का समानार्थी शब्द क्या है?", ["धरती", "नभ", "समुद्र", "वन"], 1, "नभ आकाश का समानार्थी शब्द है।", "Medium"),
        ("'नदी' का बहुवचन क्या है?", ["नदियाँ", "नदीयों", "नदिया", "नदीएँ"], 0, "नदी का बहुवचन नदियाँ है।", "Medium"),
        ("'पवन' का समानार्थी शब्द क्या है?", ["जल", "वायु", "अग्नि", "आकाश"], 1, "पवन का अर्थ वायु या हवा है।", "Medium"),
        ("हिंदी दिवस कब मनाया जाता है?", ["15 अगस्त", "14 सितंबर", "26 जनवरी", "2 अक्टूबर"], 1, "14 सितंबर को हिंदी दिवस मनाया जाता है।", "Medium"),

        ("'जो कभी न मरे' उसके लिए एक शब्द क्या है?", ["अमर", "नश्वर", "जीवित", "मृत"], 0, "जो कभी न मरे उसे अमर कहते हैं।", "Hard"),
        ("'जो दूसरों का भला करे' उसे क्या कहते हैं?", ["परोपकारी", "स्वार्थी", "आलसी", "क्रोधी"], 0, "दूसरों का भला करने वाला परोपकारी कहलाता है।", "Hard"),
        ("'निरक्षर' का अर्थ क्या है?", ["बहुत पढ़ा-लिखा", "जो पढ़ना-लिखना न जानता हो", "शिक्षक", "लेखक"], 1, "निरक्षर का अर्थ है जो पढ़ना-लिखना न जानता हो।", "Hard"),
        ("'जो ईश्वर में विश्वास रखता हो' — एक शब्द क्या है?", ["नास्तिक", "आस्तिक", "अज्ञेय", "सर्वज्ञ"], 1, "ईश्वर में विश्वास रखने वाला आस्तिक कहलाता है।", "Hard"),
        ("'आँख का तारा' मुहावरे का सही अर्थ क्या है?", ["आँख में दर्द", "बहुत प्यारा होना", "आसमान देखना", "गुस्सा होना"], 1, "'आँख का तारा' का अर्थ अत्यंत प्रिय होना है।", "Hard"),
        ("'कमल' का पर्यायवाची इनमें से कौन-सा नहीं है?", ["पंकज", "जलज", "नीरज", "दिनकर"], 3, "'दिनकर' सूर्य का पर्यायवाची है, कमल का नहीं।", "Hard"),
        ("'अमृत' का विलोम शब्द क्या है?", ["सुधा", "पीयूष", "विष", "जल"], 2, "'अमृत' का विलोम 'विष' होता है।", "Hard"),
    ],

    "Social Studies": [
        ("What is the capital of India?", ["Mumbai", "New Delhi", "Kolkata", "Chennai"], 1, "New Delhi is the capital of India.", "Easy"),
        ("Who is known as the Father of the Nation in India?", ["Jawaharlal Nehru", "Mahatma Gandhi", "Sardar Patel", "Subhas Chandra Bose"], 1, "Mahatma Gandhi is widely known by this title in India.", "Easy"),
        ("How many colours are in the Indian national flag?", ["Two", "Three", "Four", "Five"], 1, "The flag has three main colours: saffron, white and green.", "Easy"),
        ("Which is the largest continent?", ["Africa", "Europe", "Asia", "Australia"], 2, "Asia is the largest continent by area.", "Easy"),
        ("When did India become independent?", ["1942", "1945", "1947", "1950"], 2, "India became independent on 15 August 1947.", "Easy"),
        ("Which desert is mainly located in Rajasthan?", ["Sahara", "Gobi", "Thar", "Kalahari"], 2, "The Thar Desert covers much of western Rajasthan.", "Easy"),
        ("What is the capital of Madhya Pradesh?", ["Indore", "Jabalpur", "Bhopal", "Gwalior"], 2, "Bhopal is the capital of Madhya Pradesh.", "Easy"),
        ("Which ocean lies south of India?", ["Arctic Ocean", "Indian Ocean", "Pacific Ocean", "Southern Ocean"], 1, "The Indian Ocean lies south of India.", "Easy"),
        ("Which document is the supreme law of India?", ["The Constitution", "A school rulebook", "A newspaper", "A state budget"], 0, "The Constitution is the supreme law of India.", "Easy"),
        ("Which is the highest mountain above sea level?", ["K2", "Mount Everest", "Kangchenjunga", "Makalu"], 1, "Mount Everest is the highest mountain above sea level.", "Easy"),
        ("Where is the Taj Mahal located?", ["Delhi", "Agra", "Jaipur", "Lucknow"], 1, "The Taj Mahal is located in Agra.", "Easy"),

        ("Which is the longest river in India?", ["Yamuna", "Ganga", "Narmada", "Godavari"], 1, "The Ganga is commonly identified as India's longest river.", "Medium"),
        ("How many houses are there in the Indian Parliament?", ["One", "Two", "Three", "Four"], 1, "The Parliament has two houses: Lok Sabha and Rajya Sabha.", "Medium"),
        ("Which imaginary line divides Earth into north and south?", ["Tropic of Cancer", "Equator", "Prime Meridian", "Arctic Circle"], 1, "The Equator (0 degrees latitude) divides Earth into Northern and Southern Hemispheres.", "Medium"),
        ("Who wrote the Indian national anthem?", ["Bankim Chandra", "Rabindranath Tagore", "Sarojini Naidu", "Premchand"], 1, "Rabindranath Tagore wrote Jana Gana Mana.", "Medium"),
        ("When did the Constitution of India come into effect?", ["15 August 1947", "26 January 1950", "2 October 1950", "26 November 1949"], 1, "It came into effect on 26 January 1950.", "Medium"),
        ("Which movement began in 1942 in India?", ["Non-Cooperation", "Quit India Movement", "Swadeshi", "Civil Disobedience"], 1, "The Quit India Movement began in August 1942.", "Medium"),
        ("Who is associated with the slogan 'Jai Jawan Jai Kisan'?", ["Lal Bahadur Shastri", "Jawaharlal Nehru", "B. R. Ambedkar", "Bhagat Singh"], 0, "Lal Bahadur Shastri popularised this slogan.", "Medium"),
        ("Which line is the 0 degrees longitude reference?", ["Equator", "Prime Meridian", "Tropic of Capricorn", "International Date Line"], 1, "The Prime Meridian is at 0 degrees longitude.", "Medium"),
        ("How many states does India have?", ["26", "27", "28", "29"], 2, "India has 28 states and 8 Union Territories.", "Medium"),
        ("Who was the first President of India?", ["Dr Rajendra Prasad", "Dr APJ Abdul Kalam", "Sardar Patel", "Jawaharlal Nehru"], 0, "Dr Rajendra Prasad was India's first President.", "Medium"),

        ("What is the smallest continent?", ["Europe", "Antarctica", "Australia", "South America"], 2, "Australia is the smallest continent by land area.", "Hard"),
        ("What is the study of maps called?", ["Geology", "Cartography", "Biology", "Astronomy"], 1, "Cartography is the study and practice of mapmaking.", "Hard"),
        ("Who chaired the Drafting Committee of the Indian Constitution?", ["Dr Rajendra Prasad", "Dr B. R. Ambedkar", "Jawaharlal Nehru", "Sardar Patel"], 1, "Dr B. R. Ambedkar chaired the Drafting Committee.", "Hard"),
        ("Which is the largest Indian state by area?", ["Madhya Pradesh", "Maharashtra", "Rajasthan", "Uttar Pradesh"], 2, "Rajasthan is India's largest state by area.", "Hard"),
        ("Why are regions near the Equator warm year-round?", ["Closer to the Moon", "Direct overhead sunlight throughout the year", "No oceans nearby", "Slower spin"], 1, "Sunlight strikes near the Equator more directly across seasons.", "Hard"),
        ("Who is known as the 'Iron Man of India'?", ["Jawaharlal Nehru", "Sardar Vallabhbhai Patel", "Bhagat Singh", "Lal Bahadur Shastri"], 1, "Sardar Patel played a central role in unifying the nation.", "Hard"),
    ],

    "Information Technology": [
        ("What does CPU stand for?", ["Central Processing Unit", "Computer Power Unit", "Central Program Utility", "Control Processing User"], 0, "CPU stands for Central Processing Unit.", "Easy"),
        ("Which device is used to type?", ["Monitor", "Keyboard", "Speaker", "Printer"], 1, "A keyboard is used to enter text.", "Easy"),
        ("What is the brain of a computer?", ["Mouse", "CPU", "Monitor", "Speaker"], 1, "The CPU processes instructions.", "Easy"),
        ("Which one is an operating system?", ["Windows", "Google Chrome", "Python", "HTML"], 0, "Windows is an operating system.", "Easy"),
        ("What does Wi-Fi help devices do?", ["Connect wirelessly to a network", "Print without ink", "Increase screen size", "Charge faster"], 0, "Wi-Fi allows wireless network connections.", "Easy"),
        ("Which is a web browser?", ["Excel", "Chrome", "Windows", "Python"], 1, "Chrome is a web browser.", "Easy"),
        ("What is the full form of USB?", ["Universal Serial Bus", "United System Board", "Universal Storage Box", "User Service Base"], 0, "USB stands for Universal Serial Bus.", "Easy"),
        ("Which device displays visual output?", ["Keyboard", "Monitor", "Mouse", "Microphone"], 1, "A monitor displays visual output.", "Easy"),
        ("Which of these is an example of cloud storage?", ["Google Drive", "A paper notebook", "A pencil case", "A desk"], 0, "Google Drive is an online cloud storage service.", "Easy"),
        ("Which device moves the pointer on a desktop computer?", ["Mouse", "Printer", "Speaker", "Scanner"], 0, "A mouse controls the pointer.", "Easy"),

        ("What does URL mean?", ["Uniform Resource Locator", "Universal Reading Link", "User Record List", "United Resource Line"], 0, "A URL is the address of a resource on the internet.", "Medium"),
        ("What is RAM?", ["Permanent storage", "Temporary working memory", "A printer", "A web browser"], 1, "RAM stores data temporarily while programs are running.", "Medium"),
        ("What does HTML help create?", ["Web pages", "Computer chips", "Batteries", "Printers"], 0, "HTML structures content on web pages.", "Medium"),
        ("What is a strong password?", ["123456", "Your name", "A long, unique combination", "password"], 2, "A long, unique password is harder to guess.", "Medium"),
        ("What does PDF stand for?", ["Portable Document Format", "Personal Data File", "Printed Document Folder", "Program Design Format"], 0, "PDF stands for Portable Document Format.", "Medium"),
        ("What is malware?", ["Malicious software", "A monitor type", "A safe website", "A keyboard shortcut"], 0, "Malware is software designed to cause harm or unwanted activity.", "Medium"),
        ("What is a backup?", ["An extra copy of data", "A broken file", "A computer virus", "A screen setting"], 0, "A backup is a copy kept in case original data is lost.", "Medium"),
        ("Which number system uses only 0 and 1?", ["Decimal", "Binary", "Roman", "Hexadecimal"], 1, "Binary uses two digits: 0 and 1.", "Medium"),
        ("What is an algorithm?", ["A step-by-step method", "A computer screen", "A type of cable", "A printer"], 0, "An algorithm is a sequence of steps for solving a problem.", "Medium"),

        ("What is phishing?", ["A fishing game", "A trick to steal information", "A computer screen", "A programming language"], 1, "Phishing tricks people into sharing sensitive or private information.", "Hard"),
        ("What does two-factor authentication add?", ["A second verification step", "A bigger screen", "More storage", "A faster keyboard"], 0, "2FA adds a second verification check beyond your password.", "Hard"),
        ("What does HTTPS provide over HTTP?", ["Encrypted connection", "Offline browsing", "No images", "Faster monitor"], 0, "HTTPS encrypts data transmitted between browser and server.", "Hard"),
        ("What is the role of an IP address?", ["Identifies a device on a network", "Measures brightness", "Stores bookmarks", "Prevents overheating"], 0, "An IP address identifies a network interface so packets can be routed.", "Hard"),
        ("What does LAN stand for?", ["Local Area Network", "Large Access Node", "Long Active Network", "Linked Application Number"], 0, "A LAN connects devices within a limited local area.", "Hard"),
    ],

    "General Knowledge": [
        ("Which is the largest animal on Earth?", ["Elephant", "Blue whale", "Giraffe", "Shark"], 1, "The blue whale is the largest known animal.", "Easy"),
        ("How many days are in a leap year?", ["365", "366", "364", "360"], 1, "A leap year has 366 days.", "Easy"),
        ("Which is the fastest land animal?", ["Lion", "Horse", "Cheetah", "Tiger"], 2, "The cheetah is the fastest land animal.", "Easy"),
        ("Which planet is closest to the Sun?", ["Venus", "Earth", "Mercury", "Mars"], 2, "Mercury is the closest planet to the Sun.", "Easy"),
        ("How many players are on a cricket team on the field?", ["9", "10", "11", "12"], 2, "A cricket team has 11 players on the field.", "Easy"),
        ("Which instrument measures temperature?", ["Barometer", "Thermometer", "Compass", "Ruler"], 1, "A thermometer measures temperature.", "Easy"),
        ("Which sport uses a shuttlecock?", ["Football", "Badminton", "Tennis", "Hockey"], 1, "Badminton is played with a shuttlecock.", "Easy"),
        ("Which country is famous for the pyramids of Giza?", ["India", "Egypt", "Japan", "Brazil"], 1, "The pyramids of Giza are in Egypt.", "Easy"),
        ("How many colours are traditionally named in a rainbow?", ["Five", "Six", "Seven", "Eight"], 2, "The traditional list names seven rainbow colours.", "Easy"),
        ("Which is the national animal of India?", ["Lion", "Bengal tiger", "Elephant", "Leopard"], 1, "The Bengal tiger is India's national animal.", "Easy"),
        ("Which planet is famous for its prominent rings?", ["Mars", "Saturn", "Mercury", "Venus"], 1, "Saturn is famous for its ring system.", "Easy"),
        ("How many minutes are in one hour?", ["30", "45", "60", "100"], 2, "One hour contains 60 minutes.", "Easy"),

        ("Which is the largest ocean?", ["Atlantic", "Indian", "Arctic", "Pacific"], 3, "The Pacific Ocean is the largest ocean.", "Medium"),
        ("What is the currency of Japan?", ["Dollar", "Yen", "Euro", "Rupee"], 1, "Japan uses the Japanese yen.", "Medium"),
        ("How many sides does a hexagon have?", ["Five", "Six", "Seven", "Eight"], 1, "A hexagon has six sides.", "Medium"),
        ("Which bird is famous for its ability to mimic speech?", ["Eagle", "Parrot", "Penguin", "Ostrich"], 1, "Parrots can imitate many sounds, including human speech.", "Medium"),
        ("Which is the smallest prime number?", ["0", "1", "2", "3"], 2, "2 is the smallest prime number and the only even prime.", "Medium"),
        ("How many bones are usually in an adult human body?", ["106", "206", "306", "406"], 1, "An adult human skeleton usually has 206 bones.", "Medium"),
        ("Which metal is liquid at room temperature?", ["Iron", "Mercury", "Copper", "Aluminium"], 1, "Mercury is liquid at ordinary room temperature.", "Medium"),
        ("Which is the largest hot desert in the world?", ["Gobi", "Sahara", "Thar", "Kalahari"], 1, "The Sahara is the world's largest hot desert.", "Medium"),
        ("Which country is called the Land of the Rising Sun?", ["China", "Japan", "India", "Thailand"], 1, "Japan is commonly called the Land of the Rising Sun.", "Medium"),
        ("How many continents are there?", ["5", "6", "7", "8"], 2, "There are seven commonly recognised continents.", "Medium"),
        ("Which is the largest country by land area?", ["China", "Canada", "Russia", "USA"], 2, "Russia is the largest country by land area.", "Medium"),
        ("Which is the national flower of India?", ["Rose", "Lotus", "Sunflower", "Lily"], 1, "The lotus is India's national flower.", "Medium"),

        ("Which is the largest internal organ in the human body?", ["Heart", "Liver", "Brain", "Lung"], 1, "The liver is the largest internal organ.", "Hard"),
        ("Which instrument measures atmospheric air pressure?", ["Thermometer", "Barometer", "Anemometer", "Hygrometer"], 1, "A barometer measures air pressure.", "Hard"),
        ("Which gas do humans exhale in higher concentration than inhaled?", ["Nitrogen", "Oxygen", "Carbon dioxide", "Argon"], 2, "Cellular respiration increases carbon dioxide in exhaled air.", "Hard"),
        ("Which tournament is played on grass courts at Wimbledon?", ["Football", "Tennis", "Cricket", "Hockey"], 1, "Wimbledon is a famous tennis tournament.", "Hard"),
        ("How many sides does an octagon have?", ["6", "7", "8", "9"], 2, "An octagon has eight sides.", "Hard"),
    ],
}


def _deduplicate_bank(raw_bank):
    """Ensure no duplicate question texts exist inside the same subject."""
    clean_bank = {}
    for subject, items in raw_bank.items():
        seen = set()
        deduped = []
        for q in items:
            key = q[0].strip().lower()
            if key not in seen:
                seen.add(key)
                deduped.append(q)
        clean_bank[subject] = deduped
    return clean_bank


BANK = _deduplicate_bank(RAW_BANK)


EXTRA_FACTS = {
    "Maths": [
        ("Prime number", "a number greater than 1 with exactly two factors"),
        ("Fraction", "a part of a whole written as a numerator over a denominator"),
        ("Perimeter", "the total distance around a shape"),
        ("Area", "the amount of surface covered by a shape"),
        ("Mean", "the sum of values divided by the number of values"),
        ("Percentage", "a number represented out of 100"),
        ("Integer", "a positive or negative whole number or zero"),
        ("Decimal", "a number containing a whole part and a fractional part"),
        ("Ratio", "a comparison of two quantities by division"),
        ("Angle", "a measure of rotation between two rays"),
        ("Variable", "a symbol representing an unknown or changeable value"),
        ("Equation", "a statement showing two expressions are equal"),
        ("Multiple", "the product of a number and an integer"),
        ("Factor", "a number that divides another number exactly"),
        ("Polygon", "a closed flat shape made from line segments"),
        ("Parallel lines", "lines in the same plane that never meet"),
        ("Square root", "a value that gives the original number when multiplied by itself"),
        ("Probability", "a measure of how likely an event is"),
        ("Cube", "a number multiplied by itself three times"),
        ("Symmetry", "a balanced arrangement where matching parts mirror each other"),
        ("Numerator", "the top number in a fraction"),
        ("Denominator", "the bottom number in a fraction"),
        ("Circumference", "the distance around a circle"),
        ("Diameter", "a line across a circle through its centre"),
        ("Median", "the middle value in an ordered set of numbers"),
    ],
    "Science": [
        ("Photosynthesis", "the process plants use to make food using sunlight"),
        ("Evaporation", "a liquid changing into a gas"),
        ("Gravity", "the force that attracts objects towards Earth's centre"),
        ("Friction", "a force that opposes motion between surfaces"),
        ("Mitochondria", "organelles that release usable energy in cells"),
        ("Chlorophyll", "the green pigment that helps plants absorb light"),
        ("Condensation", "water vapour changing into liquid"),
        ("Nucleus", "the control centre of a cell"),
        ("Atom", "the smallest unit of an element"),
        ("Magnet", "an object that produces a magnetic field"),
        ("Oxygen", "the gas needed for aerobic human respiration"),
        ("Carbon dioxide", "the gas plants use during photosynthesis"),
        ("Solid", "a state of matter with a fixed shape and volume"),
        ("Liquid", "a state of matter with fixed volume but variable shape"),
        ("Gas", "a state of matter with neither fixed shape nor volume"),
        ("Ecosystem", "a community of organisms interacting with their environment"),
        ("Heat", "energy transferred because of a temperature difference"),
        ("Reflection", "light bouncing from a surface"),
        ("Refraction", "light bending when it crosses into another medium"),
        ("Pollination", "transfer of pollen that enables plant reproduction"),
        ("Habitat", "the natural home of a plant or animal"),
        ("Food chain", "a sequence showing how energy passes between organisms"),
        ("Conductor", "a material that allows heat or electricity to pass through it"),
        ("Renewable energy", "energy from sources that are naturally replenished"),
        ("Sound wave", "a vibration that travels through a medium and can be heard"),
    ],
    "Coding": [
        ("Variable", "a named location used to store data"),
        ("Function", "a reusable named block of code"),
        ("Loop", "a structure that repeats instructions"),
        ("List", "an ordered collection of values"),
        ("String", "text stored as a sequence of characters"),
        ("Integer", "a whole-number data type"),
        ("Boolean", "a value that is either true or false"),
        ("Dictionary", "a collection of key-value pairs"),
        ("Set", "a collection containing unique values"),
        ("Tuple", "an ordered and immutable collection"),
        ("Algorithm", "a step-by-step method for solving a problem"),
        ("Debugging", "finding and fixing errors in a program"),
        ("Conditional", "code that runs based on a condition"),
        ("Break", "a statement that exits a loop immediately"),
        ("Continue", "a statement that skips to the next loop iteration"),
        ("Return", "a statement that sends a value out of a function"),
        ("Module", "a file or unit that provides reusable code"),
        ("Exception", "an unexpected runtime event"),
        ("Comment", "text that explains code but is not executed"),
        ("Index", "a position used to access an item"),
        ("Syntax", "the rules for writing valid code in a language"),
        ("Parameter", "a named input listed in a function definition"),
        ("Argument", "a value supplied to a function when it is called"),
        ("Recursion", "when a function calls itself to solve a smaller problem"),
        ("API", "a set of rules that lets software communicate with other software"),
    ],
    "Artificial Intelligence": [
        ("Machine learning", "a system that improves patterns from data"),
        ("Training data", "examples used to teach a model"),
        ("Model", "a learned system that makes predictions or generates output"),
        ("Algorithm", "rules or methods used to solve a task"),
        ("Neural network", "layers of connected mathematical units"),
        ("Computer vision", "AI that interprets images or video"),
        ("Natural language processing", "AI that understands or creates human language"),
        ("Chatbot", "a system designed to conduct text or voice conversations"),
        ("Prompt", "instructions or input given to a generative model"),
        ("Hallucination", "a confident but false or unsupported AI output"),
        ("Overfitting", "a model learning training details instead of general patterns"),
        ("Bias", "a systematic unfair skew in data or system results"),
        ("Supervised learning", "learning from data that includes known answers"),
        ("Unsupervised learning", "finding patterns in data without known answers"),
        ("Reinforcement learning", "learning through rewards and penalties"),
        ("Dataset", "an organized collection used for AI work"),
        ("Accuracy", "the proportion of predictions that are correct"),
        ("Generative AI", "AI that creates text, images, audio or other content"),
        ("Automation", "using technology to perform repeated tasks"),
        ("Responsible AI", "developing systems with fairness, privacy and safety"),
        ("Classifier", "a model that assigns an item to a category"),
        ("Recommendation system", "a tool that suggests items based on patterns or preferences"),
        ("Data privacy", "protecting personal information from misuse or unwanted access"),
        ("AI ethics", "principles for designing and using AI responsibly"),
        ("Speech recognition", "technology that turns spoken words into computer-readable text"),
    ],
    "English": [
        ("Noun", "a word that names a person, place, thing or idea"),
        ("Verb", "a word that expresses an action or state"),
        ("Adjective", "a word that describes a noun"),
        ("Adverb", "a word that describes how, when or where an action occurs"),
        ("Pronoun", "a word used instead of a noun"),
        ("Conjunction", "a word that joins words or clauses"),
        ("Preposition", "a word showing place, direction or relationship"),
        ("Synonym", "a word with a meaning similar to another word"),
        ("Antonym", "a word with an opposite meaning"),
        ("Metaphor", "a direct comparison that does not use like or as"),
        ("Simile", "a comparison using like or as"),
        ("Alliteration", "repeated initial sounds in nearby words"),
        ("Hyperbole", "deliberate exaggeration"),
        ("Personification", "giving human qualities to a non-human thing"),
        ("Onomatopoeia", "a word that imitates a sound"),
        ("Dialogue", "a conversation between characters"),
        ("Narrator", "the voice that tells a story"),
        ("Clause", "a group of words containing a subject and verb"),
        ("Prefix", "letters added to the beginning of a word"),
        ("Suffix", "letters added to the end of a word"),
        ("Homophone", "a word that sounds like another word but has a different meaning"),
        ("Punctuation", "marks that help make the meaning of writing clear"),
        ("Paragraph", "a group of sentences about one main idea"),
        ("Subject", "the part of a sentence that tells who or what it is about"),
        ("Predicate", "the part of a sentence that tells what the subject does or is"),
    ],
    "Hindi": [
        ("संज्ञा", "किसी व्यक्ति, स्थान, वस्तु या भाव के नाम को कहते हैं"),
        ("सर्वनाम", "संज्ञा के स्थान पर आने वाले शब्द"),
        ("विशेषण", "संज्ञा या सर्वनाम की विशेषता बताने वाला शब्द"),
        ("क्रिया", "कार्य, अवस्था या गति बताने वाला शब्द"),
        ("विलोम", "किसी शब्द के विपरीत अर्थ देने वाला शब्द"),
        ("पर्यायवाची", "समान अर्थ रखने वाला शब्द"),
        ("बहुवचन", "एक से अधिक वस्तु या व्यक्ति का रूप"),
        ("एकवचन", "केवल एक व्यक्ति या वस्तु का रूप"),
        ("मुहावरा", "विशेष अर्थ देने वाला चलित शब्दसमूह"),
        ("लोकोक्ति", "लोक में प्रसिद्ध संक्षिप्त नीति-वाक्य"),
        ("वाक्य", "पूर्ण अर्थ देने वाले शब्दों का क्रम"),
        ("अलंकार", "काव्य को सुंदर बनाने की विशेष शैली"),
        ("उपसर्ग", "शब्द के आरंभ में जुड़ने वाला शब्दांश"),
        ("प्रत्यय", "शब्द के अंत में जुड़ने वाला शब्दांश"),
        ("कारक", "क्रिया से संज्ञा का संबंध बताने वाला रूप"),
        ("लिंग", "पुल्लिंग या स्त्रीलिंग जैसे शब्द का रूप"),
        ("वचन", "एकवचन या बहुवचन का संकेत"),
        ("काल", "क्रिया के होने के समय को बताने वाला रूप"),
        ("काव्य", "भाषा की लय और भाव से रचित रचना"),
        ("अनुच्छेद", "विचारों का छोटा सुव्यवस्थित परिच्छेद"),
        ("संधि", "दो वर्णों के मेल से होने वाला ध्वनि परिवर्तन"),
        ("समास", "दो या अधिक शब्दों को मिलाकर बना संक्षिप्त शब्द"),
        ("विराम चिह्न", "लिखते समय ठहराव और भाव बताने वाले चिह्न"),
        ("तत्सम", "संस्कृत से बिना बदलाव के हिंदी में आया शब्द"),
        ("तद्भव", "समय के साथ बदलकर संस्कृत से हिंदी में आया शब्द"),
    ],
    "Social Studies": [
        ("Latitude", "the angular distance north or south of the Equator"),
        ("Longitude", "the angular distance east or west of the Prime Meridian"),
        ("Equator", "the imaginary line dividing Earth into two hemispheres"),
        ("Prime Meridian", "the 0-degree longitude reference line"),
        ("Government", "the system that manages public affairs"),
        ("Democracy", "a system in which people elect representatives"),
        ("Constitution", "the fundamental rules and principles of a country"),
        ("Republic", "a state with a publicly chosen or elected head"),
        ("Climate", "long-term patterns of weather"),
        ("Weather", "day-to-day atmospheric conditions"),
        ("Map", "a visual representation of an area"),
        ("Cartography", "the study and making of maps"),
        ("Continent", "one of Earth's major large land areas"),
        ("Ocean", "a vast body of salt water"),
        ("Population", "the number of people living in an area"),
        ("Migration", "movement of people from one place to another"),
        ("Agriculture", "cultivation of crops and raising livestock"),
        ("Industry", "organized production of goods or services"),
        ("Resource", "a useful natural or human-made supply"),
        ("Citizenship", "membership and legal rights in a nation"),
        ("Erosion", "the wearing away of land by water, wind or ice"),
        ("Trade", "the buying, selling or exchange of goods and services"),
        ("Urbanization", "the growth of towns and cities as people move to them"),
        ("Monument", "a structure built to remember a person or important event"),
        ("Renewable resource", "a natural supply that can be replaced over time"),
    ],
    "Information Technology": [
        ("CPU", "the component that processes instructions"),
        ("RAM", "temporary working memory used by running programs"),
        ("ROM", "memory that retains essential stored instructions"),
        ("Hard drive", "a storage device for long-term data"),
        ("Operating system", "software that manages hardware and applications"),
        ("URL", "the address of a resource on the internet"),
        ("Browser", "software used to access web pages"),
        ("Firewall", "a system that controls network traffic"),
        ("Malware", "software designed to cause harm or unwanted activity"),
        ("Phishing", "a trick intended to steal private information"),
        ("Cloud storage", "data storage provided through networked servers"),
        ("Encryption", "encoding data so only authorized users can read it"),
        ("Backup", "an extra copy of data for recovery"),
        ("IP address", "a number that identifies a device on a network"),
        ("Router", "a device that directs network traffic"),
        ("LAN", "a network covering a local limited area"),
        ("Bandwidth", "the capacity of a communication link"),
        ("Database", "an organized collection of stored data"),
        ("Password", "a secret credential used for authentication"),
        ("Update", "new code or data that improves or repairs software"),
        ("Modem", "a device that connects a network to an internet service"),
        ("Server", "a computer or program that provides services to other devices"),
        ("Hardware", "the physical parts of a computer system"),
        ("Software", "programs and instructions that run on a computer"),
        ("Two-factor authentication", "a sign-in method that uses two verification steps"),
    ],
    "General Knowledge": [
        ("Blue whale", "the largest animal known on Earth"),
        ("Cheetah", "the fastest land animal"),
        ("Mount Everest", "the highest mountain above sea level"),
        ("Pacific Ocean", "the largest ocean on Earth"),
        ("Mercury", "the closest planet to the Sun"),
        ("Jupiter", "the largest planet in the solar system"),
        ("Olympics", "an international multi-sport event"),
        ("Cricket", "a bat-and-ball team sport with international tournaments"),
        ("Hockey", "a team sport played with sticks and a ball or puck"),
        ("Chess", "a strategy board game played by two players"),
        ("Oxygen", "the gas essential for aerobic human breathing"),
        ("Earth", "the planet that humans live on"),
        ("Sun", "the star at the centre of the solar system"),
        ("Asia", "the largest continent by area"),
        ("Australia", "the smallest continent by area"),
        ("India", "a country in South Asia"),
        ("Delhi", "the national capital territory of India"),
        ("Compass", "an instrument that shows direction"),
        ("Telescope", "an instrument used to view distant objects"),
        ("Thermometer", "an instrument used to measure temperature"),
        ("Saturn", "a planet famous for its bright rings"),
        ("Moon", "Earth's natural satellite"),
        ("Sahara", "the largest hot desert on Earth"),
        ("Hour", "a unit of time equal to 60 minutes"),
        ("Seven continents", "the commonly taught count of Earth's continents"),
    ],
}


# Remove any exact question text that appears in more than one subject.
_GLOBAL_QUESTION_KEYS = set()
for _dedupe_subject in SUBJECTS:
    _dedupe_unique = []
    for _dedupe_question in BANK[_dedupe_subject]:
        _dedupe_key = _dedupe_question[0].strip().lower()
        if _dedupe_key not in _GLOBAL_QUESTION_KEYS:
            _GLOBAL_QUESTION_KEYS.add(_dedupe_key)
            _dedupe_unique.append(_dedupe_question)
    BANK[_dedupe_subject] = _dedupe_unique


def load_static_question_bank():
    with open(QUESTION_BANK_FILE, "r", encoding="utf-8") as question_file:
        supplemental_bank = json.load(question_file)
    if not isinstance(supplemental_bank, dict) or set(supplemental_bank) != set(SUBJECTS):
        raise RuntimeError("The static question bank must contain every subject exactly once.")

    for subject in SUBJECTS:
        records = supplemental_bank[subject]
        if not isinstance(records, list):
            raise RuntimeError(f"The static question bank for {subject} must be a list.")
        for record in records:
            if not isinstance(record, list) or len(record) != 5:
                raise RuntimeError(f"The static question bank has an invalid record for {subject}.")
            question, options, correct_index, explanation, difficulty = record
            if not isinstance(options, list):
                raise RuntimeError(f"The options for a static {subject} question must be a list.")
            question_key = str(question).strip().casefold()
            duplicate_location = None
            for existing_subject in SUBJECTS:
                duplicate_index = next(
                    (
                        index for index, existing_question in enumerate(BANK[existing_subject])
                        if existing_question[0].strip().casefold() == question_key
                    ),
                    None,
                )
                if duplicate_index is not None:
                    duplicate_location = (existing_subject, duplicate_index)
                    break
            if duplicate_location is not None:
                existing_subject, duplicate_index = duplicate_location
                del BANK[existing_subject][duplicate_index]
            BANK[subject].append((
                question,
                options,
                correct_index,
                explanation,
                difficulty,
            ))


load_static_question_bank()


def validate_question_bank():
    """Check every bank entry before a game is allowed to start."""
    errors = []
    seen_in_app = set()

    for subject in SUBJECTS:
        subject_seen = set()
        for question_data in BANK[subject]:
            if not isinstance(question_data, tuple) or len(question_data) != 5:
                errors.append(f"{subject}: invalid question format")
                continue

            question, options, correct_index, explanation, difficulty = question_data
            question_key = str(question).strip().lower()
            if not question_key:
                errors.append(f"{subject}: empty question")
            if question_key in subject_seen or question_key in seen_in_app:
                errors.append(f"{subject}: duplicate question text")
            subject_seen.add(question_key)
            seen_in_app.add(question_key)

            if not isinstance(options, (list, tuple)) or len(options) != 4:
                errors.append(f"{subject}: '{question}' does not have exactly four options")
            elif len(set(str(option).strip().lower() for option in options)) != 4:
                errors.append(f"{subject}: '{question}' has repeated options")

            if not isinstance(correct_index, int) or not 0 <= correct_index < 4:
                errors.append(f"{subject}: '{question}' has an invalid correct index")
            if not isinstance(explanation, str) or not explanation.strip():
                errors.append(f"{subject}: '{question}' has no explanation")
            if difficulty not in ("Easy", "Medium", "Hard"):
                errors.append(f"{subject}: '{question}' has an invalid difficulty")

    if errors:
        raise RuntimeError("Question bank integrity error: " + errors[0])


validate_question_bank()


def play_tones(tones):
    """Play a short, non-blocking tone sequence on Windows."""
    if winsound is None or not SOUND_EFFECTS_ENABLED:
        return

    def play():
        for frequency, duration in tones:
            winsound.Beep(frequency, duration)

    Thread(target=play, daemon=True).start()


def play_correct_answer_sound():
    play_tones([
        (523, 90),
        (659, 90),
        (784, 120),
        (1047, 220),
        (784, 80),
        (1047, 260),
    ])


def play_incorrect_answer_sound():
    play_tones([
        (392, 120),
        (330, 160),
        (294, 220),
    ])


def play_timer_tick():
    if (
        winsound is None
        or not SOUND_EFFECTS_ENABLED
        or not os.path.isfile(TIMER_TICK_FILE)
    ):
        return
    winsound.PlaySound(
        TIMER_TICK_FILE,
        winsound.SND_FILENAME | winsound.SND_ASYNC,
    )


def format_explanation(explanation, correct_answer, width=68, max_lines=5):
    explanation = explanation.strip()
    if not explanation:
        explanation = f"The correct answer is {correct_answer} because it best answers the question."

    lines = textwrap.wrap(explanation, width=width) or [
        f"The correct answer is {correct_answer}."
    ]
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(" .") + "..."
    return "\n".join(lines)


def default_scores():
    return {
        "coins": 0,
        "xp": 0,
        "login_streak": 0,
        "last_login_date": "",
        "best_score": 0,
        "games": 0,
        "best_streak": 0,
        "hints_used": 0,
        "fusions": 0,
        "fusion_wins": 0,
        "fusion_best": 0,
        "adaptive_runs": 0,
        "adaptive_wins": 0,
        "shield": 0,
        "academy_games": 0,
        "academy_best": 0,
        "academy_cards": 0,
        "mission_date": date.today().isoformat(),
        "mission_correct": 0,
        "mission_target": 15,
        "mission_reward_claimed": False,
        "bookmarks": [],
        "echo_questions": [],
        "creator_questions": [],
        "played_questions": [],
        "topic_mastery": {},
        "subject_streaks": {},
        "confidence": {
            "sure_correct": 0,
            "sure_wrong": 0,
            "unsure_correct": 0,
            "unsure_wrong": 0,
        },
        "history": [],
        "active_days": [],
        "theme": "Midnight",
        "font_scale": 1.0,
        "sound_effects": True,
        "pilot_inventory": ["Nova"],
        "equipped_pilot": "Nova",
        "daily_contracts": {
            "date": date.today().isoformat(),
            "correct_answers": 0,
            "completed_quizzes": 0,
            "high_score_quizzes": 0,
            "claimed": [],
        },
        "campaign": {
            "unlocked_stage": 0,
            "stage_stars": [0] * len(CAMPAIGN_STAGES),
            "relics": [],
            "completed_100": [],
        },
    }


def normalize_scores(data):
    if not isinstance(data, dict):
        raise ValueError("Progress data must be a JSON object.")

    normalized = default_scores()
    numeric_keys = (
        "coins", "xp", "login_streak", "best_score", "games", "best_streak", "hints_used",
        "fusions", "fusion_wins", "fusion_best", "adaptive_runs",
        "adaptive_wins", "shield", "academy_games", "academy_best",
        "academy_cards", "mission_correct", "mission_target",
    )
    for key in numeric_keys:
        value = data.get(key, normalized[key])
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            continue
        if isinstance(value, float) and not math.isfinite(value):
            continue
        normalized[key] = value

    normalized["coins"] = min(
        1_000_000_000,
        max(0, round(float(min(1_000_000_000, normalized["coins"])), 1)),
    )
    for key in (
        "xp", "login_streak", "games", "best_streak", "hints_used", "fusions",
        "fusion_wins", "adaptive_runs", "adaptive_wins", "academy_games",
        "academy_cards", "mission_correct",
    ):
        normalized[key] = min(1_000_000_000, max(0, int(normalized[key])))
    for key in ("best_score", "fusion_best"):
        normalized[key] = min(100, max(0, int(normalized[key])))
    normalized["shield"] = min(3, max(0, int(normalized["shield"])))
    normalized["academy_best"] = min(100, max(0, int(normalized["academy_best"])))
    normalized["mission_target"] = min(100, max(1, int(normalized["mission_target"])))
    normalized["login_streak"] = min(3650, normalized["login_streak"])
    last_login_date = data.get("last_login_date")
    normalized["last_login_date"] = (
        last_login_date
        if isinstance(last_login_date, str)
        else ""
    )
    reward_claimed = data.get("mission_reward_claimed", False)
    normalized["mission_reward_claimed"] = (
        reward_claimed if isinstance(reward_claimed, bool) else False
    )

    saved_mission_date = data.get("mission_date")
    if isinstance(saved_mission_date, str) and saved_mission_date == date.today().isoformat():
        normalized["mission_date"] = saved_mission_date
        normalized["mission_correct"] = min(
            normalized["mission_target"],
            normalized["mission_correct"],
        )
    else:
        normalized["mission_date"] = date.today().isoformat()
        normalized["mission_correct"] = 0
        normalized["mission_reward_claimed"] = False

    bookmarks = data.get("bookmarks", [])
    if isinstance(bookmarks, list):
        seen_bookmarks = set()
        for item in bookmarks:
            if not isinstance(item, dict):
                continue
            subject = item.get("subject")
            question = item.get("question")
            options = item.get("options")
            answer = item.get("answer")
            explanation = item.get("explanation")
            difficulty = item.get("difficulty")
            if (
                subject not in SUBJECTS
                or not isinstance(question, str)
                or not question.strip()
                or not isinstance(options, list)
                or len(options) != 4
                or not all(isinstance(option, str) for option in options)
                or len({option.strip().casefold() for option in options}) != 4
                or not isinstance(answer, int)
                or isinstance(answer, bool)
                or not 0 <= answer < 4
                or not isinstance(explanation, str)
                or difficulty not in ("Easy", "Medium", "Hard")
            ):
                continue
            key = question.strip().casefold()
            if key not in seen_bookmarks:
                seen_bookmarks.add(key)
                normalized["bookmarks"].append({
                    "subject": subject,
                    "question": question.strip(),
                    "options": options,
                    "answer": answer,
                    "explanation": explanation,
                    "difficulty": difficulty,
                })

    echo_questions = data.get("echo_questions", [])
    if isinstance(echo_questions, list):
        seen_echo_questions = set()
        for item in echo_questions:
            if not isinstance(item, dict):
                continue
            subject = item.get("subject")
            question = item.get("question")
            options = item.get("options")
            answer = item.get("answer")
            explanation = item.get("explanation")
            difficulty = item.get("difficulty")
            if (
                subject not in SUBJECTS
                or not isinstance(question, str)
                or not question.strip()
                or not isinstance(options, list)
                or len(options) != 4
                or not all(isinstance(option, str) for option in options)
                or len({option.strip().casefold() for option in options}) != 4
                or not isinstance(answer, int)
                or isinstance(answer, bool)
                or not 0 <= answer < 4
                or not isinstance(explanation, str)
                or difficulty not in ("Easy", "Medium", "Hard")
            ):
                continue
            key = question.strip().casefold()
            if key not in seen_echo_questions:
                seen_echo_questions.add(key)
                normalized["echo_questions"].append({
                    "subject": subject,
                    "question": question.strip(),
                    "options": options,
                    "answer": answer,
                    "explanation": explanation,
                    "difficulty": difficulty,
                })
        normalized["echo_questions"] = normalized["echo_questions"][-500:]

    creator_questions = data.get("creator_questions", [])
    if isinstance(creator_questions, list):
        seen_creator_questions = set()
        for item in creator_questions[:MAX_CUSTOM_QUESTIONS]:
            try:
                question = validate_creator_question(item)
            except ValueError:
                continue
            key = (
                question["pack"].casefold(),
                question["question"].casefold(),
            )
            if key not in seen_creator_questions:
                seen_creator_questions.add(key)
                normalized["creator_questions"].append(question)

    played_questions = data.get("played_questions", [])
    if isinstance(played_questions, list):
        normalized["played_questions"] = list(dict.fromkeys(
            question.strip().casefold()
            for question in played_questions
            if isinstance(question, str) and question.strip()
        ))[-1_000_000:]

    mastery = data.get("topic_mastery", {})
    if isinstance(mastery, dict):
        for subject in SUBJECTS:
            subject_data = mastery.get(subject, {})
            if not isinstance(subject_data, dict):
                continue
            normalized["topic_mastery"][subject] = {}
            for level in ("Easy", "Medium", "Hard"):
                counts = subject_data.get(level, {})
                if isinstance(counts, dict):
                    attempted = counts.get("attempted", 0)
                    correct = counts.get("correct", 0)
                    if (
                        isinstance(attempted, int)
                        and not isinstance(attempted, bool)
                        and isinstance(correct, int)
                        and not isinstance(correct, bool)
                        and attempted >= 0
                        and 0 <= correct <= attempted
                    ):
                        normalized["topic_mastery"][subject][level] = {
                            "attempted": min(1_000_000_000, attempted),
                            "correct": min(1_000_000_000, correct),
                        }

    streaks = data.get("subject_streaks", {})
    if isinstance(streaks, dict):
        normalized["subject_streaks"] = {
            subject: min(1_000_000_000, max(0, int(streaks.get(subject, 0))))
            for subject in SUBJECTS
            if isinstance(streaks.get(subject, 0), int)
            and not isinstance(streaks.get(subject, 0), bool)
        }

    confidence = data.get("confidence", {})
    if isinstance(confidence, dict):
        normalized["confidence"] = {
            key: min(1_000_000_000, max(0, int(confidence.get(key, 0))))
            for key in (
                "sure_correct",
                "sure_wrong",
                "unsure_correct",
                "unsure_wrong",
            )
            if isinstance(confidence.get(key, 0), int)
            and not isinstance(confidence.get(key, 0), bool)
        }
        for key in ("sure_correct", "sure_wrong", "unsure_correct", "unsure_wrong"):
            normalized["confidence"].setdefault(key, 0)

    history = data.get("history", [])
    if isinstance(history, list):
        for item in history[-100:]:
            if not isinstance(item, dict):
                continue
            day = item.get("date")
            mode = item.get("mode")
            accuracy = item.get("accuracy")
            subjects = item.get("subjects", [])
            correct_count = item.get("correct", 0)
            total_count = item.get("total", 0)
            duration = item.get("duration_seconds", 0)
            if (
                not isinstance(day, str)
                or not isinstance(mode, str)
                or mode not in (
                    "Quiz", "Fusion", "Adaptive", "Custom", "Bookmarks", "Echo",
                    "Campaign", "Creator",
                )
                or not isinstance(accuracy, (int, float))
                or isinstance(accuracy, bool)
                or not 0 <= accuracy <= 100
                or (isinstance(accuracy, float) and not math.isfinite(accuracy))
                or not isinstance(subjects, list)
                or not all(subject in SUBJECTS for subject in subjects)
                or not isinstance(correct_count, int)
                or isinstance(correct_count, bool)
                or not isinstance(total_count, int)
                or isinstance(total_count, bool)
                or not 0 <= correct_count <= total_count
                or not isinstance(duration, int)
                or isinstance(duration, bool)
                or duration < 0
            ):
                continue
            try:
                date.fromisoformat(day)
            except ValueError:
                continue
            normalized["history"].append({
                "date": day,
                "mode": mode,
                "subjects": list(subjects),
                "accuracy": float(accuracy),
                "duration_seconds": duration,
                "correct": correct_count,
                "total": total_count,
                "reflection": (
                    item.get("reflection")
                    if item.get("reflection") in ("unsure", "sure")
                    else None
                ),
            })

    active_days = data.get("active_days", [])
    if isinstance(active_days, list):
        valid_days = []
        for active_day in active_days:
            if isinstance(active_day, str):
                try:
                    date.fromisoformat(active_day)
                    valid_days.append(active_day)
                except ValueError:
                    continue
        normalized["active_days"] = sorted(set(valid_days))[-366:]

    theme = data.get("theme")
    if theme in ("Midnight", "High Contrast", "Ocean"):
        normalized["theme"] = theme
    font_scale = data.get("font_scale")
    if isinstance(font_scale, (int, float)) and not isinstance(font_scale, bool):
        if 0.8 <= font_scale <= 1.4 and (
            isinstance(font_scale, int) or math.isfinite(font_scale)
        ):
            normalized["font_scale"] = min(1.4, max(0.8, float(font_scale)))
    sound_effects = data.get("sound_effects", True)
    normalized["sound_effects"] = (
        sound_effects if isinstance(sound_effects, bool) else True
    )
    campaign = data.get("campaign", {})
    if isinstance(campaign, dict):
        unlocked_stage = campaign.get("unlocked_stage", 0)
        if isinstance(unlocked_stage, int) and not isinstance(unlocked_stage, bool):
            normalized["campaign"]["unlocked_stage"] = min(
                len(CAMPAIGN_STAGES) - 1,
                max(0, unlocked_stage),
            )
        stage_stars = campaign.get("stage_stars", [])
        if isinstance(stage_stars, list):
            normalized["campaign"]["stage_stars"] = [
                min(3, max(0, value))
                if isinstance(value, int) and not isinstance(value, bool)
                else 0
                for value in (stage_stars + [0] * len(CAMPAIGN_STAGES))[
                    :len(CAMPAIGN_STAGES)
                ]
            ]
        relics = campaign.get("relics", [])
        if isinstance(relics, list):
            boss_stages = {
                index
                for index, stage in enumerate(CAMPAIGN_STAGES)
                if stage[4]
            }
            saved_completed_100 = campaign.get("completed_100", [])
            if not isinstance(saved_completed_100, list):
                saved_completed_100 = []
            normalized["campaign"]["relics"] = sorted({
                relic for relic in relics
                if isinstance(relic, int)
                and not isinstance(relic, bool)
                and relic in boss_stages
                and relic in saved_completed_100
            })
        completed_100 = campaign.get("completed_100", [])
        if isinstance(completed_100, list):
            normalized["campaign"]["completed_100"] = sorted({
                index
                for index in completed_100
                if isinstance(index, int)
                and not isinstance(index, bool)
                and 0 <= index < len(CAMPAIGN_STAGES)
            })
        completed_100 = normalized["campaign"]["completed_100"]
        sequential_unlock = 0
        for index in range(len(CAMPAIGN_STAGES)):
            if index not in completed_100:
                break
            sequential_unlock = min(
                len(CAMPAIGN_STAGES) - 1,
                index + 1,
            )
        normalized["campaign"]["unlocked_stage"] = sequential_unlock

    pilot_names = {item[0] for item in PILOT_ITEMS}
    inventory = data.get("pilot_inventory", [])
    if isinstance(inventory, list):
        unlocked = {
            pilot for pilot in inventory
            if isinstance(pilot, str) and pilot in pilot_names
        }
        unlocked.add("Nova")
        normalized["pilot_inventory"] = [
            pilot for pilot, _, _, _ in PILOT_ITEMS
            if pilot in unlocked
        ]
    equipped_pilot = data.get("equipped_pilot")
    if equipped_pilot in normalized["pilot_inventory"]:
        normalized["equipped_pilot"] = equipped_pilot

    daily_contracts = data.get("daily_contracts", {})
    if (
        isinstance(daily_contracts, dict)
        and daily_contracts.get("date") == date.today().isoformat()
    ):
        for key in ("correct_answers", "completed_quizzes", "high_score_quizzes"):
            value = daily_contracts.get(key, 0)
            if isinstance(value, int) and not isinstance(value, bool):
                normalized["daily_contracts"][key] = min(
                    1_000_000,
                    max(0, value),
                )
        claimed = daily_contracts.get("claimed", [])
        if isinstance(claimed, list):
            contract_goals = {
                contract_id: (counter, goal)
                for contract_id, _, _, counter, goal, _, _ in DAILY_CONTRACTS
            }
            normalized["daily_contracts"]["claimed"] = sorted({
                contract_id
                for contract_id in claimed
                if isinstance(contract_id, str)
                and contract_id in contract_goals
                and normalized["daily_contracts"][contract_goals[contract_id][0]]
                >= contract_goals[contract_id][1]
            })
    return normalized


def load_scores():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as file:
                return normalize_scores(json.load(file))
        except (OSError, UnicodeError, ValueError, OverflowError) as error:
            messagebox.showwarning(
                "Scores Could Not Be Loaded",
                f"Starting with fresh scores because the save file could not be read:\n{error}",
            )
    return default_scores()


def save_scores(data):
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except (OSError, ValueError) as error:
        messagebox.showerror(
            "Scores Could Not Be Saved",
            f"Your latest progress could not be saved:\n{error}",
        )


class KidNova:

    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("900x650")
        self.root.minsize(640, 480)
        self.root.configure(bg=BG)

        self.scores = load_scores()
        self.played_question_keys = set(self.scores["played_questions"])
        apply_palette(self.scores["theme"])
        global SOUND_EFFECTS_ENABLED
        SOUND_EFFECTS_ENABLED = self.scores["sound_effects"]
        self.font_scale = self.scores["font_scale"]

        self.subject = tk.StringVar(value="Maths")
        self.level = tk.StringVar(value="Easy")
        self.count = tk.IntVar(value=10)

        self.questions = []
        self.missed_questions = []
        self.current_game_keys = set()
        self.index = 0
        self.correct = 0
        self.wrong = 0
        self.guessed_count = 0
        self.streak = 0
        self.hints_used = 0
        self.start_time = 0.0
        self.missed_questions = []
        self.time_left = QUESTION_TIME_LIMIT
        self.timer_job = None
        self.question_deadline = None
        self.timer_label = None
        self.home_animation_job = None
        self.music_enabled = True
        self.answered = False
        self.game_mode = "Quiz"
        self.fusion_subjects = []
        self.fusion_level = self.level.get()
        self.fusion_count = int(self.count.get())
        self.adaptive_level = "Easy"
        self.adaptive_history = []
        self.custom_subjects = []
        self.custom_level = "All Levels"
        self.custom_count = 10
        self.campaign_stage_index = 0
        self.creator_active_pack = ""
        self.confidence_choice = None
        self.bookmark_button = None
        self.quiz_paused = False
        self.paused_seconds = 0.0
        self.pause_overlay = None
        self.sound_effects_enabled = self.scores["sound_effects"]
        self.root.bind_all("<KeyPress>", self.handle_keypress)

        self.update_login_streak()
        self.show_home()

    def clear(self):
        if winsound is not None:
            winsound.PlaySound(None, winsound.SND_PURGE)
        self.root.unbind_all("<MouseWheel>")
        self.root.configure(bg=BG)
        self.quiz_paused = False
        self.pause_overlay = None
        self.question_deadline = None
        self.timer_label = None
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None
        if self.home_animation_job:
            self.root.after_cancel(self.home_animation_job)
            self.home_animation_job = None

        for widget in self.root.winfo_children():
            widget.destroy()

    def handle_keypress(self, event):
        if event.keysym.lower() == "p":
            self.toggle_pause()
            return
        if event.keysym == "Escape":
            self.show_home()
            return
        if getattr(self, "answered", False):
            return

        if event.keysym in ("1", "2", "3", "4"):
            choice = int(event.keysym) - 1
            option_buttons = getattr(self, "option_buttons", [])
            if choice < len(option_buttons):
                button = option_buttons[choice]
                if str(button.cget("state")) != "disabled":
                    self.check_answer(choice)

    def update_login_streak(self):
        today = date.today()
        last_login = self.scores.get("last_login_date", "")
        try:
            last_date = date.fromisoformat(last_login) if last_login else None
        except ValueError:
            last_date = None

        if last_date == today:
            return
        if last_date is not None and today - last_date == timedelta(days=1):
            self.scores["login_streak"] = min(
                3650,
                int(self.scores.get("login_streak", 0)) + 1,
            )
        else:
            self.scores["login_streak"] = 1
        self.scores["last_login_date"] = today.isoformat()
        save_scores(self.scores)

    def make_label(self, parent, text, size=14, color=WHITE, bold=False, **kwargs):
        return tk.Label(
            parent,
            text=text,
            font=("Arial", max(8, round(size * self.font_scale)), "bold" if bold else "normal"),
            fg=color,
            bg=kwargs.pop("bg", parent["bg"]),
            **kwargs,
        )

    def make_button(self, parent, text, command, color=PURPLE, width=18):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            activebackground=BLUE,
            activeforeground=WHITE,
            font=("Arial", max(8, round(12 * self.font_scale)), "bold"),
            relief="flat",
            cursor="hand2",
            width=width,
            pady=10,
        )

    def show_home(self):
        self.clear()

        home_view = tk.Frame(self.root, bg=BG)
        home_view.pack(fill="both", expand=True)
        self.home_scroll_canvas = tk.Canvas(
            home_view,
            bg=BG,
            highlightthickness=0,
        )
        scrollbar = tk.Scrollbar(
            home_view,
            orient="vertical",
            command=self.home_scroll_canvas.yview,
        )
        self.home_scroll_canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.home_scroll_canvas.pack(side="left", fill="both", expand=True)
        self.home_content = tk.Frame(self.home_scroll_canvas, bg=BG)
        self.home_canvas_window = self.home_scroll_canvas.create_window(
            (0, 0),
            window=self.home_content,
            anchor="nw",
        )
        self.home_content.bind(
            "<Configure>",
            lambda event: self.home_scroll_canvas.configure(
                scrollregion=self.home_scroll_canvas.bbox("all")
            ),
        )
        self.home_scroll_canvas.bind(
            "<Configure>",
            lambda event: self.home_scroll_canvas.itemconfigure(
                self.home_canvas_window,
                width=event.width,
            ),
        )
        self.root.bind_all(
            "<MouseWheel>",
            lambda event: self.home_scroll_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        header = tk.Frame(self.home_content, bg=BG)
        header.pack(fill="x", padx=20, pady=(10, 5))

        title_card = tk.Frame(header, bg=CARD, padx=12, pady=8)
        title_card.pack(side="left", fill="x", expand=True)
        brand = tk.Frame(title_card, bg=CARD)
        brand.pack(side="left", fill="both", expand=True)
        self.make_label(brand, "KIDNOVA 100.0", 25, YELLOW, True, bg=CARD).pack(
            anchor="w", padx=8
        )
        self.make_label(
            brand,
            "MEGA LEARNING ADVENTURE",
            11,
            BLUE,
            True,
            bg=CARD,
        ).pack(anchor="w", padx=8, pady=(2, 0))
        pilot = self.scores["equipped_pilot"]
        self.make_label(
            brand,
            f"PILOT: {pilot.upper()}",
            10,
            next(
                color for name, _, color, _ in PILOT_ITEMS
                if name == pilot
            ),
            True,
            bg=CARD,
        ).pack(anchor="w", padx=8, pady=(3, 0))

        self.study_canvas = tk.Canvas(
            title_card,
            width=330,
            height=132,
            bg=CARD,
            highlightthickness=0,
        )
        self.study_canvas.pack(side="right", padx=4)
        self.home_animation_frame = 0
        self.animate_study_scene()

        level = self.scores["xp"] // 100 + 1
        level_card = tk.Frame(header, bg=PANEL, padx=18, pady=12)
        level_card.pack(side="right", padx=(15, 0), pady=24)
        self.make_label(level_card, f"LEVEL {level}", 15, GREEN, True, bg=PANEL).pack()
        self.make_label(
            level_card,
            get_nova_rank(self.scores["xp"]),
            10,
            YELLOW,
            True,
            bg=PANEL,
        ).pack(pady=(3, 0))
        self.make_label(
            level_card,
            f"{self.scores['login_streak']} DAY STREAK",
            10,
            BLUE,
            True,
            bg=PANEL,
        ).pack(pady=(3, 0))
        self.make_label(level_card, f"{self.scores['coins']:.1f} coins", 12, YELLOW, True, bg=PANEL).pack(pady=(4, 0))
        self.music_toggle_button = self.make_button(
            level_card,
            "MUSIC: ON" if self.music_enabled else "MUSIC: OFF",
            self.toggle_home_music,
            BLUE,
            12,
        )
        self.music_toggle_button.pack(pady=(8, 0))
        if winsound is None:
            self.music_toggle_button.config(
                text="MUSIC UNAVAILABLE",
                state="disabled",
            )

        stats = tk.Frame(self.home_content, bg=PANEL, padx=12, pady=8)
        stats.pack(fill="x", padx=20, pady=5)
        stat_items = [
            ("XP", str(self.scores["xp"]), BLUE),
            ("BEST SCORE", f"{self.scores['best_score']}%", YELLOW),
            ("BEST STREAK", str(self.scores["best_streak"]), GREEN),
            ("GAMES", str(self.scores["games"]), PURPLE),
        ]
        for index, (label, value, color) in enumerate(stat_items):
            card = tk.Frame(stats, bg=CARD, padx=10, pady=8)
            card.grid(row=0, column=index, padx=7, sticky="nsew")
            stats.grid_columnconfigure(index, weight=1)
            self.make_label(card, label, 10, MUTED, True, bg=CARD).pack()
            self.make_label(card, value, 17, color, True, bg=CARD).pack(pady=(3, 0))

        adventure_header = tk.Frame(self.home_content, bg=BG)
        adventure_header.pack(fill="x", padx=30, pady=(6, 5))
        self.make_label(
            adventure_header,
            "CHOOSE YOUR ADVENTURE",
            17,
            WHITE,
            True,
            bg=BG,
        ).pack(side="left")
        self.make_button(
            adventure_header,
            "NOVA STORY CAMPAIGN",
            self.show_campaign,
            "#D97706",
            22,
        ).pack(side="right")

        panel = tk.Frame(self.home_content, bg=PANEL, padx=16, pady=10)
        panel.pack(padx=30, fill="x")

        self.make_label(panel, "SELECT SUBJECT", 13, BLUE, True, bg=PANEL).grid(
            row=0, column=0, sticky="w", padx=8, pady=8
        )
        self.make_label(panel, "DIFFICULTY LEVEL", 13, BLUE, True, bg=PANEL).grid(
            row=0, column=1, sticky="w", padx=8, pady=8
        )
        self.make_label(panel, "NUMBER OF QUESTIONS", 13, BLUE, True, bg=PANEL).grid(
            row=0, column=2, sticky="w", padx=8, pady=8
        )
        for column in range(3):
            panel.grid_columnconfigure(column, weight=1)

        subject_menu = tk.OptionMenu(panel, self.subject, *SUBJECTS)
        subject_menu.config(
            bg=CARD, fg=WHITE, font=("Arial", 11), width=19, relief="flat", highlightthickness=0
        )
        subject_menu["menu"].config(bg=CARD, fg=WHITE)
        subject_menu.grid(row=1, column=0, sticky="ew", padx=8, pady=5)

        level_menu = tk.OptionMenu(panel, self.level, *LEVELS)
        level_menu.config(
            bg=CARD, fg=WHITE, font=("Arial", 11), width=16, relief="flat", highlightthickness=0
        )
        level_menu["menu"].config(bg=CARD, fg=WHITE)
        level_menu.grid(row=1, column=1, sticky="ew", padx=8, pady=5)

        count_menu = tk.OptionMenu(panel, self.count, *COUNTS)
        count_menu.config(
            bg=CARD, fg=WHITE, font=("Arial", 11), width=14, relief="flat", highlightthickness=0
        )
        count_menu["menu"].config(bg=CARD, fg=WHITE)
        count_menu.grid(row=1, column=2, sticky="ew", padx=8, pady=5)

        mission = tk.Frame(self.home_content, bg="#17203D", padx=12, pady=6)
        mission.pack(fill="x", padx=30, pady=(6, 2))
        mission_progress = min(
            self.scores["mission_target"],
            self.scores["mission_correct"],
        )
        mission_percent = int(
            mission_progress / max(1, self.scores["mission_target"]) * 100
        )
        self.make_label(
            mission,
            f"DAILY MISSION  •  {mission_progress}/{self.scores['mission_target']} correct",
            12,
            YELLOW,
            True,
            bg="#17203D",
        ).pack(side="left")
        mission_actions = tk.Frame(mission, bg="#17203D")
        mission_actions.pack(side="right")
        self.make_label(
            mission_actions,
            f"{mission_percent}%  •  +25 coins",
            12,
            GREEN,
            True,
            bg="#17203D",
        ).pack(side="left", padx=(0, 10))
        self.make_button(
            mission_actions,
            "DAILY QUESTS",
            self.show_daily_contracts,
            "#0F766E",
            12,
        ).pack(side="right")

        saved_questions = self.scores["bookmarks"]
        saved_preview = tk.Frame(self.home_content, bg=PANEL, padx=10, pady=5)
        saved_preview.pack(fill="x", padx=30, pady=(4, 0))
        if saved_questions:
            question_text = saved_questions[-1]["question"]
            if len(question_text) > 110:
                question_text = question_text[:107].rstrip() + "..."
            preview_text = f"SAVED QUESTION ({len(saved_questions)}): {question_text}"
        else:
            preview_text = "No saved questions yet. Save a question during a game to see it here."
        self.make_label(
            saved_preview,
            preview_text,
            11,
            WHITE if saved_questions else MUTED,
            bool(saved_questions),
            bg=PANEL,
            wraplength=650,
            justify="left",
        ).pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.make_button(
            saved_preview,
            "VIEW SAVED",
            self.show_bookmarks,
            "#A855F7",
            13,
        ).pack(side="right")

        buttons = tk.Frame(self.home_content, bg=BG)
        buttons.pack(pady=8)

        home_actions = (
            ("START GAME", self.start_game, GREEN),
            ("NOVA FUSION LAB", self.start_fusion_game, PURPLE),
            ("ADAPTIVE JOURNEY", self.start_adaptive_game, "#F97316"),
            ("ACADEMY CHALLENGE", self.start_academy_challenge, "#0891B2"),
            ("QUICK PLAY", self.quick_play, BLUE),
            (
                f"NOVA ECHO ({len(self.scores['echo_questions'])})",
                self.start_echo_practice,
                "#D97706",
            ),
            ("MY STATS", self.show_stats, BLUE),
            ("LEARNING TOOLKIT", self.show_learning_toolkit, "#0F766E"),
            ("EXIT", self.root.destroy, RED),
        )
        for action_index, (label, command, color) in enumerate(home_actions):
            row, column = divmod(action_index, 2)
            self.make_button(buttons, label, command, color, 15).grid(
                row=row,
                column=column,
                padx=5,
                pady=4,
            )

        self.make_label(
            self.home_content,
            "Learn • Play • Explore • Become a Genius!",
            11,
            MUTED,
        ).pack(pady=10)
        self.start_home_music()

    def show_learning_toolkit(self):
        self.clear()
        self.make_label(self.root, "NOVA LEARNING TOOLKIT", 25, YELLOW, True).pack(pady=18)
        self.make_label(
            self.root,
            "Choose a tool to personalise practice, explore progress, or protect your data.",
            12,
            MUTED,
            wraplength=760,
            justify="center",
        ).pack(pady=(0, 12))

        panel = tk.Frame(self.root, bg=PANEL, padx=18, pady=14)
        panel.pack(fill="both", expand=True, padx=45, pady=8)
        actions = (
            ("NOVA STORY CAMPAIGN", self.show_campaign, "#D97706"),
            ("QUEST STUDIO", self.show_question_studio, "#0891B2"),
            ("PILOT OUTFITTER", self.show_pilot_outfitter, "#C026D3"),
            ("DAILY CONTRACTS", self.show_daily_contracts, "#15803D"),
            ("CUSTOM PRACTICE", self.show_custom_builder, "#0F766E"),
            ("SAVED QUESTIONS", self.show_bookmarks, "#A855F7"),
            ("NOVA ECHO RETRIES", self.start_echo_practice, "#D97706"),
            ("TOPIC MASTERY", self.show_mastery, "#0891B2"),
            ("SESSION HISTORY", self.show_history, "#4F46E5"),
            ("STUDY CALENDAR", self.show_calendar, "#059669"),
            ("ACHIEVEMENTS", self.show_achievements, YELLOW),
            ("ACCESSIBILITY & SOUND", self.show_accessibility_settings, "#475569"),
            ("PROGRESS TOOLS", self.show_progress_tools, "#BE123C"),
        )
        for action_index, (label, command, color) in enumerate(actions):
            row, column = divmod(action_index, 2)
            self.make_button(panel, label, command, color, 24).grid(
                row=row,
                column=column,
                padx=8,
                pady=8,
                sticky="ew",
            )
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_columnconfigure(1, weight=1)
        self.make_button(self.root, "BACK HOME", self.show_home, BLUE, 18).pack(pady=8)

    def daily_contract_state(self):
        state = self.scores.get("daily_contracts")
        today = date.today().isoformat()
        if not isinstance(state, dict) or state.get("date") != today:
            state = {
                "date": today,
                "correct_answers": 0,
                "completed_quizzes": 0,
                "high_score_quizzes": 0,
                "claimed": [],
            }
            self.scores["daily_contracts"] = state
        return state

    def show_daily_contracts(self):
        self.clear()
        state = self.daily_contract_state()
        self.make_label(self.root, "DAILY CONTRACTS", 26, YELLOW, True).pack(
            pady=(20, 5)
        )
        self.make_label(
            self.root,
            "Three small missions, fresh every day. Claim each reward once.",
            12,
            MUTED,
        ).pack(pady=(0, 12))

        panel = tk.Frame(self.root, bg=PANEL, padx=24, pady=14)
        panel.pack(fill="both", expand=True, padx=55, pady=8)
        for contract in DAILY_CONTRACTS:
            contract_id, title, description, counter, goal, coins, xp = contract
            progress = min(goal, state[counter])
            claimed = contract_id in state["claimed"]
            ready = progress >= goal and not claimed
            card = tk.Frame(panel, bg=CARD, padx=14, pady=10)
            card.pack(fill="x", pady=6)
            text = tk.Frame(card, bg=CARD)
            text.pack(side="left", fill="x", expand=True)
            self.make_label(
                text,
                title.upper(),
                13,
                GREEN if claimed else YELLOW,
                True,
                bg=CARD,
            ).pack(anchor="w")
            self.make_label(
                text,
                f"{description}\nPROGRESS: {progress}/{goal}",
                11,
                WHITE,
                False,
                bg=CARD,
                justify="left",
            ).pack(anchor="w", pady=(3, 0))
            button = self.make_button(
                card,
                "CLAIMED" if claimed else "CLAIM REWARD" if ready else "IN PROGRESS",
                lambda quest_id=contract_id: self.claim_daily_contract(quest_id),
                GREEN if ready else "#475569",
                15,
            )
            button.pack(side="right", padx=(10, 0))
            if not ready:
                button.config(state="disabled")
            self.make_label(
                card,
                f"+{coins} coins  |  +{xp} XP",
                10,
                BLUE,
                True,
                bg=CARD,
            ).pack(side="right", padx=12)

        self.make_button(
            self.root,
            "BACK HOME",
            self.show_home,
            BLUE,
            18,
        ).pack(pady=10)

    def claim_daily_contract(self, contract_id):
        contract = next(
            (item for item in DAILY_CONTRACTS if item[0] == contract_id),
            None,
        )
        if contract is None:
            messagebox.showerror("Daily Contract", "That contract is not available.")
            return
        state = self.daily_contract_state()
        _, title, _, counter, goal, coins, xp = contract
        if contract_id in state["claimed"]:
            messagebox.showinfo("Already Claimed", "This reward has already been claimed today.")
            return
        if state[counter] < goal:
            messagebox.showinfo(
                "Contract In Progress",
                f"Complete {goal - state[counter]} more step(s) to finish {title}.",
            )
            return
        state["claimed"].append(contract_id)
        self.scores["coins"] = round(self.scores["coins"] + coins, 1)
        self.scores["xp"] += xp
        save_scores(self.scores)
        self.show_daily_contracts()

    def start_academy_challenge(self):
        cards = list(ACADEMY_CARDS)
        random.shuffle(cards)
        self.academy_cards = cards[:10]
        self.academy_index = 0
        self.academy_correct = 0
        self.academy_answered = False
        self.academy_start_time = time.monotonic()
        self.show_academy_card()

    def show_academy_card(self):
        self.clear()
        if self.academy_index >= len(self.academy_cards):
            self.finish_academy_challenge()
            return

        self.option_buttons = []
        subject, difficulty, question, answer, explanation = self.academy_cards[
            self.academy_index
        ]
        self.academy_answered = False

        self.make_label(
            self.root,
            "NOVA ACADEMY CHALLENGE",
            26,
            YELLOW,
            True,
        ).pack(pady=(18, 4))
        self.make_label(
            self.root,
            f"Card {self.academy_index + 1}/{len(self.academy_cards)}",
            12,
            BLUE,
            True,
        ).pack(pady=(0, 10))

        panel = tk.Frame(self.root, bg=PANEL, padx=30, pady=24)
        panel.pack(fill="both", expand=True, padx=70, pady=10)
        badge = tk.Frame(panel, bg=CARD, padx=12, pady=6)
        badge.pack(pady=(0, 12))
        self.make_label(
            badge,
            f"{subject.upper()}  •  {difficulty.upper()}",
            12,
            GREEN,
            True,
            bg=CARD,
        ).pack()
        self.make_label(
            panel,
            question,
            20,
            WHITE,
            True,
            bg=PANEL,
            wraplength=760,
            justify="center",
        ).pack(pady=(8, 18))

        candidates = [answer]
        pool = [
            card[3]
            for card in ACADEMY_CARDS
            if card[0] == subject and card[3] != answer
        ]
        random.shuffle(pool)
        for candidate in pool:
            if candidate not in candidates:
                candidates.append(candidate)
            if len(candidates) == 4:
                break
        while len(candidates) < 4:
            fallback = f"Option {len(candidates) + 1}"
            if fallback not in candidates:
                candidates.append(fallback)
        random.shuffle(candidates)

        self.academy_options = candidates
        colors = ["#284A73", "#4C3478", "#315D54", "#72512C"]
        for index, candidate in enumerate(candidates):
            button = tk.Button(
                panel,
                text=f"{chr(65 + index)}   {candidate}",
                command=lambda choice=candidate: self.check_academy_answer(
                    choice,
                    answer,
                    explanation,
                ),
                bg=colors[index],
                fg=WHITE,
                activebackground=BLUE,
                activeforeground=WHITE,
                font=("Arial", max(9, round(13 * self.font_scale)), "bold"),
                relief="flat",
                cursor="hand2",
                pady=9,
            )
            button.pack(fill="x", pady=4)
            self.option_buttons = getattr(self, "option_buttons", [])
            self.option_buttons.append(button)

        self.make_button(
            self.root,
            "BACK HOME",
            self.show_home,
            RED,
            16,
        ).pack(pady=10)

    def check_academy_answer(self, selected, answer, explanation):
        if self.academy_answered:
            return
        self.academy_answered = True
        correct = selected == answer
        if correct:
            self.academy_correct += 1
            self.scores["coins"] = round(self.scores["coins"] + 0.5, 1)
            self.scores["xp"] += 10
            play_correct_answer_sound()
            title = "CORRECT!"
            color = GREEN
        else:
            play_incorrect_answer_sound()
            title = f"Not quite — the answer is {answer}"
            color = RED

        for button in getattr(self, "option_buttons", []):
            button.config(state="disabled")
        self.option_buttons = []
        self.scores["academy_cards"] = min(
            1_000_000_000,
            int(self.scores["academy_cards"]) + 1,
        )
        save_scores(self.scores)

        result = tk.Frame(self.root, bg=PANEL, padx=18, pady=10)
        result.pack(fill="x", padx=70, pady=(4, 8))
        self.make_label(result, title, 16, color, True, bg=PANEL).pack()
        self.make_label(
            result,
            explanation,
            12,
            WHITE,
            False,
            bg=PANEL,
            wraplength=760,
            justify="center",
        ).pack(pady=(5, 0))
        self.root.after(1800, self.next_academy_card)

    def next_academy_card(self):
        self.academy_index += 1
        self.option_buttons = []
        self.show_academy_card()

    def finish_academy_challenge(self):
        self.clear()
        percentage = round(self.academy_correct / len(self.academy_cards) * 100)
        elapsed = max(0, int(time.monotonic() - self.academy_start_time))
        self.scores["academy_games"] = min(
            1_000_000_000,
            int(self.scores["academy_games"]) + 1,
        )
        self.scores["academy_best"] = max(
            int(self.scores["academy_best"]),
            percentage,
        )
        save_scores(self.scores)

        self.make_label(
            self.root,
            "ACADEMY CHALLENGE COMPLETE!",
            26,
            YELLOW,
            True,
        ).pack(pady=(30, 16))
        panel = tk.Frame(self.root, bg=PANEL, padx=35, pady=28)
        panel.pack(padx=100, fill="x")
        for text, color in (
            (f"Score: {percentage}%", GREEN if percentage >= 70 else RED),
            (f"Correct: {self.academy_correct}/{len(self.academy_cards)}", WHITE),
            (f"Time: {elapsed // 60}:{elapsed % 60:02d}", BLUE),
            (f"Academy Best: {self.scores['academy_best']}%", YELLOW),
        ):
            self.make_label(panel, text, 16, color, True, bg=PANEL).pack(pady=7)

        actions = tk.Frame(self.root, bg=BG)
        actions.pack(pady=25)
        self.make_button(actions, "PLAY AGAIN", self.start_academy_challenge, GREEN, 18).pack(
            side="left", padx=8
        )
        self.make_button(actions, "RETURN HOME", self.show_home, BLUE, 18).pack(
            side="left", padx=8
        )

    def show_pilot_outfitter(self):
        self.clear()
        self.make_label(self.root, "PILOT OUTFITTER", 26, YELLOW, True).pack(
            pady=(20, 5)
        )
        self.make_label(
            self.root,
            "Unlock pilots with in-game coins. No real-money purchases.",
            12,
            MUTED,
        ).pack(pady=(0, 12))
        self.make_label(
            self.root,
            f"YOUR BALANCE: {self.scores['coins']:.1f} COINS",
            13,
            GREEN,
            True,
        ).pack(pady=(0, 8))

        panel = tk.Frame(self.root, bg=PANEL, padx=24, pady=16)
        panel.pack(fill="both", expand=True, padx=65, pady=8)
        inventory = set(self.scores["pilot_inventory"])
        for name, price, color, description in PILOT_ITEMS:
            owned = name in inventory
            equipped = self.scores["equipped_pilot"] == name
            card = tk.Frame(panel, bg=CARD, padx=14, pady=10)
            card.pack(fill="x", pady=5)
            tk.Label(
                card,
                text=name[:1],
                font=("Arial", max(16, round(22 * self.font_scale)), "bold"),
                fg=WHITE,
                bg=color,
                width=3,
                pady=6,
            ).pack(side="left", padx=(0, 12))
            details = tk.Frame(card, bg=CARD)
            details.pack(side="left", fill="x", expand=True)
            self.make_label(
                details,
                name.upper(),
                13,
                color,
                True,
                bg=CARD,
            ).pack(anchor="w")
            self.make_label(
                details,
                f"{description}  {'OWNED' if owned else f'{price} coins'}",
                10,
                WHITE if owned else MUTED,
                False,
                bg=CARD,
            ).pack(anchor="w", pady=(3, 0))
            action = self.make_button(
                card,
                "EQUIPPED" if equipped else "EQUIP" if owned else f"UNLOCK • {price}",
                lambda pilot_name=name: self.select_pilot(pilot_name),
                GREEN if equipped else PURPLE,
                15,
            )
            action.pack(side="right")
            if equipped:
                action.config(state="disabled")
            elif not owned and self.scores["coins"] < price:
                action.config(state="disabled", text=f"NEED {price} COINS")

        self.make_button(
            self.root,
            "BACK HOME",
            self.show_home,
            BLUE,
            18,
        ).pack(pady=10)

    def select_pilot(self, pilot_name):
        pilot = next(
            (item for item in PILOT_ITEMS if item[0] == pilot_name),
            None,
        )
        if pilot is None:
            messagebox.showerror("Pilot Outfitter", "That pilot is not available.")
            return
        _, price, _, _ = pilot
        inventory = self.scores["pilot_inventory"]
        if pilot_name not in inventory:
            if self.scores["coins"] < price:
                messagebox.showinfo(
                    "Not Enough Coins",
                    f"Earn {price - self.scores['coins']:.1f} more coins to unlock {pilot_name}.",
                )
                return
            if not messagebox.askyesno(
                "Unlock Pilot",
                f"Spend {price} coins to unlock {pilot_name}?",
            ):
                return
            self.scores["coins"] = round(self.scores["coins"] - price, 1)
            inventory.append(pilot_name)
        self.scores["equipped_pilot"] = pilot_name
        save_scores(self.scores)
        self.show_pilot_outfitter()

    def start_home_music(self):
        if not self.music_enabled or winsound is None:
            return
        if not os.path.isfile(HOME_MUSIC_FILE):
            self.music_enabled = False
            self.music_toggle_button.config(
                text="MUSIC MISSING",
                state="disabled",
            )
            return

        try:
            winsound.PlaySound(
                HOME_MUSIC_FILE,
                winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP,
            )
        except RuntimeError as error:
            self.music_enabled = False
            self.music_toggle_button.config(
                text="MUSIC UNAVAILABLE",
                state="disabled",
            )
            messagebox.showerror(
                "Home Music Could Not Play",
                f"The home music could not be played:\n{error}",
            )

    def toggle_home_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.start_home_music()
        elif winsound is not None:
            winsound.PlaySound(None, winsound.SND_PURGE)

        if self.music_toggle_button.winfo_exists() and winsound is not None:
            self.music_toggle_button.config(
                text="MUSIC: ON" if self.music_enabled else "MUSIC: OFF"
            )

    def animate_study_scene(self):
        canvas = self.study_canvas
        if not canvas.winfo_exists():
            return

        frame = self.home_animation_frame
        scene_index = (frame // 40) % 3
        phase = frame * 0.18
        bob = math.sin(phase) * 1.7
        breathing = math.sin(phase * 0.55) * 1.2
        writing_motion = math.sin(phase * 1.7) * 2.5
        blink = frame % 28 in (0, 1)
        scene_names = ("READ & DISCOVER", "SCIENCE LAB", "CODE & CREATE")
        scene_colors = ("#29345C", "#243B52", "#302A61")
        canvas.delete("all")
        canvas.create_rectangle(
            0,
            0,
            250,
            112,
            fill=scene_colors[scene_index],
            outline="",
        )
        canvas.create_rectangle(
            78,
            7,
            172,
            33,
            fill="#394675",
            outline="#6474B8",
            width=2,
        )
        canvas.create_text(
            125,
            20,
            text=scene_names[scene_index],
            fill=YELLOW,
            font=("Arial", 9, "bold"),
            tags="scene-title",
        )

        for index, (x, y, color) in enumerate(
            (
                (24, 21, YELLOW),
                (219, 28, BLUE),
                (37, 57, GREEN),
                (211, 59, PURPLE),
                (91, 48, "#F9A8D4"),
                (166, 48, "#A5B4FC"),
                (55, 33, "#FDE68A"),
                (197, 39, "#6EE7B7"),
            )
        ):
            pulse = (math.sin(phase * 1.3 + index) + 1) / 2
            size = 1.5 + pulse * 2.5
            drift_y = math.sin(phase + index * 0.7) * 3
            canvas.create_oval(
                x - size,
                y + drift_y - size,
                x + size,
                y + drift_y + size,
                fill=color,
                outline="",
            )

        for center_x, shirt, hair, facing in (
            (27, "#FBBF24", "#3B2C24", 1),
            (223, "#A78BFA", "#26354D", -1),
        ):
            head_y = 65 + math.sin(phase + center_x) * 1.2
            canvas.create_oval(
                center_x - 12,
                head_y - 12,
                center_x + 12,
                head_y + 12,
                fill="#F2C6A0",
                outline="#D49B7C",
                width=1,
                tags="study-buddy",
            )
            canvas.create_oval(
                center_x - 13,
                head_y - 14,
                center_x + 13,
                head_y - 3,
                fill=hair,
                outline="",
                tags="study-buddy",
            )
            for eye_x in (center_x - 4, center_x + 4):
                eye_height = 1 if blink else 2
                canvas.create_oval(
                    eye_x - 1,
                    head_y - 1,
                    eye_x + 1,
                    head_y + eye_height,
                    fill="#202747",
                    outline="",
                    tags="study-buddy",
                )
            canvas.create_arc(
                center_x - 4,
                head_y + 3,
                center_x + 5,
                head_y + 9,
                start=200,
                extent=140,
                style="arc",
                outline="#9A4F4F",
                width=1,
                tags="study-buddy",
            )
            canvas.create_oval(
                center_x - 11,
                head_y + 10,
                center_x + 11,
                91,
                fill=shirt,
                outline="#202747",
                width=1,
                tags="study-buddy",
            )
            canvas.create_line(
                center_x + facing * 7,
                80 + head_y - 65,
                center_x + facing * 17,
                84 + writing_motion,
                fill="#F2C6A0",
                width=5,
                capstyle="round",
                tags="study-buddy",
            )

        canvas.create_oval(17, 74, 34, 91, fill="#51A8D8", outline="#D8F3FF", width=1)
        canvas.create_line(25, 76, 25, 89, fill="#D8F3FF", width=1)
        canvas.create_line(19, 82, 32, 82, fill="#D8F3FF", width=1)
        canvas.create_line(
            231,
            82,
            215 + writing_motion,
            69,
            fill=YELLOW,
            width=3,
            capstyle="round",
        )

        canvas.create_rectangle(12, 88, 238, 101, fill="#8B5E4A", outline="")
        canvas.create_rectangle(27, 101, 34, 111, fill="#654334", outline="")
        canvas.create_rectangle(216, 101, 223, 111, fill="#654334", outline="")

        for center_x, shirt, hair, offset in (
            (72, "#38BDF8", "#362849", bob),
            (179, "#FB7185", "#573D32", -bob),
        ):
            head_y = 48 + offset
            canvas.create_oval(
                center_x - 20,
                head_y - 20,
                center_x + 20,
                head_y + 20,
                fill="#F2C6A0",
                outline="#D49B7C",
                width=1,
            )
            canvas.create_oval(
                center_x - 24,
                head_y - 4,
                center_x - 16,
                head_y + 5,
                fill="#E9B18F",
                outline="",
            )
            canvas.create_oval(
                center_x + 16,
                head_y - 4,
                center_x + 24,
                head_y + 5,
                fill="#E9B18F",
                outline="",
            )
            canvas.create_oval(
                center_x - 21,
                head_y - 22,
                center_x + 21,
                head_y - 3,
                fill=hair,
                outline="",
            )
            canvas.create_arc(
                center_x - 19,
                head_y - 19,
                center_x + 19,
                head_y + 2,
                start=15 if center_x < 100 else 165,
                extent=145,
                style="arc",
                outline="#251B31",
                width=3,
            )
            eye_height = 1 if blink else 3
            canvas.create_oval(
                center_x - 11,
                head_y - 1,
                center_x - 7,
                head_y + eye_height,
                fill="#202747",
                outline="",
            )
            canvas.create_oval(
                center_x - 15,
                head_y + 4,
                center_x - 11,
                head_y + 7,
                fill="#E99A94",
                outline="",
            )
            canvas.create_oval(
                center_x + 11,
                head_y + 4,
                center_x + 15,
                head_y + 7,
                fill="#E99A94",
                outline="",
            )
            canvas.create_oval(
                center_x + 7,
                head_y - 1,
                center_x + 11,
                head_y + eye_height,
                fill="#202747",
                outline="",
            )
            canvas.create_arc(
                center_x - 6,
                head_y + 3,
                center_x + 7,
                head_y + 12,
                start=200,
                extent=140,
                style="arc",
                outline="#9A4F4F",
                width=2,
            )
            canvas.create_oval(
                center_x - 17,
                head_y + 19,
                center_x + 17,
                94 + breathing,
                fill=shirt,
                outline="#202747",
                width=1,
            )
            canvas.create_arc(
                center_x - 8,
                head_y + 22,
                center_x + 8,
                head_y + 38,
                start=200,
                extent=140,
                style="arc",
                outline="#D8F3FF",
                width=2,
            )
            canvas.create_line(
                center_x - 10,
                76 + offset,
                center_x - 1 + writing_motion,
                86 + writing_motion * 0.3,
                fill="#F2C6A0",
                width=7,
                capstyle="round",
            )
            canvas.create_line(
                center_x + 10,
                76 + offset,
                center_x + 2 - writing_motion,
                86 - writing_motion * 0.3,
                fill="#F2C6A0",
                width=7,
                capstyle="round",
            )

        if scene_index == 0:
            canvas.create_polygon(
                99, 87, 124, 81, 149, 87, 149, 99, 124, 93, 99, 99,
                fill="#FFF2CC",
                outline="#D6B86A",
                width=2,
            )
            canvas.create_line(124, 84, 124, 94, fill="#D6B86A", width=1)
            canvas.create_line(106, 90, 118, 87, fill="#B59C67", width=1)
            canvas.create_line(132, 87, 144, 90, fill="#B59C67", width=1)
            pencil_tip_x = 157 + writing_motion
            pencil_tip_y = 91 - abs(writing_motion)
            canvas.create_line(
                150 + writing_motion,
                79,
                pencil_tip_x,
                pencil_tip_y,
                fill=YELLOW,
                width=3,
                capstyle="round",
            )
            canvas.create_oval(
                pencil_tip_x - 2,
                pencil_tip_y - 2,
                pencil_tip_x + 2,
                pencil_tip_y + 2,
                fill=WHITE,
                outline="",
            )
            canvas.create_text(42, 78, text="★", fill=YELLOW, font=("Arial", 10, "bold"))
            canvas.create_text(208, 78, text="✦", fill=BLUE, font=("Arial", 11, "bold"))
        elif scene_index == 1:
            canvas.create_polygon(
                114, 67, 120, 67, 120, 77, 111, 89,
                139, 89, 130, 77, 130, 67, 136, 67,
                fill="#B9F2E6",
                outline="#72D9F0",
                width=2,
            )
            canvas.create_polygon(
                116, 82, 134, 82, 139, 89, 111, 89,
                fill="#45BCE6",
                outline="",
            )
            bubble_y = 76 - (frame % 14) * 0.8
            canvas.create_oval(119, bubble_y, 123, bubble_y + 4, fill=WHITE, outline="")
            canvas.create_oval(
                127,
                bubble_y - 7,
                131,
                bubble_y - 3,
                fill=WHITE,
                outline="",
            )
            orbit_angle = phase * 1.4
            orbit_x = 148 + math.cos(orbit_angle) * 8
            orbit_y = 59 + math.sin(orbit_angle) * 5
            canvas.create_oval(140, 54, 156, 64, outline="#6474B8", width=1)
            canvas.create_oval(
                orbit_x - 3,
                orbit_y - 3,
                orbit_x + 3,
                orbit_y + 3,
                fill=GREEN,
                outline="",
            )
            canvas.create_oval(153, 48, 157, 52, outline=BLUE, width=2)
            canvas.create_text(43, 78, text="H₂O", fill=BLUE, font=("Arial", 8, "bold"))
            canvas.create_text(208, 77, text="+", fill=GREEN, font=("Arial", 14, "bold"))
        else:
            canvas.create_rectangle(
                101,
                62,
                151,
                85,
                fill="#18233F",
                outline="#7C8DF0",
                width=2,
            )
            canvas.create_line(107, 69, 121, 69, fill=BLUE, width=2)
            canvas.create_line(107, 75, 135, 75, fill=GREEN, width=2)
            canvas.create_line(107, 80, 127, 80, fill=PURPLE, width=2)
            if frame % 8 < 4:
                canvas.create_line(130, 78, 130, 83, fill=WHITE, width=1)
            canvas.create_polygon(
                96, 86, 156, 86, 149, 91, 103, 91,
                fill="#AEB8E8",
                outline="#7C8DF0",
                width=1,
            )
            for key_x in range(108, 147, 7):
                canvas.create_line(
                    key_x,
                    87,
                    key_x + 3,
                    87,
                    fill="#59658F",
                    width=1,
                )
            canvas.create_text(43, 78, text="{ }", fill=BLUE, font=("Arial", 9, "bold"))
            canvas.create_text(207, 78, text="01", fill=GREEN, font=("Arial", 9, "bold"))

        for sparkle_index in range(3):
            angle = phase + sparkle_index * 2.1
            sparkle_x = 125 + math.cos(angle) * (92 + sparkle_index * 7)
            sparkle_y = 56 + math.sin(angle * 1.3) * 18
            sparkle_size = 1 + (math.sin(angle * 2) + 1) * 1.1
            canvas.create_oval(
                sparkle_x - sparkle_size,
                sparkle_y - sparkle_size,
                sparkle_x + sparkle_size,
                sparkle_y + sparkle_size,
                fill=(YELLOW, BLUE, GREEN)[sparkle_index],
                outline="",
            )

        for dot in range(3):
            color = YELLOW if dot == scene_index else "#667199"
            center_x = 116 + dot * 9
            canvas.create_oval(
                center_x - 2,
                105,
                center_x + 2,
                109,
                fill=color,
                outline="",
            )

        canvas.scale("all", 0, 0, 1.3, 1.15)
        self.home_animation_frame += 1
        self.home_animation_job = self.root.after(100, self.animate_study_scene)

    def quick_play(self):
        self.subject.set(random.choice(SUBJECTS))
        self.level.set(random.choice(("Easy", "Medium", "Hard", "All Levels")))
        self.count.set(10)
        self.start_game()

    def subject_for_question(self, question):
        question_key = question[0].strip().casefold()
        for subject in SUBJECTS:
            if any(item[0].strip().casefold() == question_key for item in BANK[subject]):
                return subject
        for bookmark in self.scores["bookmarks"]:
            if bookmark["question"].strip().casefold() == question_key:
                return bookmark["subject"]
        for item in self.scores["creator_questions"]:
            if (
                item["pack"].casefold() == self.creator_active_pack.casefold()
                and item["question"].strip().casefold() == question_key
            ):
                return item["subject"]
        if self.game_mode == "Fusion" and "Maths" in self.fusion_subjects:
            return "Maths"
        if (
            self.game_mode in ("Custom", "Bookmarks", "Echo", "Creator")
            and "Maths" in self.custom_subjects
        ):
            return "Maths"
        return self.subject.get()

    def record_attempt(self, is_correct, record_confidence=True):
        question = self.questions[self.index]
        subject = self.subject_for_question(question)
        level = question[4]
        if self.game_mode == "Echo" and is_correct:
            self.clear_echo_question(question)
        elif not is_correct:
            self.add_echo_question(question)

        mastery = self.scores["topic_mastery"].setdefault(subject, {})
        level_counts = mastery.setdefault(
            level,
            {"attempted": 0, "correct": 0},
        )
        level_counts["attempted"] += 1
        if is_correct:
            contracts = self.daily_contract_state()
            contracts["correct_answers"] = min(
                1_000_000,
                contracts["correct_answers"] + 1,
            )
            level_counts["correct"] += 1
            self.scores["subject_streaks"][subject] = (
                self.scores["subject_streaks"].get(subject, 0) + 1
            )
        else:
            self.scores["subject_streaks"][subject] = 0

        if record_confidence and self.confidence_choice.get() in ("sure", "unsure"):
            confidence = self.confidence_choice.get()
            confidence_key = f"{confidence}_{'correct' if is_correct else 'wrong'}"
            self.scores["confidence"][confidence_key] += 1
            if confidence == "unsure":
                self.guessed_count += 1

    def reserve_questions(self, questions):
        self.current_game_keys = {
            self.question_key(question)
            for question in questions
        }

    def add_echo_question(self, question):
        question_key = self.question_key(question)
        if any(
            item["question"].strip().casefold() == question_key
            for item in self.scores["echo_questions"]
        ):
            return

        subject = self.subject_for_question(question)
        self.scores["echo_questions"].append({
            "subject": subject,
            "question": question[0],
            "options": list(question[1]),
            "answer": question[2],
            "explanation": question[3],
            "difficulty": question[4],
        })
        self.scores["echo_questions"] = self.scores["echo_questions"][-500:]

    def clear_echo_question(self, question):
        question_key = self.question_key(question)
        self.scores["echo_questions"] = [
            item for item in self.scores["echo_questions"]
            if item["question"].strip().casefold() != question_key
        ]

    def start_echo_practice(self):
        echo_questions = self.scores["echo_questions"]
        if not echo_questions:
            messagebox.showinfo(
                "Nova Echo",
                "Your retry deck is empty. Missed questions will appear here after a quiz.",
            )
            return

        questions = [
            (
                item["question"],
                list(item["options"]),
                item["answer"],
                item["explanation"],
                item["difficulty"],
            )
            for item in echo_questions
        ]
        subjects = list(dict.fromkeys(item["subject"] for item in echo_questions))
        self.start_custom_questions(questions, "Echo", subjects)

    def question_key(self, question):
        return question[0].strip().casefold()

    def get_unused_questions(self, subjects, level="All Levels"):
        """Return a deduplicated pool containing only questions not used by this app."""
        selected_subjects = list(dict.fromkeys(subjects))
        pool = []
        seen = set()
        for subject in selected_subjects:
            for question in BANK.get(subject, []):
                if level != "All Levels" and question[4] != level:
                    continue
                key = self.question_key(question)
                if key in seen:
                    continue
                seen.add(key)
                if key not in self.played_question_keys:
                    pool.append(question)

        if not pool:
            reset_keys = set()
            for subject in selected_subjects:
                for question in BANK.get(subject, []):
                    if level != "All Levels" and question[4] != level:
                        continue
                    reset_keys.add(self.question_key(question))
            self.played_question_keys.difference_update(reset_keys)
            self.scores["played_questions"] = [
                key for key in self.scores["played_questions"]
                if key not in reset_keys
            ]
            save_scores(self.scores)

            pool = []
            seen = set()
            for subject in selected_subjects:
                for question in BANK.get(subject, []):
                    if level != "All Levels" and question[4] != level:
                        continue
                    key = self.question_key(question)
                    if key not in seen:
                        seen.add(key)
                        pool.append(question)

        return pool

    def bookmark_current_question(self):
        question = self.questions[self.index]
        question_key = question[0].strip().casefold()
        bookmarks = self.scores["bookmarks"]
        existing_index = next(
            (
                index for index, item in enumerate(bookmarks)
                if item["question"].strip().casefold() == question_key
            ),
            None,
        )
        if existing_index is None:
            subject = self.subject_for_question(question)
            bookmarks.append({
                "subject": subject,
                "question": question[0],
                "options": list(question[1]),
                "answer": question[2],
                "explanation": question[3],
                "difficulty": question[4],
            })
            self.bookmark_button.config(text="★ SAVED", bg=YELLOW)
        else:
            bookmarks.pop(existing_index)
            self.bookmark_button.config(text="☆ SAVE QUESTION", bg="#A855F7")
        save_scores(self.scores)

    def save_missed_questions(self):
        added = 0
        for missed in self.missed_questions:
            question_data = missed[0]
            question, options, answer, explanation, difficulty = question_data
            question_key = question.strip().casefold()
            if any(
                item["question"].strip().casefold() == question_key
                for item in self.scores["bookmarks"]
            ):
                continue
            self.scores["bookmarks"].append({
                "subject": self.subject_for_question(question_data),
                "question": question,
                "options": list(options),
                "answer": answer,
                "explanation": explanation,
                "difficulty": difficulty,
            })
            added += 1
        save_scores(self.scores)
        messagebox.showinfo(
            "Missed Questions Saved",
            f"{added} new question(s) saved for practice."
            if added
            else "The missed questions are already saved.",
        )

    def show_bookmarks(self):
        self.clear()
        self.make_label(self.root, "SAVED QUESTIONS", 25, YELLOW, True).pack(pady=18)
        bookmarks = self.scores["bookmarks"]
        self.make_label(
            self.root,
            f"{len(bookmarks)} question(s) saved on this device.",
            12,
            MUTED,
        ).pack(pady=(0, 8))

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=25, pady=8)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=canvas.yview)
        cards = tk.Frame(canvas, bg=BG)
        canvas_window = canvas.create_window((0, 0), window=cards, anchor="nw")
        cards.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all")) if event is not None else None,
        )
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(canvas_window, width=event.width),
        )

        if not bookmarks:
            self.make_label(
                cards,
                "Save an interesting question during a game and it will appear here.",
                14,
                MUTED,
                bg=BG,
                wraplength=800,
                justify="center",
            ).pack(pady=35)
        for number, item in enumerate(bookmarks, 1):
            card = tk.Frame(cards, bg=PANEL, padx=14, pady=10)
            card.pack(fill="x", pady=5)
            self.make_label(
                card,
                f"{number}. {item['subject']}  •  {item['difficulty']}",
                11,
                BLUE,
                True,
                bg=PANEL,
            ).pack(anchor="w")
            self.make_label(
                card,
                item["question"],
                13,
                WHITE,
                True,
                bg=PANEL,
                wraplength=800,
                justify="left",
            ).pack(anchor="w", pady=(5, 0))
            self.make_button(
                card,
                "REMOVE",
                lambda question_key=item["question"].strip().casefold(): self.remove_bookmark(question_key),
                RED,
                10,
            ).pack(anchor="e", pady=(4, 0))

        actions = tk.Frame(self.root, bg=BG)
        actions.pack(pady=8)
        self.make_button(
            actions,
            "PRACTISE SAVED",
            self.start_bookmark_practice,
            GREEN,
            20,
        ).pack(side="left", padx=6)
        self.make_button(
            actions,
            "CLEAR SAVED",
            self.clear_bookmarks,
            RED,
            16,
        ).pack(side="left", padx=6)
        self.make_button(
            actions,
            "HOME",
            self.show_home,
            BLUE,
            14,
        ).pack(side="left", padx=6)

    def remove_bookmark(self, question_key):
        self.scores["bookmarks"] = [
            item for item in self.scores["bookmarks"]
            if item["question"].strip().casefold() != question_key
        ]
        save_scores(self.scores)
        self.show_bookmarks()

    def clear_bookmarks(self):
        if not self.scores["bookmarks"]:
            return
        if messagebox.askyesno("Clear Saved Questions", "Remove all saved questions?"):
            self.scores["bookmarks"] = []
            save_scores(self.scores)
            self.show_bookmarks()

    def start_bookmark_practice(self):
        questions = [
            (
                item["question"],
                list(item["options"]),
                item["answer"],
                item["explanation"],
                item["difficulty"],
            )
            for item in self.scores["bookmarks"]
        ]
        if not questions:
            messagebox.showinfo("No Saved Questions", "Save some questions before starting practice.")
            return
        self.start_custom_questions(
            questions,
            "Bookmarks",
            [item["subject"] for item in self.scores["bookmarks"]],
        )

    def show_custom_builder(self):
        window = tk.Toplevel(self.root)
        window.title("Build a Practice Set")
        window.configure(bg=BG)
        window.geometry("440x540")
        window.transient(self.root)
        window.grab_set()

        self.make_label(window, "BUILD YOUR PRACTICE SET", 19, YELLOW, True).pack(pady=16)
        self.make_label(
            window,
            "Choose one or more subjects. Questions are shuffled and never repeated in a set.",
            11,
            MUTED,
            wraplength=380,
            justify="center",
        ).pack(padx=16, pady=(0, 10))

        choices = {}
        subjects_frame = tk.Frame(window, bg=PANEL, padx=12, pady=10)
        subjects_frame.pack(fill="both", expand=True, padx=22, pady=8)
        for index, subject in enumerate(SUBJECTS):
            selected = tk.BooleanVar(value=subject == self.subject.get())
            choices[subject] = selected
            tk.Checkbutton(
                subjects_frame,
                text=subject,
                variable=selected,
                bg=PANEL,
                fg=WHITE,
                selectcolor=CARD,
                activebackground=PANEL,
                activeforeground=WHITE,
                font=("Arial", max(9, round(10 * self.font_scale))),
                anchor="w",
            ).grid(row=index // 2, column=index % 2, sticky="w", padx=7, pady=3)

        controls = tk.Frame(window, bg=BG)
        controls.pack(fill="x", padx=24, pady=6)
        self.make_label(controls, "Level", 11, BLUE, True, bg=BG).pack(side="left", padx=4)
        level_choice = tk.StringVar(value=self.level.get())
        tk.OptionMenu(controls, level_choice, *LEVELS).pack(side="left", padx=4)
        requested = tk.IntVar(value=min(20, self.count.get()))
        self.make_label(controls, "Questions", 11, BLUE, True, bg=BG).pack(side="right", padx=4)
        tk.Spinbox(
            controls,
            from_=10,
            to=500,
            increment=10,
            textvariable=requested,
            width=7,
            font=("Arial", 11),
        ).pack(side="right", padx=4)

        def begin_set():
            selected_subjects = [
                subject for subject, variable in choices.items()
                if variable.get()
            ]
            if not selected_subjects:
                messagebox.showwarning("Choose a Subject", "Select at least one subject.")
                return
            try:
                question_count = int(requested.get())
            except (tk.TclError, ValueError):
                messagebox.showwarning("Invalid Count", "Enter a whole-number question count.")
                return
            if not 1 <= question_count <= 500:
                messagebox.showwarning("Invalid Count", "Choose between 1 and 500 questions.")
                return
            window.destroy()
            self.start_custom_practice(
                selected_subjects,
                level_choice.get(),
                question_count,
            )

        self.make_button(window, "START CUSTOM SET", begin_set, GREEN, 22).pack(pady=12)

    def show_question_studio(self):
        self.clear()
        self.make_label(self.root, "NOVA QUEST STUDIO", 26, YELLOW, True).pack(
            pady=(16, 4)
        )
        self.make_label(
            self.root,
            "Write your own quiz packs and share them as safe, offline JSON files.",
            12,
            MUTED,
        ).pack(pady=(0, 10))
        controls = tk.Frame(self.root, bg=BG)
        controls.pack(pady=(0, 8))
        self.make_button(
            controls,
            "CREATE QUESTION",
            self.open_question_editor,
            GREEN,
            19,
        ).pack(side="left", padx=6)
        self.make_button(
            controls,
            "IMPORT QUESTION PACK",
            self.import_creator_pack,
            BLUE,
            22,
        ).pack(side="left", padx=6)

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=45, pady=4)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        pack_canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        pack_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=pack_canvas.yview)
        pack_list = tk.Frame(pack_canvas, bg=BG)
        canvas_window = pack_canvas.create_window(
            (0, 0),
            window=pack_list,
            anchor="nw",
        )
        pack_list.bind(
            "<Configure>",
            lambda event: pack_canvas.configure(
                scrollregion=(0, 0, event.width, event.height)
            ),
        )
        pack_canvas.bind(
            "<Configure>",
            lambda event: pack_canvas.itemconfigure(
                canvas_window,
                width=event.width,
            ),
        )
        pack_canvas.bind(
            "<MouseWheel>",
            lambda event: pack_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        pack_names = sorted(
            {
                item["pack"]
                for item in self.scores["creator_questions"]
            },
            key=str.casefold,
        )
        if not pack_names:
            self.make_label(
                pack_list,
                "Your studio is empty. Create your first question or import a pack to get started.",
                14,
                WHITE,
                True,
                bg=PANEL,
                wraplength=700,
                justify="center",
                padx=20,
                pady=20,
            ).pack(fill="x", pady=8)

        for pack_name in pack_names:
            questions = [
                item
                for item in self.scores["creator_questions"]
                if item["pack"].casefold() == pack_name.casefold()
            ]
            subjects = ", ".join(sorted({
                item["subject"] for item in questions
            }))
            card = tk.Frame(pack_list, bg=PANEL, padx=14, pady=10)
            card.pack(fill="x", pady=5)
            details = tk.Frame(card, bg=PANEL)
            details.pack(side="left", fill="x", expand=True)
            self.make_label(
                details,
                pack_name.upper(),
                14,
                YELLOW,
                True,
                bg=PANEL,
            ).pack(anchor="w")
            self.make_label(
                details,
                f"{len(questions)} questions  •  {subjects}",
                10,
                MUTED,
                False,
                bg=PANEL,
                wraplength=560,
                justify="left",
            ).pack(anchor="w", pady=(3, 0))
            actions = tk.Frame(card, bg=PANEL)
            actions.pack(side="right")
            self.make_button(
                actions,
                "PLAY",
                lambda name=pack_name: self.play_creator_pack(name),
                GREEN,
                8,
            ).grid(row=0, column=0, padx=3, pady=2)
            self.make_button(
                actions,
                "EXPORT",
                lambda name=pack_name: self.export_creator_pack(name),
                BLUE,
                8,
            ).grid(row=0, column=1, padx=3, pady=2)
            self.make_button(
                actions,
                "DELETE",
                lambda name=pack_name: self.delete_creator_pack(name),
                RED,
                8,
            ).grid(row=0, column=2, padx=3, pady=2)

        self.make_button(
            self.root,
            "BACK TO TOOLKIT",
            self.show_learning_toolkit,
            PURPLE,
            18,
        ).pack(pady=(4, 10))

    def open_question_editor(self):
        if len(self.scores["creator_questions"]) >= MAX_CUSTOM_QUESTIONS:
            messagebox.showwarning(
                "Studio Limit",
                f"You can save up to {MAX_CUSTOM_QUESTIONS} questions on this device.",
            )
            return

        window = tk.Toplevel(self.root)
        window.title("Create a KIDNOVA Question")
        window.configure(bg=BG)
        window.geometry("640x690")
        window.minsize(580, 620)
        window.transient(self.root)
        window.grab_set()
        self.make_label(window, "WRITE A QUESTION", 20, YELLOW, True).pack(pady=12)

        form = tk.Frame(window, bg=PANEL, padx=18, pady=14)
        form.pack(fill="both", expand=True, padx=20, pady=6)

        pack_name = tk.StringVar(value="My First Pack")
        subject = tk.StringVar(value=self.subject.get())
        difficulty = tk.StringVar(value="Easy")
        answer_index = tk.IntVar(value=0)

        self.make_label(form, "PACK NAME", 10, BLUE, True, bg=PANEL).grid(
            row=0, column=0, sticky="w", pady=4
        )
        tk.Entry(form, textvariable=pack_name, font=("Arial", 11)).grid(
            row=0, column=1, sticky="ew", padx=(10, 0), pady=4
        )
        self.make_label(form, "SUBJECT", 10, BLUE, True, bg=PANEL).grid(
            row=1, column=0, sticky="w", pady=4
        )
        tk.OptionMenu(form, subject, *SUBJECTS).grid(
            row=1, column=1, sticky="ew", padx=(10, 0), pady=4
        )
        self.make_label(form, "DIFFICULTY", 10, BLUE, True, bg=PANEL).grid(
            row=2, column=0, sticky="w", pady=4
        )
        tk.OptionMenu(form, difficulty, "Easy", "Medium", "Hard").grid(
            row=2, column=1, sticky="ew", padx=(10, 0), pady=4
        )
        self.make_label(form, "QUESTION", 10, BLUE, True, bg=PANEL).grid(
            row=3, column=0, sticky="w", pady=4
        )
        question_entry = tk.Entry(form, font=("Arial", 11))
        question_entry.grid(
            row=3, column=1, sticky="ew", padx=(10, 0), pady=4
        )
        self.make_label(
            form,
            "FOUR ANSWERS\nSelect the correct one:",
            10,
            BLUE,
            True,
            bg=PANEL,
            justify="left",
        ).grid(row=4, column=0, sticky="nw", pady=6)

        option_entries = []
        options_frame = tk.Frame(form, bg=PANEL)
        options_frame.grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=4)
        for index in range(4):
            row = tk.Frame(options_frame, bg=PANEL)
            row.pack(fill="x", pady=2)
            tk.Radiobutton(
                row,
                text=f"{chr(65 + index)}",
                variable=answer_index,
                value=index,
                bg=PANEL,
                fg=WHITE,
                selectcolor=CARD,
                activebackground=PANEL,
                activeforeground=WHITE,
            ).pack(side="left")
            entry = tk.Entry(row, font=("Arial", 10))
            entry.pack(side="left", fill="x", expand=True, padx=5)
            option_entries.append(entry)

        self.make_label(form, "EXPLANATION", 10, BLUE, True, bg=PANEL).grid(
            row=5, column=0, sticky="nw", pady=6
        )
        explanation_entry = tk.Text(form, height=4, wrap="word", font=("Arial", 10))
        explanation_entry.grid(
            row=5, column=1, sticky="nsew", padx=(10, 0), pady=4
        )
        form.grid_columnconfigure(1, weight=1)
        form.grid_rowconfigure(5, weight=1)

        def save_question():
            item = {
                "pack": pack_name.get(),
                "subject": subject.get(),
                "question": question_entry.get(),
                "options": [entry.get() for entry in option_entries],
                "answer": answer_index.get(),
                "explanation": explanation_entry.get("1.0", "end").strip(),
                "difficulty": difficulty.get(),
            }
            try:
                cleaned = validate_creator_question(item)
            except ValueError as error:
                messagebox.showwarning(
                    "Question Needs More Detail",
                    str(error),
                    parent=window,
                )
                return

            key = (
                cleaned["pack"].casefold(),
                cleaned["question"].casefold(),
            )
            if any(
                (
                    existing["pack"].casefold(),
                    existing["question"].casefold(),
                ) == key
                for existing in self.scores["creator_questions"]
            ):
                messagebox.showwarning(
                    "Question Already Exists",
                    "That question is already in this pack.",
                    parent=window,
                )
                return
            if len(self.scores["creator_questions"]) >= MAX_CUSTOM_QUESTIONS:
                messagebox.showwarning(
                    "Studio Limit",
                    f"You can save up to {MAX_CUSTOM_QUESTIONS} questions.",
                    parent=window,
                )
                return
            self.scores["creator_questions"].append(cleaned)
            save_scores(self.scores)
            window.destroy()
            self.show_question_studio()

        actions = tk.Frame(window, bg=BG)
        actions.pack(pady=8)
        self.make_button(actions, "SAVE QUESTION", save_question, GREEN, 18).pack(
            side="left",
            padx=5,
        )
        self.make_button(
            actions,
            "CANCEL",
            window.destroy,
            "#475569",
            12,
        ).pack(side="left", padx=5)

    def play_creator_pack(self, pack_name):
        pack_questions = [
            item
            for item in self.scores["creator_questions"]
            if item["pack"].casefold() == pack_name.casefold()
        ]
        if not pack_questions:
            messagebox.showinfo("Empty Pack", "Add a question before playing this pack.")
            return
        questions = [
            (
                item["question"],
                list(item["options"]),
                item["answer"],
                item["explanation"],
                item["difficulty"],
            )
            for item in pack_questions
        ]
        self.creator_active_pack = pack_name
        self.start_custom_questions(
            questions,
            "Creator",
            sorted({item["subject"] for item in pack_questions}),
        )

    def export_creator_pack(self, pack_name):
        questions = [
            {key: value for key, value in item.items() if key != "pack"}
            for item in self.scores["creator_questions"]
            if item["pack"].casefold() == pack_name.casefold()
        ]
        if not questions:
            messagebox.showinfo("Empty Pack", "There are no questions to export.")
            return
        safe_name = "".join(
            character if character.isalnum() or character in " -_" else "_"
            for character in pack_name
        ).strip() or "kidnova-pack"
        path = filedialog.asksaveasfilename(
            title="Export KIDNOVA Question Pack",
            defaultextension=".json",
            filetypes=[("KIDNOVA question packs", "*.json")],
            initialfile=f"{safe_name}.json",
        )
        if not path:
            return
        data = {
            "format": CUSTOM_PACK_FORMAT,
            "version": CUSTOM_PACK_VERSION,
            "pack_name": pack_name,
            "questions": questions,
        }
        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2, ensure_ascii=False)
        except (OSError, ValueError) as error:
            messagebox.showerror(
                "Export Failed",
                f"Could not export this question pack:\n{error}",
            )
            return
        messagebox.showinfo(
            "Pack Exported",
            f"{len(questions)} questions were exported. The pack contains no player profile data.",
        )

    def import_creator_pack(self):
        path = filedialog.askopenfilename(
            title="Import a KIDNOVA Question Pack",
            filetypes=[("KIDNOVA question packs", "*.json")],
        )
        if not path:
            return
        try:
            if os.path.getsize(path) > 1_000_000:
                raise ValueError("Question pack files must be 1 MB or smaller.")
            with open(path, "r", encoding="utf-8") as file:
                pack_name, questions = parse_creator_pack(json.load(file))
        except (OSError, UnicodeError, ValueError) as error:
            messagebox.showerror(
                "Import Failed",
                f"This question pack could not be imported:\n{error}",
            )
            return

        existing_packs = {
            item["pack"].casefold(): item["pack"]
            for item in self.scores["creator_questions"]
        }
        existing_questions = {
            (item["pack"].casefold(), item["question"].casefold())
            for item in self.scores["creator_questions"]
        }
        additions = []
        for item in questions:
            canonical_pack = existing_packs.get(
                item["pack"].casefold(),
                item["pack"],
            )
            item["pack"] = canonical_pack
            key = (canonical_pack.casefold(), item["question"].casefold())
            if key not in existing_questions:
                existing_questions.add(key)
                additions.append(item)
        if len(self.scores["creator_questions"]) + len(additions) > MAX_CUSTOM_QUESTIONS:
            messagebox.showerror(
                "Studio Limit",
                f"Importing this pack would exceed {MAX_CUSTOM_QUESTIONS} saved questions.",
            )
            return
        if not additions:
            messagebox.showinfo(
                "Pack Already Added",
                "Every question in that pack is already saved.",
            )
            return
        self.scores["creator_questions"].extend(additions)
        save_scores(self.scores)
        messagebox.showinfo(
            "Pack Imported",
            f"Added {len(additions)} questions to '{pack_name}'.",
        )
        self.show_question_studio()

    def delete_creator_pack(self, pack_name):
        if not messagebox.askyesno(
            "Delete Question Pack",
            f"Delete every locally saved question in '{pack_name}'?",
        ):
            return
        self.scores["creator_questions"] = [
            item
            for item in self.scores["creator_questions"]
            if item["pack"].casefold() != pack_name.casefold()
        ]
        save_scores(self.scores)
        self.show_question_studio()

    def start_custom_practice(self, subjects, level, requested):
        self.custom_level = level
        self.custom_count = requested
        pool = self.get_unused_questions(subjects, level)
        self.start_custom_questions(pool, "Custom", subjects, requested)

    def show_campaign(self):
        self.clear()
        campaign = self.scores["campaign"]
        total_stars = sum(campaign["stage_stars"])

        self.make_label(self.root, "THE NOVA FRONTIER", 27, YELLOW, True).pack(
            pady=(16, 4)
        )
        self.make_label(
            self.root,
            "Earn 1/2/3 stars at 50%/70%/90%. Score 100% to open the next stage; "
            "win each boss challenge to collect its relic.",
            12,
            MUTED,
            wraplength=800,
            justify="center",
        ).pack(pady=(0, 10))
        progress = tk.Frame(self.root, bg=PANEL, padx=16, pady=9)
        progress.pack(fill="x", padx=35, pady=(0, 8))
        self.make_label(
            progress,
            f"STAR MAP  {total_stars}/{len(CAMPAIGN_STAGES) * 3}",
            12,
            YELLOW,
            True,
            bg=PANEL,
        ).pack(side="left")
        self.make_label(
            progress,
            f"BOSS RELICS  {len(campaign['relics'])}/3",
            12,
            GREEN,
            True,
            bg=PANEL,
        ).pack(side="right")

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=35, pady=4)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        campaign_canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        campaign_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=campaign_canvas.yview)
        stage_list = tk.Frame(campaign_canvas, bg=BG)
        canvas_window = campaign_canvas.create_window(
            (0, 0),
            window=stage_list,
            anchor="nw",
        )
        stage_list.bind(
            "<Configure>",
            lambda event: campaign_canvas.configure(
                scrollregion=(0, 0, event.width, event.height)
            ),
        )
        campaign_canvas.bind(
            "<Configure>",
            lambda event: campaign_canvas.itemconfigure(
                canvas_window,
                width=event.width,
            ),
        )
        campaign_canvas.bind(
            "<MouseWheel>",
            lambda event: campaign_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        current_region = None
        for index, (region, title, subject, story, boss) in enumerate(
            CAMPAIGN_STAGES
        ):
            if region != current_region:
                current_region = region
                self.make_label(
                    stage_list,
                    region,
                    14,
                    BLUE,
                    True,
                    bg=BG,
                ).pack(anchor="w", pady=(8, 3))

            card = tk.Frame(stage_list, bg=PANEL, padx=12, pady=8)
            card.pack(fill="x", pady=3)
            locked = index > campaign["unlocked_stage"]
            best_stars = campaign["stage_stars"][index]
            if locked:
                status = "LOCKED - score 100% in the previous challenge"
                status_color = MUTED
            elif best_stars:
                status = f"BEST STARS: {best_stars}/3"
                if boss and index in campaign["relics"]:
                    status += "  |  RELIC FOUND"
                status_color = GREEN
            else:
                status = "READY TO EXPLORE"
                status_color = YELLOW

            label_column = tk.Frame(card, bg=PANEL)
            label_column.pack(side="left", fill="x", expand=True)
            difficulty = ("EASY", "MEDIUM", "HARD")[index // 3]
            question_count = 10 if boss else 5
            challenge_type = (
                f"BOSS  |  {difficulty}  |  {question_count} QUESTIONS"
                if boss
                else f"{subject.upper()}  |  {difficulty}  |  {question_count} QUESTIONS"
            )
            self.make_label(
                label_column,
                f"{index + 1:02d}. {title}  |  {challenge_type}",
                12,
                WHITE,
                True,
                bg=PANEL,
                justify="left",
            ).pack(anchor="w")
            self.make_label(
                label_column,
                f"{story}\n{status}",
                10,
                status_color,
                False,
                bg=PANEL,
                wraplength=650,
                justify="left",
            ).pack(anchor="w", pady=(3, 0))
            button = self.make_button(
                card,
                "LOCKED" if locked else "PLAY AGAIN" if best_stars else "START",
                lambda stage_index=index: self.start_campaign_stage(stage_index),
                "#D97706" if boss else PURPLE,
                12,
            )
            button.pack(side="right", padx=(10, 0))
            if locked:
                button.config(state="disabled")

        self.make_button(
            self.root,
            "BACK TO HOME",
            self.show_home,
            BLUE,
            18,
        ).pack(pady=(4, 10))

    def start_campaign_stage(self, stage_index):
        campaign = self.scores["campaign"]
        if not 0 <= stage_index < len(CAMPAIGN_STAGES):
            messagebox.showerror("Campaign Stage", "That campaign stage does not exist.")
            return
        if stage_index > campaign["unlocked_stage"]:
            messagebox.showinfo(
                "Stage Locked",
                "Score 100% in the previous story challenge to unlock this stage.",
            )
            return

        _, _, subject, _, boss = CAMPAIGN_STAGES[stage_index]
        difficulty = ("Easy", "Medium", "Hard")[stage_index // 3]
        subject_questions = BANK.get(subject, [])
        questions = [
            question
            for question in subject_questions
            if question[4] == difficulty
        ]
        question_count = 10 if boss else 5
        if len(questions) < question_count:
            questions = list(subject_questions)
        if not questions:
            messagebox.showerror(
                "Campaign Cannot Start",
                f"No questions are available for the {subject} stage.",
            )
            return

        self.campaign_stage_index = stage_index
        self.start_custom_questions(
            questions,
            "Campaign",
            [subject],
            question_count,
        )

    def start_custom_questions(self, questions, mode, subjects, requested=None):
        self.current_game_keys = set()
        unique_questions = []
        seen = set()
        for question in questions:
            key = question[0].strip().casefold()
            if (
                key not in seen
                and (
                    mode in ("Bookmarks", "Echo", "Campaign", "Creator")
                    or key not in self.played_question_keys
                )
            ):
                seen.add(key)
                unique_questions.append(question)
        random.shuffle(unique_questions)
        if not unique_questions:
            messagebox.showerror("No Questions", "No unique questions match this practice set.")
            return
        if requested is not None and int(requested) > len(unique_questions):
            messagebox.showinfo(
                "Unique Pool Limit",
                f"Only {len(unique_questions)} distinct questions match your filters. "
                "The set will not repeat any questions.",
            )
        limit = len(unique_questions) if requested is None else min(
            max(1, int(requested)),
            len(unique_questions),
        )
        self.custom_subjects = list(dict.fromkeys(subjects))
        self.questions = unique_questions[:limit]
        self.game_mode = mode
        self.fusion_subjects = []
        self.reserve_questions(self.questions)
        self.index = 0
        self.correct = 0
        self.wrong = 0
        self.guessed_count = 0
        self.streak = 0
        self.hints_used = 0
        self.missed_questions = []
        self.start_time = time.monotonic()
        self.show_question()

    def get_question_pool(self):
        subject = self.subject.get()
        level = self.level.get()
        unique_pool = self.get_unused_questions([subject], level)
        random.shuffle(unique_pool)
        return unique_pool

    def start_fusion_game(self):
        """Let the player choose subjects and settings for a Fusion challenge."""
        window = tk.Toplevel(self.root)
        window.title("Nova Fusion Lab")
        window.configure(bg=BG)
        window.geometry("500x600")
        window.transient(self.root)
        window.grab_set()

        self.make_label(window, "BUILD YOUR NOVA FUSION", 20, YELLOW, True).pack(pady=16)
        self.make_label(
            window,
            "Choose at least two subjects, a difficulty, and how many questions to play.",
            11,
            MUTED,
            wraplength=430,
            justify="center",
        ).pack(padx=18, pady=(0, 10))

        default_subjects = self.fusion_subjects
        if len(default_subjects) < 2:
            current_subject = self.subject.get()
            next_subject = SUBJECTS[
                (SUBJECTS.index(current_subject) + 1) % len(SUBJECTS)
            ]
            default_subjects = [current_subject, next_subject]

        choices = {}
        subjects_frame = tk.Frame(window, bg=PANEL, padx=14, pady=12)
        subjects_frame.pack(fill="both", expand=True, padx=24, pady=8)
        for index, subject in enumerate(SUBJECTS):
            selected = tk.BooleanVar(
                master=window,
                value=subject in default_subjects,
            )
            choices[subject] = selected
            tk.Checkbutton(
                subjects_frame,
                text=subject,
                variable=selected,
                bg=PANEL,
                fg=WHITE,
                selectcolor=CARD,
                activebackground=PANEL,
                activeforeground=WHITE,
                font=("Arial", max(9, round(10 * self.font_scale))),
                anchor="w",
            ).grid(row=index // 2, column=index % 2, sticky="w", padx=8, pady=4)

        controls = tk.Frame(window, bg=BG)
        controls.pack(fill="x", padx=24, pady=8)
        self.make_label(controls, "Difficulty", 11, BLUE, True, bg=BG).grid(
            row=0, column=0, padx=6, pady=4
        )
        self.make_label(controls, "Questions", 11, BLUE, True, bg=BG).grid(
            row=0, column=1, padx=6, pady=4
        )
        level_choice = tk.StringVar(value=self.fusion_level)
        level_menu = tk.OptionMenu(controls, level_choice, *LEVELS)
        level_menu.grid(row=1, column=0, padx=6, pady=4, sticky="ew")
        count_choice = tk.IntVar(value=self.fusion_count)
        count_menu = tk.OptionMenu(controls, count_choice, *COUNTS)
        count_menu.grid(row=1, column=1, padx=6, pady=4, sticky="ew")
        controls.grid_columnconfigure(0, weight=1)
        controls.grid_columnconfigure(1, weight=1)

        def begin_fusion():
            selected_subjects = [
                subject for subject, variable in choices.items()
                if variable.get()
            ]
            if len(selected_subjects) < 2:
                messagebox.showwarning(
                    "Choose More Subjects",
                    "Select at least two subjects for Nova Fusion.",
                    parent=window,
                )
                return

            selected_count = int(count_choice.get())
            selected_level = level_choice.get()
            window.destroy()
            self.fusion_subjects = selected_subjects
            self.fusion_level = selected_level
            self.fusion_count = selected_count
            self.run_fusion_game(selected_subjects, selected_level, selected_count)

        self.make_button(window, "START FUSION", begin_fusion, GREEN, 20).pack(pady=14)

    def run_fusion_game(self, subjects, selected_level, requested):
        """Start a randomized, no-repeat set from the selected subjects."""
        self.current_game_keys = set()
        fusion_pool = self.get_unused_questions(subjects, selected_level)

        unique_fusion_pool = []
        seen_fusion_questions = set()
        for question in fusion_pool:
            question_key = question[0].strip().casefold()
            if question_key not in seen_fusion_questions:
                seen_fusion_questions.add(question_key)
                unique_fusion_pool.append(question)
        if not unique_fusion_pool:
            messagebox.showerror(
                "Fusion Lab Could Not Start",
                "No unused questions match the selected subjects and difficulty.",
            )
            return

        random.shuffle(unique_fusion_pool)
        if len(unique_fusion_pool) < requested:
            messagebox.showinfo(
                "Unique Pool Limit",
                f"Only {len(unique_fusion_pool)} distinct questions match your filters. "
                "The Fusion set will not repeat any questions.",
            )
        self.game_mode = "Fusion"
        self.fusion_subjects = list(subjects)
        self.questions = unique_fusion_pool[:requested]
        self.reserve_questions(self.questions)
        self.index = 0
        self.correct = 0
        self.wrong = 0
        self.guessed_count = 0
        self.streak = 0
        self.hints_used = 0
        self.missed_questions = []
        self.start_time = time.monotonic()
        self.show_question()

    def start_adaptive_game(self):
        """Start a journey that raises or lowers difficulty from live accuracy."""
        self.current_game_keys = set()
        subject = self.subject.get()
        starting_level = self.level.get()
        if starting_level == "All Levels":
            starting_level = "Easy"
        available_subject_pool = self.get_unused_questions([subject], "All Levels")

        pool = []
        seen_questions = set()
        levels = ["Easy", "Medium", "Hard"]
        starting_index = levels.index(starting_level)
        requested = int(self.count.get())

        for offset in range(requested):
            if offset < 3:
                selected_level = levels[starting_index]
            elif offset < 7:
                selected_level = levels[min(2, starting_index + 1)]
            else:
                selected_level = levels[max(0, starting_index)]
            level_pool = [
                question for question in available_subject_pool
                if question[4] == selected_level
                and question[0].strip().casefold() not in self.played_question_keys
            ]
            level_pool = [
                question for question in level_pool
                if question[0].strip().casefold() not in seen_questions
            ]
            if not level_pool:
                level_pool = [
                    question for question in available_subject_pool
                    if question[0].strip().casefold() not in seen_questions
                    and question[0].strip().casefold()
                    not in self.played_question_keys
                ]
            if not level_pool:
                break

            selected_question = random.choice(level_pool)
            pool.append(selected_question)
            seen_questions.add(selected_question[0].strip().casefold())

        if not pool:
            messagebox.showerror("Adaptive Journey", "No questions are available for this journey.")
            return

        if len(pool) < requested:
            messagebox.showinfo(
                "Unique Pool Limit",
                f"Only {len(pool)} distinct questions are available for this journey. "
                "The run will not repeat questions.",
            )
        self.questions = pool
        self.game_mode = "Adaptive"
        self.fusion_subjects = []
        self.reserve_questions(self.questions)
        self.adaptive_level = starting_level
        self.adaptive_history = []
        self.index = 0
        self.correct = 0
        self.wrong = 0
        self.guessed_count = 0
        self.streak = 0
        self.hints_used = 0
        self.missed_questions = []
        self.start_time = time.monotonic()
        self.show_question()

    def start_game(self):
        self.current_game_keys = set()
        self.game_mode = "Quiz"
        self.fusion_subjects = []
        pool = self.get_question_pool()
        requested = int(self.count.get())

        if not pool:
            messagebox.showerror("No Questions", "No questions available for this filter!")
            return

        if self.subject.get() == "Maths":
            if requested > len(pool):
                messagebox.showinfo(
                    "Unique Pool Limit",
                    f"There are {len(pool)} distinct questions for this selection. "
                    f"Running them without repeats.",
                )
            self.questions = pool[: min(requested, len(pool))]
        else:
            if requested > len(pool):
                messagebox.showinfo(
                    "Unique Pool Limit",
                    f"There are {len(pool)} unique questions for this selection. "
                    f"Running all {len(pool)} without repeats!",
                )
            self.questions = pool[: min(requested, len(pool))]

        self.reserve_questions(self.questions)
        self.index = 0
        self.correct = 0
        self.wrong = 0
        self.guessed_count = 0
        self.streak = 0
        self.hints_used = 0
        self.missed_questions = []
        self.start_time = time.monotonic()

        self.show_question()

    def show_question(self):
        self.clear()

        if self.index >= len(self.questions):
            self.finish_game()
            return

        question_key = self.questions[self.index][0].strip().casefold()
        if (
            self.game_mode not in ("Bookmarks", "Echo")
            and question_key not in self.played_question_keys
        ):
            self.played_question_keys.add(question_key)
            self.scores["played_questions"].append(question_key)
            save_scores(self.scores)
        self.current_game_keys.add(question_key)

        self.answered = False
        self.hint_used_for_question = False
        self.freeze_used_for_question = False
        self.quiz_paused = False
        self.paused_seconds = 0.0

        question, options, _, _, difficulty = self.questions[self.index]

        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=25, pady=(12, 8))

        subject_badge = tk.Frame(top, bg=PURPLE, padx=12, pady=7)
        subject_badge.pack(side="left")
        if self.game_mode == "Fusion":
            subject_text = f"NOVA FUSION  •  {' + '.join(self.fusion_subjects).upper()}  •  {difficulty.upper()}"
            subject_color = "#D946EF"
        elif self.game_mode == "Campaign":
            stage = CAMPAIGN_STAGES[self.campaign_stage_index]
            subject_text = (
                f"NOVA FRONTIER  •  {stage[1].upper()}  •  {difficulty.upper()}"
            )
            subject_color = "#D97706"
        elif self.game_mode == "Creator":
            subject_text = (
                f"QUEST STUDIO  •  {self.creator_active_pack.upper()}  •  "
                f"{difficulty.upper()}"
            )
            subject_color = "#0891B2"
        elif self.game_mode in ("Custom", "Bookmarks", "Echo"):
            subjects = " + ".join(self.custom_subjects)
            mode = (
                "SAVED QUESTIONS"
                if self.game_mode == "Bookmarks"
                else "NOVA ECHO RETRY"
                if self.game_mode == "Echo"
                else "CUSTOM PRACTICE"
            )
            subject_text = f"{mode}  •  {subjects.upper()}  •  {difficulty.upper()}"
            subject_color = "#0F766E"
        elif self.game_mode == "Adaptive":
            subject_text = f"ADAPTIVE JOURNEY  •  {self.subject.get().upper()}  •  {difficulty.upper()}"
            subject_color = "#C2410C"
        else:
            subject_text = f"{self.subject.get().upper()}  •  {difficulty.upper()}"
            subject_color = PURPLE
        subject_badge.config(bg=subject_color)
        self.make_label(
            subject_badge,
            subject_text,
            13,
            WHITE,
            True,
            bg=subject_color,
        ).pack()

        timer_badge = tk.Frame(top, bg="#7C2D12", padx=12, pady=7)
        timer_badge.pack(side="right")
        self.timer_label = self.make_label(
            timer_badge,
            f"TIME  {QUESTION_TIME_LIMIT}s",
            13,
            YELLOW,
            True,
            bg="#7C2D12",
        )
        self.timer_label.pack()

        question_badge = tk.Frame(top, bg=CARD, padx=12, pady=7)
        question_badge.pack(side="right", padx=(0, 10))
        self.make_label(
            question_badge,
            f"QUESTION {self.index + 1}/{len(self.questions)}",
            13,
            BLUE,
            True,
            bg=CARD,
        ).pack()

        progress = tk.Frame(self.root, bg="#17203D", height=11)
        progress.pack(fill="x", padx=30, pady=(4, 8))

        progress_width = max(1, int(940 * (self.index + 1) / len(self.questions)))
        bar = tk.Frame(progress, bg=GREEN, height=11, width=progress_width)
        bar.pack(side="left")

        stats = tk.Frame(self.root, bg=PANEL, padx=12, pady=8)
        stats.pack(fill="x", padx=30, pady=(5, 10))

        for label, value, color in (
            ("CORRECT", str(self.correct), GREEN),
            ("WRONG", str(self.wrong), RED),
            ("STREAK", str(self.streak), YELLOW),
            ("COINS", f"{self.scores['coins']:.1f}", BLUE),
        ):
            stat = tk.Frame(stats, bg=CARD, padx=12, pady=6)
            stat.pack(side="left", expand=True, fill="x", padx=5)
            self.make_label(stat, label, 9, MUTED, True, bg=CARD).pack()
            self.make_label(stat, value, 16, color, True, bg=CARD).pack()

        outer_card = tk.Frame(self.root, bg=BLUE, padx=3, pady=3)
        outer_card.pack(fill="both", expand=True, padx=45, pady=(8, 10))

        card = tk.Frame(outer_card, bg=CARD, padx=24, pady=16)
        card.pack(fill="both", expand=True)

        nova_banner = tk.Frame(card, bg="#1D355D", padx=12, pady=7)
        nova_banner.pack(pady=(0, 12))
        self.make_label(nova_banner, "✦  NOVA CHALLENGE  ✦", 15, YELLOW, True, bg="#1D355D").pack()

        self.make_label(
            card,
            question,
            20,
            WHITE,
            True,
            bg=CARD,
            wraplength=800,
            justify="center",
        ).pack(pady=(4, 14))

        question_tools = tk.Frame(card, bg=CARD)
        question_tools.pack(fill="x", pady=(0, 7))
        is_bookmarked = any(
            item["question"].strip().casefold() == question.strip().casefold()
            for item in self.scores["bookmarks"]
        )
        self.bookmark_button = self.make_button(
            question_tools,
            "★ SAVED" if is_bookmarked else "☆ SAVE QUESTION",
            self.bookmark_current_question,
            YELLOW if is_bookmarked else "#A855F7",
            18,
        )
        self.bookmark_button.pack(side="left", padx=8)
        self.confidence_choice = tk.StringVar(value="")
        confidence_frame = tk.Frame(question_tools, bg=CARD)
        confidence_frame.pack(side="right", padx=8)
        self.make_label(
            confidence_frame,
            "How sure are you?",
            10,
            MUTED,
            True,
            bg=CARD,
        ).pack(side="left", padx=5)
        self.confidence_buttons = []
        for label, value in (("Guessing", "unsure"), ("Confident", "sure")):
            confidence_button = tk.Radiobutton(
                confidence_frame,
                text=label,
                variable=self.confidence_choice,
                value=value,
                bg=CARD,
                fg=WHITE,
                selectcolor=PANEL,
                activebackground=CARD,
                activeforeground=WHITE,
                font=("Arial", max(8, round(9 * self.font_scale))),
            )
            confidence_button.pack(side="left", padx=3)
            self.confidence_buttons.append(confidence_button)

        self.option_buttons = []
        option_colors = ["#284A73", "#4C3478", "#315D54", "#72512C"]
        option_hover = ["#356E9D", "#6847A5", "#3E8073", "#9A7040"]

        for i, option in enumerate(options):
            button = tk.Button(
                card,
                text=f"{chr(65+i)}   {option}",
                command=lambda choice=i: self.check_answer(choice),
                bg=option_colors[i],
                fg=WHITE,
                activebackground=option_hover[i],
                activeforeground=WHITE,
                font=("Arial", max(9, round(13 * self.font_scale)), "bold"),
                relief="flat",
                borderwidth=0,
                cursor="hand2",
                pady=11,
                padx=16,
                wraplength=700,
            )
            button.pack(fill="x", pady=4)

            normal_color = option_colors[i]
            hover_color = option_hover[i]
            button.bind("<Enter>", lambda event, c=hover_color: event.widget.config(bg=c))
            button.bind("<Leave>", lambda event, c=normal_color: event.widget.config(bg=c))
            self.option_buttons.append(button)

        bottom = tk.Frame(self.root, bg=BG)
        bottom.pack(pady=(6, 10))

        self.hint_button = self.make_button(bottom, "50:50", self.show_hint, YELLOW, 13)
        self.hint_button.pack(side="left", padx=8)
        self.freeze_button = self.make_button(bottom, "+5 SEC", self.freeze_timer, "#10B981", 13)
        self.freeze_button.pack(side="left", padx=8)
        self.pause_button = self.make_button(bottom, "Ⅱ PAUSE", self.toggle_pause, "#A855F7", 13)
        self.pause_button.pack(side="left", padx=8)
        self.make_button(bottom, "↷ SKIP", self.skip_question, BLUE, 13).pack(side="left", padx=8)
        self.make_button(bottom, "⌂ HOME", self.show_home, RED, 13).pack(side="left", padx=8)

        self.time_left = QUESTION_TIME_LIMIT
        self.question_deadline = time.monotonic() + QUESTION_TIME_LIMIT
        self.timer_job = self.root.after(1000, self.run_timer)

    def run_timer(self):
        self.timer_job = None
        if self.answered:
            return

        remaining = max(0, math.ceil(self.question_deadline - time.monotonic()))
        self.time_left = remaining
        self.timer_label.config(
            text=f"TIME  {remaining}s",
            fg=RED if remaining <= 5 else YELLOW,
        )
        if remaining > 0:
            play_timer_tick()

        if self.time_left <= 0:
            self.time_up()
            return

        delay_ms = max(
            1,
            min(1000, int((self.question_deadline - time.monotonic()) * 1000)),
        )
        self.timer_job = self.root.after(delay_ms, self.run_timer)

    def stop_timer(self):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def check_answer(self, choice):
        if self.answered:
            return

        self.answered = True
        self.stop_timer()

        _, options, answer, explanation, _ = self.questions[self.index]
        explanation_title = (
            "FUSION EXPLANATION"
            if self.game_mode == "Fusion"
            else "MATHS EXPLANATION"
            if self.subject_for_question(self.questions[self.index]) == "Maths"
            else "EXPLANATION"
        )
        formatted_explanation = format_explanation(explanation, options[answer])

        for button in self.option_buttons:
            button.config(state="disabled")
        for button in self.confidence_buttons:
            button.config(state="disabled")

        if choice == answer:
            play_correct_answer_sound()
            self.correct += 1
            self.streak += 1
            self.scores["best_streak"] = max(
                self.scores["best_streak"],
                self.streak,
            )
            if self.game_mode == "Adaptive":
                self.adaptive_history.append(True)
            self.scores["mission_correct"] = min(
                self.scores["mission_target"],
                self.scores["mission_correct"] + 1,
            )
            if self.scores["mission_correct"] >= self.scores["mission_target"]:
                if not self.scores["mission_reward_claimed"]:
                    self.scores["mission_reward_claimed"] = True
                    self.scores["coins"] = round(self.scores["coins"] + 25, 1)
                    self.scores["xp"] += 50
            if self.streak > 0 and self.streak % 5 == 0:
                self.scores["shield"] = min(3, self.scores["shield"] + 1)

            if self.game_mode == "Fusion":
                reward = 1.0
                xp_reward = 30
            else:
                reward = 0.5
                xp_reward = 15
            self.scores["coins"] = round(self.scores["coins"] + reward, 1)
            self.scores["xp"] += xp_reward

            self.option_buttons[choice].config(bg="#166534")

            message = (
                f"CORRECT ANSWER!\n\n"
                f"You earned {xp_reward} XP and {reward:.1f} coins\n\n"
                f"{explanation_title}:\n{formatted_explanation}"
            )
            color = GREEN

        else:
            play_incorrect_answer_sound()
            if self.game_mode == "Adaptive":
                self.adaptive_history.append(False)
            self.wrong += 1
            self.streak = 0
            self.missed_questions.append(
                (self.questions[self.index], options[choice])
            )
            shield_saved = self.scores["shield"] > 0
            if shield_saved:
                self.scores["shield"] -= 1
            lost_coins = 0 if shield_saved else min(0.5, self.scores["coins"])
            self.scores["coins"] = round(self.scores["coins"] - lost_coins, 1)

            self.option_buttons[choice].config(bg="#7F1D1D")
            self.option_buttons[answer].config(bg="#166534")

            message = (
                f"NOT QUITE RIGHT! You selected: {options[choice]}\n"
                f"{'STREAK SHIELD USED! No coins lost.' if shield_saved else f'You lost {lost_coins:.1f} coins.'}\n"
                f"Correct answer: {options[answer]}\n\n"
                f"{explanation_title}: {formatted_explanation}"
            )
            color = RED

        self.record_attempt(choice == answer)
        save_scores(self.scores)

        self.make_label(
            self.root,
            message,
            13,
            color,
            True,
            bg=BG,
            wraplength=850,
            justify="center",
        ).pack(pady=8)
        delay_ms = 3000 if choice == answer else 5000
        self.make_label(
            self.root,
            f"Next question in {delay_ms // 1000} seconds...",
            11,
            MUTED,
            False,
            bg=BG,
        ).pack(pady=4)
        self.timer_job = self.root.after(delay_ms, self.next_question)

    def time_up(self):
        if self.answered:
            return

        self.answered = True
        self.stop_timer()
        self.wrong += 1
        self.streak = 0
        if self.game_mode == "Adaptive":
            self.adaptive_history.append(False)

        _, options, answer, explanation, _ = self.questions[self.index]
        self.missed_questions.append(
            (self.questions[self.index], "Time ran out")
        )
        self.record_attempt(False, record_confidence=False)
        save_scores(self.scores)
        explanation_title = (
            "FUSION EXPLANATION"
            if self.game_mode == "Fusion"
            else "MATHS EXPLANATION"
            if self.subject_for_question(self.questions[self.index]) == "Maths"
            else "EXPLANATION"
        )

        for button in self.option_buttons:
            button.config(state="disabled")
        for button in self.confidence_buttons:
            button.config(state="disabled")

        self.option_buttons[answer].config(bg="#166534")

        message = (
            f"TIME UP!\n\n"
            f"Correct answer: {options[answer]}"
        )

        self.make_label(
            self.root,
            message,
            13,
            RED,
            True,
            bg=BG,
            wraplength=850,
            justify="center",
        ).pack(pady=8)
        self.make_label(
            self.root,
            f"{explanation_title}: {format_explanation(explanation, options[answer])}",
            12,
            WHITE,
            False,
            bg=PANEL,
            wraplength=780,
            justify="left",
            padx=14,
            pady=8,
        ).pack(pady=4)

        self.make_label(
            self.root,
            "Next question in 5 seconds...",
            11,
            MUTED,
            False,
            bg=BG,
        ).pack(pady=4)
        self.timer_job = self.root.after(5000, self.next_question)

    def toggle_pause(self):
        if getattr(self, "answered", False) or self.timer_label is None:
            return

        if not getattr(self, "quiz_paused", False):
            if not getattr(self, "question_deadline", None):
                return
            self.paused_seconds = max(
                0.1,
                self.question_deadline - time.monotonic(),
            )
            self.stop_timer()
            self.quiz_paused = True
            self.timer_label.config(text="PAUSED", fg=BLUE)
            for button in getattr(self, "option_buttons", []):
                button.config(state="disabled")
            for button in getattr(self, "confidence_buttons", []):
                button.config(state="disabled")
            for button_name in ("hint_button", "freeze_button"):
                button = getattr(self, button_name, None)
                if button is not None:
                    button.config(state="disabled")
            if getattr(self, "pause_button", None) is not None:
                self.pause_button.config(text="▶ RESUME", bg=GREEN)
            self.pause_overlay = tk.Frame(self.root, bg=BG)
            self.pause_overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
            self.pause_overlay.lift()
            self.make_label(
                self.pause_overlay,
                "QUIZ PAUSED",
                30,
                YELLOW,
                True,
                bg=BG,
            ).pack(expand=True, pady=(100, 8))
            self.make_label(
                self.pause_overlay,
                f"Your question is hidden. {max(1, math.ceil(self.paused_seconds))} seconds remain.",
                14,
                MUTED,
                bg=BG,
            ).pack(pady=12)
            self.make_button(
                self.pause_overlay,
                "▶ RESUME QUIZ",
                self.toggle_pause,
                GREEN,
                24,
            ).pack(pady=(12, 100))
        else:
            self.quiz_paused = False
            self.question_deadline = time.monotonic() + self.paused_seconds
            if self.pause_overlay is not None:
                self.pause_overlay.destroy()
                self.pause_overlay = None
            for button in getattr(self, "option_buttons", []):
                if str(button.cget("text")) != "Removed by hint":
                    button.config(state="normal")
            for button in getattr(self, "confidence_buttons", []):
                button.config(state="normal")
            if not getattr(self, "hint_used_for_question", False):
                self.hint_button.config(state="normal")
            if not getattr(self, "freeze_used_for_question", False):
                self.freeze_button.config(state="normal")
            if getattr(self, "pause_button", None) is not None:
                self.pause_button.config(text="Ⅱ PAUSE", bg="#A855F7")
            self.timer_job = self.root.after(10, self.run_timer)

    def freeze_timer(self):
        if (
            getattr(self, "answered", False)
            or getattr(self, "quiz_paused", False)
            or getattr(self, "freeze_used_for_question", False)
        ):
            return

        if self.scores["coins"] < 19:
            messagebox.showwarning("Not Enough Coins", "You need 19 coins to add 5 seconds.")
            return

        self.question_deadline += 5
        self.freeze_used_for_question = True
        self.freeze_button.config(text="+5 SEC USED", state="disabled")
        self.scores["coins"] = round(self.scores["coins"] - 19, 1)
        save_scores(self.scores)
        messagebox.showinfo("Time Frozen", "Five extra seconds were added to this question!")

    def show_hint(self):
        if self.answered:
            return
        if getattr(self, "quiz_paused", False):
            messagebox.showinfo("Nova Hint", "Resume the quiz before using a lifeline.")
            return

        _, _, answer, _, _ = self.questions[self.index]

        if getattr(self, "hint_used_for_question", False):
            messagebox.showinfo("Nova Hint", "You have already used a hint for this question.")
            return

        if self.scores["coins"] < 6:
            messagebox.showwarning("Not Enough Coins", "You need 6 coins to use a hint.")
            return

        wrong_options = [
            i
            for i, button in enumerate(self.option_buttons)
            if i != answer and str(button.cget("state")) != "disabled"
        ]
        if len(wrong_options) < 2:
            messagebox.showinfo("Nova Hint", "There are no two incorrect options left to remove.")
            return

        remove = random.sample(wrong_options, 2)

        for i in remove:
            self.option_buttons[i].config(
                state="disabled",
                text="Removed by hint",
            )

        self.hint_used_for_question = True
        self.hint_button.config(text="50:50 USED", state="disabled")
        self.hints_used += 1
        self.scores["hints_used"] += 1
        self.scores["coins"] = round(self.scores["coins"] - 6, 1)
        save_scores(self.scores)

        messagebox.showinfo(
            "Nova Hint",
            "Nova removed two incorrect options!\nYou spent 6 coins.",
        )

    def skip_question(self):
        if self.answered:
            return
        if getattr(self, "quiz_paused", False):
            messagebox.showinfo("Quiz Paused", "Resume the quiz before skipping.")
            return

        self.answered = True
        self.stop_timer()
        self.wrong += 1
        self.streak = 0
        if self.game_mode == "Adaptive":
            self.adaptive_history.append(False)

        _, options, answer, explanation, _ = self.questions[self.index]
        self.missed_questions.append(
            (self.questions[self.index], "Skipped")
        )
        self.record_attempt(False, record_confidence=False)
        save_scores(self.scores)
        explanation_title = (
            "Fusion explanation"
            if self.game_mode == "Fusion"
            else "Maths explanation"
            if self.subject_for_question(self.questions[self.index]) == "Maths"
            else "Explanation"
        )

        messagebox.showinfo(
            "Question Skipped",
            f"Correct answer: {options[answer]}\n\n"
            f"{explanation_title}: {format_explanation(explanation, options[answer])}",
        )

        self.next_question()

    def next_question(self):
        if self.game_mode == "Adaptive" and len(self.adaptive_history) >= 2:
            recent = self.adaptive_history[-2:]
            levels = ["Easy", "Medium", "Hard"]
            current_index = levels.index(self.adaptive_level)
            if all(recent):
                current_index = min(2, current_index + 1)
            elif not any(recent):
                current_index = max(0, current_index - 1)
            self.adaptive_level = levels[current_index]

            if self.index + 1 < len(self.questions):
                already_scheduled = {
                    self.question_key(question)
                    for question in self.questions[self.index + 2:]
                }
                subject_pool = [
                    question for question in BANK[self.subject.get()]
                    if question[4] == self.adaptive_level
                    and self.question_key(question) not in self.played_question_keys
                    and self.question_key(question) not in already_scheduled
                ]
                if subject_pool:
                    replacement = random.choice(subject_pool)
                    self.questions[self.index + 1] = replacement
                    self.current_game_keys.add(self.question_key(replacement))
        self.index += 1
        self.show_question()

    def replay_game(self):
        if self.game_mode == "Creator":
            self.play_creator_pack(self.creator_active_pack)
        elif self.game_mode == "Campaign":
            self.start_campaign_stage(self.campaign_stage_index)
        elif self.game_mode == "Fusion":
            self.run_fusion_game(
                self.fusion_subjects,
                self.fusion_level,
                self.fusion_count,
            )
        elif self.game_mode == "Adaptive":
            self.start_adaptive_game()
        elif self.game_mode == "Bookmarks":
            self.start_bookmark_practice()
        elif self.game_mode == "Echo":
            self.start_echo_practice()
        elif self.game_mode == "Custom":
            self.start_custom_practice(
                self.custom_subjects,
                self.custom_level,
                self.custom_count,
            )
        else:
            self.start_game()

    def finish_game(self):
        self.clear()

        total = len(self.questions)
        percentage = (self.correct / total * 100) if total else 0
        elapsed_seconds = max(0, int(time.monotonic() - self.start_time))
        elapsed_text = f"{elapsed_seconds // 60}:{elapsed_seconds % 60:02d}"

        if percentage == 100:
            play_tones([
                (523, 140),
                (659, 140),
                (784, 140),
                (1047, 350),
            ])

        self.scores["games"] += 1
        if self.game_mode == "Fusion":
            self.scores["fusions"] += 1
            if percentage >= 70:
                self.scores["fusion_wins"] += 1
            self.scores["fusion_best"] = max(
                self.scores["fusion_best"],
                round(percentage),
            )
        if self.game_mode == "Adaptive":
            self.scores["adaptive_runs"] += 1
            if percentage >= 70:
                self.scores["adaptive_wins"] += 1

        contracts = self.daily_contract_state()
        contracts["completed_quizzes"] = min(
            1_000_000,
            contracts["completed_quizzes"] + 1,
        )
        if percentage >= 80:
            contracts["high_score_quizzes"] = min(
                1_000_000,
                contracts["high_score_quizzes"] + 1,
            )

        campaign_result = (
            complete_campaign_stage(
                self.scores,
                self.campaign_stage_index,
                percentage,
            )
            if self.game_mode == "Campaign"
            else None
        )

        if percentage > self.scores["best_score"]:
            self.scores["best_score"] = round(percentage)

        active_today = date.today().isoformat()
        self.scores["active_days"] = sorted(
            set(self.scores["active_days"] + [active_today])
        )[-366:]
        session_subjects = (
            self.fusion_subjects
            if self.game_mode == "Fusion"
            else self.custom_subjects
            if self.game_mode in (
                "Custom", "Bookmarks", "Echo", "Campaign", "Creator"
            )
            else [self.subject.get()]
        )
        self.scores["history"].append({
            "date": active_today,
            "mode": self.game_mode,
            "subjects": list(session_subjects),
            "accuracy": round(percentage, 1),
            "duration_seconds": elapsed_seconds,
            "correct": self.correct,
            "total": total,
        })
        self.scores["history"] = self.scores["history"][-100:]
        save_scores(self.scores)

        if percentage >= 90:
            title = "LEGENDARY GENIUS!"
            color = YELLOW
        elif percentage >= 70:
            title = "SUPERSTAR!"
            color = GREEN
        elif percentage >= 50:
            title = "GOOD JOB!"
            color = BLUE
        else:
            title = "KEEP PRACTISING!"
            color = RED

        completion_title = (
            "NOVA FUSION COMPLETED!"
            if self.game_mode == "Fusion"
            else "NOVA FRONTIER CHALLENGE COMPLETE!"
            if self.game_mode == "Campaign"
            else "QUEST PACK COMPLETED!"
            if self.game_mode == "Creator"
            else "ADAPTIVE JOURNEY COMPLETED!"
            if self.game_mode == "Adaptive"
            else "SAVED QUESTION PRACTICE COMPLETED!"
            if self.game_mode == "Bookmarks"
            else "NOVA ECHO RETRIES COMPLETED!"
            if self.game_mode == "Echo"
            else "CUSTOM PRACTICE COMPLETED!"
            if self.game_mode == "Custom"
            else "QUIZ COMPLETED!"
        )
        self.make_label(self.root, completion_title, 27, YELLOW, True).pack(pady=30)
        self.make_label(self.root, title, 25, color, True).pack(pady=15)

        panel = tk.Frame(self.root, bg=PANEL, padx=40, pady=30)
        panel.pack(padx=80, fill="x", pady=15)

        results = [
            (
                f"Fusion Subjects: {' + '.join(self.fusion_subjects)}"
                if self.game_mode == "Fusion"
                else f"Practice Subjects: {' + '.join(self.custom_subjects)}"
                if self.game_mode in ("Custom", "Bookmarks", "Echo")
                else f"Adaptive Subject: {self.subject.get()}"
                if self.game_mode == "Adaptive"
                else f"Quest Pack: {self.creator_active_pack}"
                if self.game_mode == "Creator"
                else f"Campaign Stage: {CAMPAIGN_STAGES[self.campaign_stage_index][1]}"
                if self.game_mode == "Campaign"
                else f"Subject: {self.subject.get()}"
            ),
            f"Total Questions: {total}",
            f"Correct Answers: {self.correct}",
            f"Wrong / Skipped: {self.wrong}",
            f"Guessed Answers: {self.guessed_count}",
            f"Accuracy: {percentage:.1f}%",
            f"Time Taken: {elapsed_text}",
            f"Hints Used: {self.hints_used}",
            f"Best Streak: {self.scores['best_streak']}",
            f"Total XP: {self.scores['xp']}",
            f"Total Coins: {self.scores['coins']:.1f}",
            f"Best Score: {self.scores['best_score']}%",
        ]
        if campaign_result:
            results.append(
                f"Stage Stars: {campaign_result['stars_earned']}/3 "
                f"(best {campaign_result['best_stars']}/3)"
            )
            if campaign_result["relic_earned"]:
                results.append("BOSS RELIC FOUND! Bonus: 75 XP and 25 coins")
            if campaign_result["campaign_complete"]:
                results.append("THE NOVA FRONTIER IS RESTORED!")
            elif campaign_result["next_stage_unlocked"]:
                results.append("NEXT STORY STAGE UNLOCKED!")

        for item in results:
            self.make_label(panel, item, 15, WHITE, True, bg=PANEL).pack(pady=5)

        reflection = tk.Frame(self.root, bg=PANEL, padx=18, pady=10)
        reflection.pack(padx=80, fill="x", pady=(8, 4))
        self.make_label(
            reflection,
            "How did you feel during this quiz?",
            12,
            YELLOW,
            True,
            bg=PANEL,
        ).pack(side="left", padx=(0, 12))
        quiz_confidence = tk.StringVar(value="")

        def record_quiz_confidence(value):
            quiz_confidence.set(value)
            for widget in confidence_buttons:
                widget.config(
                    bg=GREEN if widget.cget("value") == value else CARD,
                )
            self.scores["history"][-1]["reflection"] = value
            save_scores(self.scores)

        confidence_buttons = []
        for label, value in (("I WAS GUESSING", "unsure"), ("I WAS CONFIDENT", "sure")):
            button = tk.Radiobutton(
                reflection,
                text=label,
                variable=quiz_confidence,
                value=value,
                command=lambda v=value: record_quiz_confidence(v),
                bg=CARD,
                fg=WHITE,
                selectcolor=PANEL,
                activebackground=CARD,
                activeforeground=WHITE,
                font=("Arial", max(8, round(10 * self.font_scale)), "bold"),
            )
            button.pack(side="left", padx=5)
            confidence_buttons.append(button)

        if self.missed_questions:
            self.make_button(
                self.root,
                f"SAVE MISSED QUESTIONS ({len(self.missed_questions)})",
                self.save_missed_questions,
                "#A855F7",
                34,
            ).pack(pady=6)

        weakness_candidates = []
        for subject in session_subjects:
            for level_name, counts in self.scores["topic_mastery"].get(subject, {}).items():
                if counts["attempted"]:
                    weakness_candidates.append((
                        counts["correct"] / counts["attempted"],
                        subject,
                        level_name,
                    ))
        if weakness_candidates:
            _, weak_subject, weak_level = min(weakness_candidates)
            self.make_label(
                self.root,
                f"NEXT LEARNING MISSION: Practise {weak_level} {weak_subject} questions.",
                12,
                BLUE,
                True,
                bg=PANEL,
                wraplength=820,
            ).pack(padx=30, pady=8)

        if self.missed_questions:
            self.make_button(
                self.root,
                f"REVIEW MISSED QUESTIONS ({len(self.missed_questions)})",
                self.show_review,
                YELLOW,
                32,
            ).pack(pady=6)

        actions = tk.Frame(self.root, bg=BG)
        actions.pack(pady=12)
        self.make_button(actions, "PLAY AGAIN", self.replay_game, GREEN, 20).pack(side="left", padx=8)
        if self.game_mode == "Campaign":
            self.make_button(
                actions,
                "CAMPAIGN MAP",
                self.show_campaign,
                "#D97706",
                20,
            ).pack(side="left", padx=8)
        self.make_button(actions, "RETURN TO HOME", self.show_home, BLUE, 20).pack(side="left", padx=8)
        return_delay = (
            20000
            if self.game_mode == "Campaign"
            else 15000
            if self.missed_questions
            else 5000
        )
        self.make_label(
            self.root,
            f"Returning to the home screen in {return_delay // 1000} seconds...",
            11,
            MUTED,
        ).pack(pady=4)
        self.timer_job = self.root.after(return_delay, self.show_home)

    def show_review(self):
        self.clear()

        self.make_label(self.root, "LEARN FROM YOUR ANSWERS", 25, YELLOW, True).pack(
            pady=(20, 5)
        )
        self.make_label(
            self.root,
            "Review each question, your response, and the correct explanation.",
            12,
            MUTED,
        ).pack(pady=(0, 10))

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=30, pady=8)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        review_canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        review_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=review_canvas.yview)

        review_list = tk.Frame(review_canvas, bg=BG)
        canvas_window = review_canvas.create_window(
            (0, 0),
            window=review_list,
            anchor="nw",
        )
        review_list.bind(
            "<Configure>",
            lambda event: review_canvas.configure(
                scrollregion=(0, 0, event.width, event.height)
            ),
        )
        review_canvas.bind(
            "<Configure>",
            lambda event: review_canvas.itemconfigure(
                canvas_window,
                width=event.width,
            ),
        )
        review_canvas.bind(
            "<MouseWheel>",
            lambda event: review_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        for number, (question_data, given_answer) in enumerate(
            self.missed_questions,
            start=1,
        ):
            question, options, answer, explanation, difficulty = question_data
            explanation_title = (
                "FUSION EXPLANATION"
                if self.game_mode == "Fusion"
                else "MATHS EXPLANATION"
                if self.subject_for_question(question_data) == "Maths"
                else "EXPLANATION"
            )
            card = tk.Frame(review_list, bg=PANEL, padx=18, pady=14)
            card.pack(fill="x", pady=6)

            self.make_label(
                card,
                f"QUESTION {number}  |  {difficulty}",
                11,
                BLUE,
                True,
                bg=PANEL,
            ).pack(anchor="w")
            self.make_label(
                card,
                question,
                14,
                WHITE,
                True,
                bg=PANEL,
                wraplength=850,
                justify="left",
            ).pack(anchor="w", pady=(5, 8))
            self.make_label(
                card,
                f"Your response: {given_answer}",
                12,
                RED,
                True,
                bg=PANEL,
                wraplength=850,
                justify="left",
            ).pack(anchor="w", pady=2)
            self.make_label(
                card,
                f"Correct answer: {options[answer]}",
                12,
                GREEN,
                True,
                bg=PANEL,
                wraplength=850,
                justify="left",
            ).pack(anchor="w", pady=2)
            self.make_label(
                card,
                f"{explanation_title}: "
                f"{format_explanation(explanation, options[answer])}",
                12,
                WHITE,
                False,
                bg=CARD,
                wraplength=850,
                justify="left",
                padx=10,
                pady=8,
            ).pack(fill="x", pady=(6, 0))

        self.make_button(
            self.root,
            "RETURN TO HOME",
            self.show_home,
            PURPLE,
            22,
        ).pack(pady=10)

    def show_mastery(self):
        self.clear()
        self.make_label(self.root, "TOPIC MASTERY", 25, YELLOW, True).pack(pady=18)
        self.make_label(
            self.root,
            "Accuracy is tracked separately for each subject and difficulty.",
            12,
            MUTED,
        ).pack(pady=(0, 10))

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=25, pady=5)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=canvas.yview)
        rows = tk.Frame(canvas, bg=BG)
        canvas_window = canvas.create_window((0, 0), window=rows, anchor="nw")
        rows.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all")) if event is not None else None,
        )
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(canvas_window, width=event.width),
        )

        for subject in SUBJECTS:
            card = tk.Frame(rows, bg=PANEL, padx=14, pady=10)
            card.pack(fill="x", pady=5)
            self.make_label(card, subject, 14, BLUE, True, bg=PANEL).pack(anchor="w")
            subject_mastery = self.scores["topic_mastery"].get(subject, {})
            for level in ("Easy", "Medium", "Hard"):
                counts = subject_mastery.get(level, {"attempted": 0, "correct": 0})
                attempted = counts["attempted"]
                accuracy = counts["correct"] / attempted * 100 if attempted else 0
                label = (
                    f"{level}: {counts['correct']}/{attempted} correct"
                    f"  •  {accuracy:.0f}%"
                )
                self.make_label(card, label, 11, WHITE, bg=PANEL).pack(anchor="w", pady=2)
            self.make_label(
                card,
                f"Current subject streak: {self.scores['subject_streaks'].get(subject, 0)}",
                10,
                YELLOW,
                bg=PANEL,
            ).pack(anchor="w", pady=(3, 0))

        self.make_button(self.root, "BACK HOME", self.show_home, PURPLE, 18).pack(pady=8)

    def show_history(self):
        self.clear()
        self.make_label(self.root, "SESSION HISTORY", 25, YELLOW, True).pack(pady=18)
        history = list(reversed(self.scores["history"]))
        if not history:
            self.make_label(
                self.root,
                "Completed sessions will appear here.",
                13,
                MUTED,
            ).pack(pady=20)
        else:
            content = tk.Frame(self.root, bg=BG)
            content.pack(fill="both", expand=True, padx=30, pady=6)
            scrollbar = tk.Scrollbar(content)
            scrollbar.pack(side="right", fill="y")
            canvas = tk.Canvas(
                content,
                bg=BG,
                highlightthickness=0,
                yscrollcommand=scrollbar.set,
            )
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.config(command=canvas.yview)
            rows = tk.Frame(canvas, bg=BG)
            canvas_window = canvas.create_window((0, 0), window=rows, anchor="nw")
            rows.bind(
                "<Configure>",
                lambda event: canvas.configure(scrollregion=canvas.bbox("all")) if event is not None else None,
            )
            canvas.bind(
                "<Configure>",
                lambda event: canvas.itemconfigure(canvas_window, width=event.width),
            )
            for record in history:
                subjects = record.get("subjects", [])
                subject_text = " + ".join(subjects) if isinstance(subjects, list) else str(subjects)
                duration = max(0, int(record.get("duration_seconds", 0)))
                card = tk.Frame(rows, bg=PANEL, padx=14, pady=10)
                card.pack(fill="x", pady=4)
                self.make_label(
                    card,
                    f"{record['date']}  •  {record['mode']}  •  {subject_text}",
                    12,
                    BLUE,
                    True,
                    bg=PANEL,
                    wraplength=800,
                ).pack(anchor="w")
                self.make_label(
                    card,
                    f"Accuracy: {float(record['accuracy']):.1f}%  •  "
                    f"{record.get('correct', 0)}/{record.get('total', 0)} correct  •  "
                    f"{duration // 60}:{duration % 60:02d}",
                    11,
                    WHITE,
                    bg=PANEL,
                ).pack(anchor="w", pady=(4, 0))
                reflection = record.get("reflection")
                if reflection in ("unsure", "sure"):
                    reflection_text = "guessing" if reflection == "unsure" else "confident"
                    self.make_label(
                        card,
                        f"Self-reflection: {reflection_text}",
                        10,
                        MUTED,
                        bg=PANEL,
                    ).pack(anchor="w", pady=(3, 0))
        self.make_button(self.root, "BACK HOME", self.show_home, PURPLE, 18).pack(pady=8)

    def show_calendar(self):
        self.clear()
        self.make_label(self.root, "STUDY CALENDAR", 25, YELLOW, True).pack(pady=20)
        active_dates = set(self.scores["active_days"])
        today = date.today()
        dates = [today - timedelta(days=offset) for offset in range(34, -1, -1)]
        active_recent_days = sum(day.isoformat() in active_dates for day in dates)
        self.make_label(
            self.root,
            f"Last 35 days  •  {active_recent_days} active study day(s).",
            12,
            MUTED,
        ).pack(pady=(0, 12))

        calendar = tk.Frame(self.root, bg=PANEL, padx=18, pady=18)
        calendar.pack(padx=40, pady=10)
        weekdays = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
        for column, weekday in enumerate(weekdays):
            self.make_label(calendar, weekday, 10, BLUE, True, bg=PANEL).grid(
                row=0,
                column=column,
                padx=6,
                pady=5,
            )
        first_weekday = dates[0].weekday()
        for index, day in enumerate(dates):
            row = (index + first_weekday) // 7 + 1
            column = (index + first_weekday) % 7
            active = day.isoformat() in active_dates
            color = GREEN if active else CARD
            text = f"●\n{day.day}" if active else str(day.day)
            cell = tk.Label(
                calendar,
                text=text,
                font=("Arial", max(8, round(10 * self.font_scale)), "bold"),
                fg=WHITE if active else MUTED,
                bg=color,
                width=5,
                height=2,
            )
            cell.grid(row=row, column=column, padx=4, pady=4)
        self.make_button(self.root, "BACK HOME", self.show_home, PURPLE, 18).pack(pady=16)

    def show_accessibility_settings(self):
        self.clear()
        self.make_label(self.root, "ACCESSIBILITY & SOUND", 24, YELLOW, True).pack(pady=22)
        panel = tk.Frame(self.root, bg=PANEL, padx=24, pady=20)
        panel.pack(padx=50, fill="x", pady=12)

        self.make_label(panel, "Color palette", 13, BLUE, True, bg=PANEL).pack(pady=(0, 6))
        selected_theme = tk.StringVar(value=self.scores["theme"])
        theme_menu = tk.OptionMenu(panel, selected_theme, *THEME_PALETTES.keys())
        theme_menu.config(bg=CARD, fg=WHITE, font=("Arial", 12), width=20, relief="flat")
        theme_menu["menu"].config(bg=CARD, fg=WHITE)
        theme_menu.pack(pady=4)

        def apply_selected_theme():
            self.scores["theme"] = selected_theme.get()
            apply_palette(self.scores["theme"])
            save_scores(self.scores)
            self.show_home()

        self.make_button(panel, "APPLY THEME", apply_selected_theme, BLUE, 18).pack(pady=7)
        size_controls = tk.Frame(panel, bg=PANEL)
        size_controls.pack(pady=8)
        self.make_label(
            size_controls,
            f"Text size: {self.font_scale:.1f}×",
            13,
            WHITE,
            True,
            bg=PANEL,
        ).pack(side="left", padx=8)

        def change_font_size(amount):
            self.font_scale = min(1.4, max(0.8, round(self.font_scale + amount, 1)))
            self.scores["font_scale"] = self.font_scale
            save_scores(self.scores)
            self.show_accessibility_settings()

        self.make_button(size_controls, "A−", lambda: change_font_size(-0.1), PURPLE, 5).pack(side="left", padx=4)
        self.make_button(size_controls, "A+", lambda: change_font_size(0.1), PURPLE, 5).pack(side="left", padx=4)

        def toggle_effects():
            global SOUND_EFFECTS_ENABLED
            self.sound_effects_enabled = not self.sound_effects_enabled
            SOUND_EFFECTS_ENABLED = self.sound_effects_enabled
            self.scores["sound_effects"] = self.sound_effects_enabled
            save_scores(self.scores)
            self.show_accessibility_settings()

        effects_label = "SOUND EFFECTS: ON" if self.sound_effects_enabled else "SOUND EFFECTS: OFF"
        self.make_button(panel, effects_label, toggle_effects, GREEN, 22).pack(pady=8)
        self.make_button(self.root, "BACK HOME", self.show_home, PURPLE, 18).pack(pady=12)

    def show_progress_tools(self):
        self.clear()
        self.make_label(self.root, "PROGRESS TOOLS", 24, YELLOW, True).pack(pady=24)
        panel = tk.Frame(self.root, bg=PANEL, padx=24, pady=22)
        panel.pack(padx=70, fill="x", pady=14)
        self.make_label(
            panel,
            "Your progress stays on this device. Export a report or create a backup before moving computers.",
            12,
            MUTED,
            bg=PANEL,
            wraplength=720,
            justify="center",
        ).pack(pady=(0, 12))
        self.make_button(panel, "EXPORT SESSION CSV", self.export_history_csv, BLUE, 24).pack(pady=5)
        self.make_button(panel, "BACK UP PROGRESS", self.backup_progress, GREEN, 24).pack(pady=5)
        self.make_button(panel, "RESTORE BACKUP", self.restore_progress, YELLOW, 24).pack(pady=5)
        self.make_button(self.root, "BACK HOME", self.show_home, PURPLE, 18).pack(pady=16)

    def export_history_csv(self):
        if not self.scores["history"]:
            messagebox.showinfo("Nothing to Export", "Complete a session before exporting history.")
            return
        path = filedialog.asksaveasfilename(
            title="Export KIDNOVA session history",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="kidnova-session-history.csv",
        )
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(("Date", "Mode", "Subjects", "Accuracy", "Correct", "Total", "Duration seconds"))
                for record in self.scores["history"]:
                    writer.writerow((
                        record["date"],
                        record["mode"],
                        " + ".join(record.get("subjects", [])),
                        record["accuracy"],
                        record.get("correct", 0),
                        record.get("total", 0),
                        record.get("duration_seconds", 0),
                    ))
        except OSError as error:
            messagebox.showerror("Export Failed", f"Could not write the CSV file:\n{error}")
            return
        messagebox.showinfo("Export Complete", f"Session history was saved to:\n{path}")

    def backup_progress(self):
        path = filedialog.asksaveasfilename(
            title="Back up KIDNOVA progress",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile="kidnova-progress-backup.json",
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(self.scores, file, indent=2, ensure_ascii=False)
        except (OSError, ValueError) as error:
            messagebox.showerror("Backup Failed", f"Could not save your backup:\n{error}")
            return
        messagebox.showinfo("Backup Complete", f"Progress backup saved to:\n{path}")

    def restore_progress(self):
        path = filedialog.askopenfilename(
            title="Restore KIDNOVA progress",
            filetypes=[("JSON files", "*.json")],
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as file:
                imported_scores = normalize_scores(json.load(file))
        except (OSError, UnicodeError, ValueError, OverflowError) as error:
            messagebox.showerror("Restore Failed", f"That backup could not be loaded:\n{error}")
            return
        if not messagebox.askyesno(
            "Replace Local Progress?",
            "Restoring replaces the progress currently on this device. Continue?",
        ):
            return
        self.scores = imported_scores
        self.played_question_keys = set(imported_scores["played_questions"])
        self.font_scale = imported_scores["font_scale"]
        self.sound_effects_enabled = imported_scores["sound_effects"]
        global SOUND_EFFECTS_ENABLED
        SOUND_EFFECTS_ENABLED = self.sound_effects_enabled
        apply_palette(imported_scores["theme"])
        save_scores(self.scores)
        self.show_home()

    def show_stats(self):
        self.clear()

        self.make_label(self.root, "MY KIDNOVA STATS", 27, YELLOW, True).pack(
            pady=(18, 8)
        )
        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=80, pady=4)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        stats_canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        stats_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=stats_canvas.yview)
        panel = tk.Frame(stats_canvas, bg=PANEL, padx=35, pady=12)
        canvas_window = stats_canvas.create_window(
            (0, 0),
            window=panel,
            anchor="nw",
        )
        panel.bind(
            "<Configure>",
            lambda event: stats_canvas.configure(
                scrollregion=(0, 0, event.width, event.height)
            ),
        )
        stats_canvas.bind(
            "<Configure>",
            lambda event: stats_canvas.itemconfigure(
                canvas_window,
                width=event.width,
            ),
        )
        stats_canvas.bind(
            "<MouseWheel>",
            lambda event: stats_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        confidence = self.scores["confidence"]
        contracts = self.daily_contract_state()
        confidence_total = sum(confidence.values())
        sure_total = confidence["sure_correct"] + confidence["sure_wrong"]
        sure_accuracy = (
            confidence["sure_correct"] / sure_total * 100
            if sure_total
            else 0
        )
        stats = [
            f"Total Coins: {self.scores['coins']:.1f}",
            f"Total XP: {self.scores['xp']}",
            f"Games Played: {self.scores['games']}",
            f"Question Bookmarks: {len(self.scores['bookmarks'])}",
            f"Active Study Days: {len(self.scores['active_days'])}",
            f"Confidence Check-ins: {confidence_total}",
            f"Accuracy when confident: {sure_accuracy:.0f}% ({sure_total} ratings)",
            f"NOVA Fusions Played: {self.scores['fusions']}",
            f"NOVA Fusion Wins: {self.scores['fusion_wins']}",
            f"Best Fusion Score: {self.scores['fusion_best']}%",
            f"Adaptive Journeys: {self.scores['adaptive_runs']}",
            f"Adaptive Wins: {self.scores['adaptive_wins']}",
            f"Creator Questions: {len(self.scores['creator_questions'])}",
            f"Pilots Unlocked: {len(self.scores['pilot_inventory'])}/{len(PILOT_ITEMS)}",
            f"Daily Contracts Claimed: {len(contracts['claimed'])}/{len(DAILY_CONTRACTS)}",
            (
                f"Campaign Stars: "
                f"{sum(self.scores['campaign']['stage_stars'])}/"
                f"{len(CAMPAIGN_STAGES) * 3}"
            ),
            f"Boss Relics: {len(self.scores['campaign']['relics'])}/3",
            f"Streak Shields: {self.scores['shield']}",
            f"Best Score: {self.scores['best_score']}%",
            f"Best Answer Streak: {self.scores['best_streak']}",
            f"Hints Used: {self.scores['hints_used']}",
            f"Current Level: {self.scores['xp'] // 100 + 1}",
        ]

        for stat in stats:
            self.make_label(panel, stat, 12, WHITE, True, bg=PANEL).pack(pady=4)

        self.make_button(self.root, "BACK TO HOME", self.show_home, PURPLE, 22).pack(
            pady=8
        )

    def show_achievements(self):
        self.clear()

        self.make_label(self.root, "KIDNOVA ACHIEVEMENTS", 27, YELLOW, True).pack(pady=35)

        achievements = [
            (
                "FIRST EXPLORER",
                "Play your first game",
                self.scores["games"] >= 1,
            ),
            (
                "SCORE STAR",
                "Reach 70% in a game",
                self.scores["best_score"] >= 70,
            ),
            (
                "GENIUS",
                "Reach 90% in a game",
                self.scores["best_score"] >= 90,
            ),
            (
                "STREAK MASTER",
                "Get 5 answers correct in a row",
                self.scores["best_streak"] >= 5,
            ),
            (
                "XP CHAMPION",
                "Earn 500 XP",
                self.scores["xp"] >= 500,
            ),
            (
                "FUSION ROOKIE",
                "Complete your first NOVA Fusion Lab",
                self.scores["fusions"] >= 1,
            ),
            (
                "FUSION MASTER",
                "Score 70% or more in a NOVA Fusion Lab",
                self.scores["fusion_wins"] >= 1,
            ),
            (
                "ADAPTIVE EXPLORER",
                "Complete an Adaptive Journey",
                self.scores["adaptive_runs"] >= 1,
            ),
            (
                "FRONTIER EXPLORER",
                "Earn your first star in the Nova Frontier",
                sum(self.scores["campaign"]["stage_stars"]) >= 1,
            ),
            (
                "RELIC KEEPER",
                "Collect all three boss relics",
                len(self.scores["campaign"]["relics"]) == 3,
            ),
            (
                "STAR CARTOGRAPHER",
                "Earn at least 20 stars across the frontier",
                sum(self.scores["campaign"]["stage_stars"]) >= 20,
            ),
            (
                "QUEST AUTHOR",
                "Create five questions in Nova Quest Studio",
                len(self.scores["creator_questions"]) >= 5,
            ),
            (
                "PILOT COLLECTOR",
                "Unlock at least three different pilots",
                len(self.scores["pilot_inventory"]) >= 3,
            ),
            (
                "CONTRACT ACE",
                "Claim all three daily contract rewards today",
                len(self.daily_contract_state()["claimed"]) == len(DAILY_CONTRACTS),
            ),
            (
                "DAILY ACHIEVER",
                "Complete today's daily mission",
                self.scores["mission_reward_claimed"],
            ),
        ]

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=80, pady=4)
        scrollbar = tk.Scrollbar(content)
        scrollbar.pack(side="right", fill="y")
        achievements_canvas = tk.Canvas(
            content,
            bg=BG,
            highlightthickness=0,
            yscrollcommand=scrollbar.set,
        )
        achievements_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=achievements_canvas.yview)
        panel = tk.Frame(achievements_canvas, bg=PANEL, padx=35, pady=25)
        canvas_window = achievements_canvas.create_window(
            (0, 0),
            window=panel,
            anchor="nw",
        )
        panel.bind(
            "<Configure>",
            lambda event: achievements_canvas.configure(
                scrollregion=(0, 0, event.width, event.height)
            ),
        )
        achievements_canvas.bind(
            "<Configure>",
            lambda event: achievements_canvas.itemconfigure(
                canvas_window,
                width=event.width,
            ),
        )
        achievements_canvas.bind(
            "<MouseWheel>",
            lambda event: achievements_canvas.yview_scroll(
                int(-event.delta / 120),
                "units",
            ),
        )

        for title, requirement, unlocked in achievements:
            status = "UNLOCKED" if unlocked else "LOCKED"
            color = GREEN if unlocked else MUTED
            text = f"{status} - {title}\n{requirement}"
            self.make_label(panel, text, 14, color, True, bg=PANEL).pack(pady=10)

        self.make_button(self.root, "BACK TO HOME", self.show_home, PURPLE, 22).pack(pady=25)


# ============================================================
# START ch
# ============================================================

if __name__ == "__main__":
    root = tk.Tk()
    game = KidNova(root)
    root.mainloop()
    