// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract MedicineTracker {
    struct Medicine {
        string medID;
        string name;
        string manufacturer;
        string expiryDate;
        string currentStatus;
        string[] history;
    }

    mapping(string => Medicine) public medicines;

    function addMedicine(
        string memory _medID,
        string memory _name,
        string memory _manufacturer,
        string memory _expiryDate
    ) public {
        Medicine storage med = medicines[_medID];
        med.medID = _medID;
        med.name = _name;
        med.manufacturer = _manufacturer;
        med.expiryDate = _expiryDate;
        med.currentStatus = "Manufactured";
        med.history.push("Manufactured by Manufacturer");
    }

    function updateStatus(string memory _medID, string memory _status) public {
        Medicine storage med = medicines[_medID];
        med.currentStatus = _status;
        med.history.push(_status);
    }

    function getMedicine(string memory _medID)
        public
        view
        returns (
            string memory,
            string memory,
            string memory,
            string memory,
            string memory,
            string[] memory
        )
    {
        Medicine storage med = medicines[_medID];
        return (
            med.medID,
            med.name,
            med.manufacturer,
            med.expiryDate,
            med.currentStatus,
            med.history
        );
    }
}
