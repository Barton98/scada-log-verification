*** Settings ***
Documentation     SCADA System Verification Suite
...               Validates that RTU log entries are consistent with
...               the events stored in the SCADA database.
Library           MikroLib.py
Suite Setup       Log    Starting SCADA verification tests    console=True
Suite Teardown    Log    All SCADA verification tests completed    console=True

*** Variables ***
${LOG_FILE}       system.log
${DB_FILE}        scada.db

*** Test Cases ***
Verify Critical Alarm Exists In Logs
    [Documentation]    Confirms that a CRITICAL event was recorded in the RTU logs.
    [Tags]    logs    critical    smoke
    ${found}=    Search Log For Pattern    ${LOG_FILE}    CRITICAL
    Should Be True    ${found}    CRITICAL entry not found in ${LOG_FILE}!

Verify Station A Has Alarm Status In Database
    [Documentation]    Checks that Station_A is flagged as ALARM in the database,
    ...                matching the critical event found in logs.
    [Tags]    database    alarm    smoke
    ${status}=    Get Station Status From Db    ${DB_FILE}    Station_A
    Should Be Equal    ${status}    ALARM
    ...    Station_A expected status ALARM but got ${status}
    Log To Console    \nStation_A database status: ${status} - Matches log data.

Verify Station B Is Healthy
    [Documentation]    Confirms that Station_B has no active alarms.
    [Tags]    database    health-check
    ${status}=    Get Station Status From Db    ${DB_FILE}    Station_B
    Should Be Equal    ${status}    OK
    ...    Station_B expected status OK but got ${status}
    Log To Console    \nStation_B database status: ${status} - No alarms.

Cross-Reference Log Alarm With Database Status
    [Documentation]    End-to-end check: verifies that a power failure in logs
    ...                corresponds to an ALARM status in the database for the
    ...                same station. This simulates a real operator workflow.
    [Tags]    integration    cross-reference
    # Step 1: Confirm the log contains a power failure for Station_A
    ${log_lines}=    Get Log Lines Matching    ${LOG_FILE}    Power failure
    ${line_count}=    Get Length    ${log_lines}
    Should Be True    ${line_count} > 0
    ...    No 'Power failure' entries found in logs!
    Log To Console    \nFound ${line_count} power failure log entry(ies).

    # Step 2: Confirm the database reflects the alarm
    ${db_status}=    Get Station Status From Db    ${DB_FILE}    Station_A
    Should Be Equal    ${db_status}    ALARM
    ...    Database status mismatch for Station_A!
    Log To Console    \nCross-reference passed: Log alarm matches DB status (${db_status}).

Verify Warning Count In Logs
    [Documentation]    Checks that the expected number of WARNING entries exists
    ...                in the log file.
    [Tags]    logs    warning
    ${count}=    Count Log Occurrences    ${LOG_FILE}    WARNING
    Should Be True    ${count} >= 1
    ...    Expected at least 1 WARNING entry, found ${count}.
    Log To Console    \nWARNING entries in log: ${count}

Verify Unknown Station Returns Not Found
    [Documentation]    Ensures querying a non-existent station returns NOT_FOUND
    ...                rather than causing an error.
    [Tags]    database    negative-test
    ${status}=    Get Station Status From Db    ${DB_FILE}    Station_X
    Should Be Equal    ${status}    NOT_FOUND
    ...    Expected NOT_FOUND for unknown station, got ${status}
    Log To Console    \nNon-existent station handled correctly: ${status}

Verify Total Event Count In Database
    [Documentation]    Confirms the database has the expected number of event records.
    [Tags]    database    data-integrity
    ${count}=    Get Event Count    ${DB_FILE}
    Should Be True    ${count} == 4
    ...    Expected 4 events in database, found ${count}.
    Log To Console    \nTotal events in database: ${count}

Verify All OK Stations
    [Documentation]    Retrieves all stations with OK status and validates
    ...                the expected ones are present.
    [Tags]    database    bulk-query
    ${ok_stations}=    Get All Stations With Status    ${DB_FILE}    OK
    Should Contain    ${ok_stations}    Station_B
    Should Contain    ${ok_stations}    Station_D
    Log To Console    \nStations with OK status: ${ok_stations}
