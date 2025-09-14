from solcx import compile_standard, install_solc
from web3 import Web3
import json

# Install Solidity compiler
install_solc("0.8.0")

# Load contract
with open("contracts/MedicineTracker.sol", "r") as file:
    contract_source = file.read()

# Compile contract
compiled_sol = compile_standard({
    "language": "Solidity",
    "sources": {"MedicineTracker.sol": {"content": contract_source}},
    "settings": {"outputSelection": {"*": {"*": ["abi", "metadata", "evm.bytecode", "evm.sourceMap"]}}},
}, solc_version="0.8.0")

with open("compiled.json", "w") as f:
    json.dump(compiled_sol, f)

# Extract ABI + bytecode
abi = compiled_sol["contracts"]["MedicineTracker.sol"]["MedicineTracker"]["abi"]
bytecode = compiled_sol["contracts"]["MedicineTracker.sol"]["MedicineTracker"]["evm"]["bytecode"]["object"]

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
chain_id = 1337
my_address = w3.eth.accounts[0]
private_key = "0xb9213d8abbcb55e988b3232d9829d5e1a26ad0e46488c162c21245092c7ad287"  # from Ganache

# Deploy contract
MedicineTracker = w3.eth.contract(abi=abi, bytecode=bytecode)
nonce = w3.eth.get_transaction_count(my_address)
txn = MedicineTracker.constructor().build_transaction({
    "from": my_address,
    "nonce": nonce,
    "gas": 3000000,
    "gasPrice": w3.to_wei("20", "gwei"),
})
signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
tx_hash = w3.eth.send_raw_transaction(signed_txn.raw_transaction)
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed at:", tx_receipt.contractAddress)

# Save ABI + Address
with open("backend/contract_info.json", "w") as f:
    json.dump({"abi": abi, "address": tx_receipt.contractAddress}, f)
