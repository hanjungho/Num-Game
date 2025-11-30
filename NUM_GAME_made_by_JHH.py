from tkinter import *;
from time import *;
from random import *;
from numpy import *;
import pandas as pd;
import os;

def start():
    global start_time
    global is_running
    
    is_running = 1;     # 1일 경우 타이머 실행, 0일 경우 타이머 종료
    start_time = time();    # start_time 에 현재 시간 저장
    update_time();

    make_random_list();
    
    make_button();

def update_time():
    global elapsed_time_str
    if is_running:
        elapsed_time = time() - start_time;     # 경과 시간
        elapsed_time_str = '{:.2f}'.format(elapsed_time);   # 경과 시간 문자열 변환
        time_label.config(text=elapsed_time_str);       # time_label의 텍스트 변경
        time_label.after(50, update_time);      # 0.050 초 뒤에 update_time 함수 호출

def make_random_list():
    global button_list
    global check_list
    check_list = zeros(25);     # numpy 모듈의 zeros를 이용하여 버튼 클릭 유무 체크
    button_list = range(1, 26);     # 버튼에 들어갈 값을 생성
    button_list = list(button_list);    # 버튼에 들어갈 값을 리스트로 변경
    shuffle(button_list);       # 버튼에 들어갈 값을 random 모듈의 shuffle을 이용하여 섞어줌

def make_button():
    global num_btn
    if 'num_btn' in globals():  # 전역 변수에 num_btn이 있으면 num_btn 삭제
        num_btn.destroy()
    for i in range(0, 5):       # 버튼을 생성하며 button_list에 있는 값을 버튼에 문자열로 입력, 버튼을 눌렀을 때 button_check를 인자를 넣어 실행
        for j in range(0, 5):   # 인자를 직접 넣었을 때 오류가 발생하기 때문에 람다함수를 이용하여 인자 입력
            num_btn = Button(win, width = 8, height = 5, text = str(button_list[5*i+j]), command=lambda a=5*i+j:button_check(a));
            num_btn.place(x = 30+i*160, y = 30+j*160);

def button_check(ind):
    if any(check_list == zeros(25)):    # check_list에 0이 하나라도 있을 시에 실행
        if button_list[ind] == where(check_list == 0)[0][0] + 1:    # 버튼의 숫자와 check_list에 첫 번째 0의 인덱스가 일치할 때 실행
            check_list[where(check_list == 0)[0][0]] = 1;       # 첫 번째 0의 값을 1로 변경
    game_clear();       # 게임이 클리어 되었는지 확인

def game_clear():
    global elapsed_time_str
    global win_clear
    global name
    global clear_time
    global is_running
    if all(check_list == ones(25)):     # check_list의 원소가 모두 1일 경우 클리어
        is_running = 0;     # 타이머 종료
        clear_time = float(elapsed_time_str);    # 타이머의 시간을 실수형으로 변경
        win_clear = Tk();       # 클리어 창 생성
        win_clear.title("clear");
        clear_time_label = Label(win_clear, text=clear_time);   # 클리어 창에 클리어 시간 표시
        clear_time_label.grid(row=0, column=0);
        name = Entry(win_clear);         # 클리어 창에 이름 입력
        name.grid(row=1, column=0);
        clear_button = Button(win_clear, text='ok', command=make_record);   # 클리어 창을 종료하며 기록을 저장하는 함수를 호출하는 버튼 생성
        clear_button.grid(row=2, column=0);

def play_button():
    global time_label
    time_label = Label(win, text='00.00', font=('맑은고딕', 48));   # 타이머 텍스트 생성
    time_label.place(x=1100, y=100);

    start_button = Button(win, text='Start', width=6, height = 2, command=start);    # 시작 버튼 생성
    start_button.place(x=1100, y=200);

    display_record();       # 전적 기록을 표시

def read_record():
    global record_list
    global record_file
    record_file='record.csv'        # 기록을 저장할 파일 이름
    if os.path.exists(record_file):     # os 모듈을 이용하여 기록 저장 파일이 있는지 확인
        record_list = pd.read_csv(record_file)      # 기록 저장 파일이 있을 경우 파일을 읽음
    else:
        record_list = pd.DataFrame({'Name':[], 'Time':[]});     # 기록 저장 파일이 없을 경우 record_list를 pandas 모듈의 데이터프레임으로 생성

def make_record():
    global new_record
    global record_list
    new_record = pd.DataFrame({'Name':[name.get()], 'Time':[clear_time]});       # pandas 모듈의 데이터프레임으로 새로운 기록 저장
    record_list = record_list._append(new_record);          # record_list에 새로운 기록 추가
    record_list = record_list.sort_values(by='Time');       # 기록 시간에 따라 정렬
    win_clear.destroy();        # 클리어 창 종료
    save_record();          # record_list 데이터프레임을 csv형태로 저장
    display_record()        # 새로운 기록 표시

def display_record():
    global record_list
    global record_label
    if 'record_label' in globals():     # 전역 변수에 record_label이 있을 경우 record_label 제거
        record_label.destroy();
    if not(record_list.empty):      # record_list가 비어있지 않을 경우 기록 표시
        record_label = Label(win, text=record_list.head(12).to_string(index=False))
        record_label.place(x=1100, y=300)

def save_record():
    global record_file
    global record_list
    record_list.to_csv(record_file, index=False)    # 기록을 csv 파일로 저장

def game(win):
    read_record();
    win.geometry("1920x1080");
    win.title("NUM GAME made by JHH");
    win.option_add("*Font", "맑은고딕 25");
    play_button();      # 플레이 버튼, 타이머, 기록표시 생성
    win.mainloop();

win = Tk();     # 게임 창 생성
game(win);
