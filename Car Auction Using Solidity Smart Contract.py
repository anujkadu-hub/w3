
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract CarAuction {

    address public owner;
    address public highestBidder;
    uint public highestBid;
    bool public ended;

    constructor() {
        owner = msg.sender;
    }

    function bid() public payable {
        require(!ended, "Auction ended");
        require(msg.value > highestBid, "Bid too low");

        highestBidder = msg.sender;
        highestBid = msg.value;
    }

    function endAuction() public {
        require(msg.sender == owner, "Only owner");
        require(!ended, "Already ended");

        ended = true;
        payable(owner).transfer(highestBid);
    }
}
