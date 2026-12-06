
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract FitnessRewards {

    mapping(address => uint) public rewards;

    function completeWorkout(uint points) public {
        rewards[msg.sender] += points;
    }

    function getRewards() public view returns(uint) {
        return rewards[msg.sender];
    }

    function redeemRewards(uint points) public {
        require(rewards[msg.sender] >= points, "Not enough points");
        rewards[msg.sender] -= points;
    }
}
