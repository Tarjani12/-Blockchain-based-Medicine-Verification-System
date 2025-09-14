from web3 import Web3
import json

GANACHE_URL = "http://127.0.0.1:7545"

w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

# Use first account from Ganache
PUBLIC_KEY = w3.eth.accounts[0]
PRIVATE_KEY = "0xb9213d8abbcb55e988b3232d9829d5e1a26ad0e46488c162c21245092c7ad287"

# Contract details will be filled after deployment
CONTRACT_ADDRESS = None
ABI = None
