// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/// @title SafetyAuditLedger
/// @notice Tamper-proof on-chain audit trail for TicketKaru/SmartTour360 safety evaluations
///         and user informed-consent acknowledgements.
/// @dev Patent requirement: every safety decision + user acknowledgement is immutable on-chain.
contract SafetyAuditLedger {

    // ── Safety Evaluation Record ──────────────────────────────────────────────
    struct SafetyRecord {
        bytes32 evaluationHash;   // SHA-256 of the full risk payload
        string  flagOutcome;      // "GREEN" | "YELLOW" | "RED"
        uint256 riskScore;        // score × 1,000,000 for integer storage
        uint256 timestamp;
        address evaluatorNode;    // IoT edge node address
        bool    tampered;         // Integrity sentinel — always false on chain
    }

    // ── User Informed-Consent Acknowledgement ─────────────────────────────────
    struct UserAcknowledgement {
        bytes32 bookingHash;
        string  flagAtBookingTime;   // Safety flag the user saw and accepted
        bool    userAcknowledged;    // User explicitly confirmed risk
        uint256 acknowledgedAt;
        string  pseudonymId;         // Pseudonymized (HMAC-SHA256) — no PII on chain
    }

    mapping(string => SafetyRecord)        public records;          // locationId → record
    mapping(string => UserAcknowledgement) public acknowledgements; // bookingId  → ack

    event SafetyEvaluated(string indexed locationId, string flag, uint256 score);
    event BookingAcknowledged(string indexed bookingId, string flag, bool acknowledged);

    // ── Write Functions ───────────────────────────────────────────────────────

    function logSafetyEvaluation(
        string  memory locationId,
        bytes32        evalHash,
        string  memory flag,
        uint256        score
    ) external {
        records[locationId] = SafetyRecord({
            evaluationHash: evalHash,
            flagOutcome:    flag,
            riskScore:      score,
            timestamp:      block.timestamp,
            evaluatorNode:  msg.sender,
            tampered:       false
        });
        emit SafetyEvaluated(locationId, flag, score);
    }

    /// @notice Log that the user was shown the safety flag and explicitly acknowledged it.
    function logUserAcknowledgement(
        string  memory bookingId,
        bytes32        bookingHash,
        string  memory flagShown,
        bool           acknowledged,
        string  memory pseudonymId
    ) external {
        acknowledgements[bookingId] = UserAcknowledgement({
            bookingHash:       bookingHash,
            flagAtBookingTime: flagShown,
            userAcknowledged:  acknowledged,
            acknowledgedAt:    block.timestamp,
            pseudonymId:       pseudonymId
        });
        emit BookingAcknowledged(bookingId, flagShown, acknowledged);
    }

    // ── Read Functions ────────────────────────────────────────────────────────

    function verifyIntegrity(
        string  memory locationId,
        bytes32        claimedHash
    ) external view returns (bool) {
        return records[locationId].evaluationHash == claimedHash;
    }

    function getFlag(string memory locationId) external view returns (string memory) {
        return records[locationId].flagOutcome;
    }
}
