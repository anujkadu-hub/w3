
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract IoTTracking {

    struct Device {
        string location;
        bool registered;
    }

    mapping(uint => Device) public devices;

    function registerDevice(uint id, string memory location) public {
        require(!devices[id].registered, "Already registered");

        devices[id] = Device(location, true);
    }

    function updateLocation(uint id, string memory location) public {
        require(devices[id].registered, "Device not found");

        devices[id].location = location;
    }

    function getLocation(uint id) public view returns(string memory) {
        return devices[id].location;
    }
}
