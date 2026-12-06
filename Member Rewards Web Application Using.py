
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract MemberRewards {

    mapping(address => uint) public points;

    function addPoints(address member, uint amount) public {
        points[member] += amount;
    }

    function redeemPoints(uint amount) public {
        require(points[msg.sender] >= amount, "Insufficient points");
        points[msg.sender] -= amount;
    }

    function getPoints(address member) public view returns(uint) {
        return points[member];
    }
}
