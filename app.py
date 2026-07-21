import mysql.connector
from models import add_books,add_workers,add_l_m,add_LME,add_black_list,delete_book,delete_l_m,delete_worker,delete_LME,delete_bl,update_book,update_worker,update_l_m,update_LME,update_black_list,show_black_list,show_books,show_libary_member,show_LME,show_workers,search_black_list,search_book,search_libary_member,search_workers,search_LME
import logging
logging.basicConfig(
    level=logging.DEBUG,
    filename='libarylog.log',
    format='%(asctime)s - %(filename)s - %(levelname)s - %(message)s',
)

def main():
    while True:
        print('=====Main Menu=====')
        print('1)add')
        print('2)delete')
        print('3)update')
        print('4)show')
        print('5)search')
        print('6)Exit')
        op = int(input('enter your chose:'))
        if op==1:
            while True:                    
                print('+=====Add Menu=====+')
                print('1)add book')
                print('2)add worker')
                print('3)add libary member')
                print('4)add libary member error')
                print('5)add black list')
                print('6)Exit')
                option = int(input('enter your chose:'))
                if option == 1:
                    name = input('enter book name:')
                    type = input('enter book type:')
                    section = input('enter book section:')
                    add_books(name,type,section)
                    logging.info(f'the book insert whiht name={name} and type ={type} book section = {section}')
                if option == 2:
                    wname = input('enter worker name:')
                    wfamily = input('enter worker family:')
                    wsection = input('enter worker section:')
                    wreason = input('enter worker responsibility')
                    add_workers(wname,wfamily,wsection,wreason)
                    logging.info(f'the worker insert whiht name={wname} and family ={wfamily} worker section = {wsection} and reasp={wreason}')
                if option == 3:
                    lname = input('enter libary member name:')
                    lfamily=input('enter libary member family name:')
                    llevel =input('enter libary member level:')
                    add_l_m(lname,lfamily,llevel)
                    logging.info(f'the libary member insert whiht name={lname} and family ={lfamily} libary member level = {llevel}')
                if option == 4:
                    lcode = input('enter libary member code(how do error):')
                    wcode = input('enter worker code(how say error):')
                    reason = input('enter reason of error:')
                    add_LME(wcode,lcode,reason)
                    logging.info(f'the LME insert whiht lcode={lcode} and type ={wcode}  reason = {reason}')
                if option == 5:
                    blcode = input('enter libary member code(how add to black list):')
                    breason = input('enter reason:')
                    Stime = input('enter Start time')
                    Ftime = input('enter finish time')
                    add_black_list(blcode,breason,Stime,Ftime)
                    logging.info(f'the black list insert whiht bcode={blcode} and reason ={breason} black list Start time = {Stime} and finish time = {Ftime}')
                if option == 6:
                    break
        if op==2:
            while True:
                print('-=====delete Menu=====-')
                print('1)delete book')
                print('2)delete worker')
                print('3)delete libary member')
                print('4)delete libary member error')
                print('5)delete black list')
                print('6)Exit')
                option=int(input('enter your chose:'))
                if option==1:
                    dbcode = int(input('enter book code to delete:'))
                    delete_book(dbcode)
                    logging.critical(f'the book with code = {dbcode} was deleted')
                if option==2:
                    dwcode = int(input('enter worker code to delete:'))
                    delete_worker(dwcode)
                    logging.critical(f'the worker with code={dwcode} was deleted')
                if option==3:
                    dlcode = int(input('enter libary member code to delete:'))
                    delete_l_m(dlcode)
                    logging.critical(f'the libary member with code={dlcode} was deleted')
                if option==4:
                    decode = int(input('enter error code to delete:'))
                    delete_LME(decode)
                    logging.critical(f'the libary member error with code={decode} was deleted')
                if option==5:
                    dblcode = int(input('enter black list to delete:'))
                    delete_bl(dblcode)
                    logging.critical(f'the black list with code={dblcode} was deleted')
                if option==6:
                    break
        if op==3:
            while True:
                print('=====Update Menu=====')
                print('1)Update book')
                print('2)Update worker')
                print('3)Update libary member')
                print('4)Update libary member error')
                print('5)Update black list')
                print('6)Exit')
                option = int(input('enter your chose:'))
                if option==1:
                    c = 0
                    try:
                        Nbcode = int(input('enter book code:'))
                    except ValueError:
                        print('error!you did not send any code for update')
                        logging.info('no code send to update book!')
                        c = 1
                    if c==0:
                        new_bname = input('enter the new book name:')
                        new_btype = input('enter the new book type:')
                        new_bsection = input('enter the new book section:')
                        update_book(Nbcode,new_bname,new_btype,new_bsection)
                    c = 0
                if option==2:
                    c = 0
                    try:
                        Nwcode=int(input('enter worker code to update they'))
                    except ValueError:
                        print('error!you did not send any code for update')
                        logging.info('no code send to update worker!')
                        c =1
                    if c==0:
                        new_wname=input('enter the new worker name:')
                        new_wfamily=input('enter the new worker family:')
                        new_resp=input('enter new worker `s resposibility:')
                        new_sec=input('enter worker section:')
                        update_worker(Nwcode,new_wname,new_wfamily,new_resp,new_sec)
                    c = 0
                if option==3:
                    c = 0
                    try:
                        Nlcode = int(input('enter the libaey member code to update:'))
                    except ValueError:
                        print('error!you did not send any code for update')
                        logging.info('no code send to update libary member!')
                        c =1
                    if c==0:
                        new_lname = input('enter new libary member name to update:')
                        new_lfamily = input('enter new libary member family:')
                        new_llevel = input('enter new libary member level:')
                        update_l_m(Nlcode,new_lname,new_lfamily,new_llevel)
                    c = 0
                if option==4:
                    c = 0
                    try:
                        new_ecode = int(input('enter the error code to update:'))
                    except ValueError:
                        print('error!you did not send any code for update')
                        logging.info('no code send to update libary member error!')             
                        c = 1
                    if c==0:
                        new_lcode = input('enter libary member code to update:')
                        new_wcode = input('enter worker code to update:')   
                        new_reason = input('enter new reason to update:')  
                        update_LME(new_ecode,new_lcode,new_wcode,new_reason)
                    c = 0
                if option==5:
                    c = 0
                    try:
                        new_blcode = int(input('enter black list to update:'))
                    except ValueError:
                        print('error!you did not send any code for update')
                        logging.info('no code send to update black list!') 
                        c = 1
                    if c==0:
                        blnew_lcode = input('enter libary code to update:')
                        new_Stime = input('enter new start time🏁:')
                        new_Ftime = input('enter new end time🏁:')
                        blnew_reason = input('enter new reason:')
                        update_black_list(new_blcode,blnew_lcode,new_Stime,new_Ftime,blnew_reason)
                    c = 0
                if option==6:
                    break
        if op==4:
            while True:
                print('=====Show Menu=====')
                print('1)Show books')
                print('2)Show workers')
                print('3)Show libary member')
                print('4)Show libary member error')
                print('5)Show black list')
                print('6)Exit')
                option = int(input('enter your chose:'))
                if option == 1:
                    show_books()
                if option== 2:
                    show_workers()
                if option == 3:
                    show_libary_member()
                if option == 4:
                    show_LME()
                if option == 5:
                    show_black_list()
                if option== 6:
                    break
        if op==5:
            while True:
                print('🔍=====Search Menu=====🔎')
                print('1)search book')
                print('2)search worker')
                print('3)search libary member')
                print('4)search libary member error')
                print('5)search black list')
                print('6)Exit')
                option = int(input('enter your chose:'))
                if option==1:
                    sbcode = int(input('enter book code to search:'))
                    search_book(sbcode)
                if option==2:
                    swcode=int(input('enter worker code to search:'))
                    search_workers(swcode)
                if option==3:
                    slcode = int(input('enter libary member code to search:'))
                    search_libary_member(slcode)
                if option==4:
                    secode = int(input('enter error code to search:'))
                    search_LME(secode)
                if option==5:
                    sblcode = int(input('enter black list code to search:'))
                    search_black_list(sblcode)
                if option==6:
                    break
        if op==6:
            print('finished')
            break
                    
                        
                        
                         
                        
                    
main()
                    