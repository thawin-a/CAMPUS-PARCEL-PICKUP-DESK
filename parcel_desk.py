"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.
class ParcelDesk:
    def __init__(self):
        pass
    
    # def register(id, owner) -> Parcel:
    #     return(Parcel(id, owner))


    # def find(id) -> Parcel:
    #     return(Parcel)


    # def pending_for(owner) -> list[str]:

    # def pickup(id, owner) -> str:

    # def history() -> list[str]:

    # def len(desk):