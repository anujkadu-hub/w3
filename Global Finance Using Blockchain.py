
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract GlobalFinance {

    uint public totalTransactions;

    event MoneySent(address from, address to, uint amount);

    function sendMoney(address payable receiver) public payable {
        require(msg.value > 0, "Amount must be greater than zero");

        receiver.transfer(msg.value);

        totalTransactions++;

        emit MoneySent(msg.sender, receiver, msg.value);
    }
}
