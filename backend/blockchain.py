from web3 import Web3
import json

GANACHE_URL = "http://127.0.0.1:7545"
w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

with open("backend/contract_info.json") as f:
    contract_data = json.load(f)

contract = w3.eth.contract(address=contract_data["address"], abi=contract_data["abi"])
my_address = w3.eth.accounts[0]
private_key = "0xb9213d8abbcb55e988b3232d9829d5e1a26ad0e46488c162c21245092c7ad287"

def add_medicine(medID, name, manufacturer, expiryDate):
    tx = contract.functions.addMedicine(medID, name, manufacturer, expiryDate).build_transaction({
        "from": my_address,
        "nonce": w3.eth.get_transaction_count(my_address),
        "gas": 3000000,
        "gasPrice": w3.to_wei("20", "gwei")
    })
    signed = w3.eth.account.sign_transaction(tx, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    return w3.to_hex(tx_hash)

def update_status(medID, status):
    tx = contract.functions.updateStatus(medID, status).build_transaction({
        "from": my_address,
        "nonce": w3.eth.get_transaction_count(my_address),
        "gas": 3000000,
        "gasPrice": w3.to_wei("20", "gwei")
    })
    signed = w3.eth.account.sign_transaction(tx, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    return w3.to_hex(tx_hash)

def get_medicine(medID):
    return contract.functions.getMedicine(medID).call()
