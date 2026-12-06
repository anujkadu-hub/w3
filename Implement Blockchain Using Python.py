
import hashlib
import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now())
        self.data = data
        self.previous_hash = previous_hash

        block_data = str(index) + self.timestamp + data + previous_hash
        self.hash = hashlib.sha256(block_data.encode()).hexdigest()


blockchain = []

# Genesis Block
genesis = Block(0, "Genesis Block", "0")
blockchain.append(genesis)

# Creating new blocks
for i in range(1, 4):
    previous = blockchain[-1]
    new_block = Block(i, "Transaction " + str(i), previous.hash)
    blockchain.append(new_block)

# Display Blockchain
for block in blockchain:
    print("\nBlock:", block.index)
    print("Data:", block.data)
    print("Previous Hash:", block.previous_hash)
    print("Hash:", block.hash)
