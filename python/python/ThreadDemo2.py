import threading
def Demo():
    tid = threading.get_ident()
    print("Inside Demo",threading.get_ident())
    print(f"Stated thred {tid}")
    print("Current how  may threds are alive:",threading.current_thread())
    

def main():
    print("Inside Main",threading.get_ident())
    t1 = threading.Thread(target=Demo)
    t2 = threading.Thread(target=Demo)
    t1.start()
    t2.start()
    print("Current how  may threds are alive:",threading.active_count())
    t1.join()
    t2.join()
    print("Current how  may threds are alive:",threading.active_count())
    print("Current how  may threds are alive:",threading.current_thread())




if __name__ == "__main__":
    main()