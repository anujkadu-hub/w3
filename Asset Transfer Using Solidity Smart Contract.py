
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract AssetTransfer {

    mapping(uint => address) public owner;

    function createAsset(uint id) public {
        require(owner[id] == address(0), "Asset exists");
        owner[id] = msg.sender;
    }

    function transferAsset(uint id, address newOwner) public {
        require(owner[id] == msg.sender, "Not owner");
        require(newOwner != address(0), "Invalid address");

        owner[id] = newOwner;
    }

    function getOwner(uint id) public view returns(address) {
        return owner[id];
    }
}
