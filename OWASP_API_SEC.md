Session 1:
The new OWASP Top 10 API Security 2023

James Lee   | Security Solutions Architect  | F5

API Security is in the Grey area…
API Owners and SecOps

SecOps

API Owners (Dev Team)

• Responsible for the organization’s security policy and

• Responsible for designing the business logic with APIs

compliance

• Operating API G/W, API management and required

• Operating security policies in NG F/W, WAF, and Anti-Virus

IAM(Identity and Access Management) for APIs

• Managing all alerts, including FPs and FNs

• API Owners are not considered security experts.

• Normally, SecOps provides the guideline of API security to API

• Normally, API Owners manage the API G/W policies and

owners but they don't have control and visibility of API G/W or

code-level security but do not manage the organization-wide

API management.

2

©2022 F5

security policy or compliance.

N E W   O W A S P   A P I   T O P   1 0   -   2 0 2 3

OWASP API Top 10 - 2019

0
1
p
o
T

I

P
A
P
S
A
W
O

Broken Object Level Authorization

Broken User Authentication

Excessive Data Exposure

Lack of Resource & Rate Limiting

Broken Function Level Authorization

Mass Assignment

Security Misconfiguration

Injection

Improper Assets Management

Insufficient Logging & Monitoring

3

©2022 F5

Access Control

Network Security

App Security

N E W   O W A S P   A P I   T O P   1 0   -   2 0 2 3

OWASP API Top 10 - 2023

Broken Object Level Authorization

Broken Object Level Authorization

Broken User Authentication

Excessive Data Exposure

Lack of Resource & Rate Limiting

Broken Function Level Authorization

Mass Assignment

Security Misconfiguration

Injection

Improper Assets Management

Insufficient Logging & Monitoring

4

©2022 F5

Broken Authentication

Broken Object Property Level Authorization

Unrestricted Resource Consumption

Broken Function Level Authorization

Unrestricted Access to Sensitive Business Flows

Server Side Request Forgery

Security Misconfiguration

Improper Inventory Management

Unsafe Consumption of APIs

N E W   O W A S P   A P I   T O P   1 0   -   2 0 2 3

OWASP API Top 10 - 2023

API1. Broken Object Level Authorization

API2. Broken Authentication

API3. Broken Object Property Level Authorization

API4. Unrestricted Resource Consumption

API5. Broken Function Level Authorization

API6. Unrestricted Access to Sensitive Business Flows

API7. Server Side Request Forgery

API8. Security Misconfiguration

API9. Improper Inventory Management

API10. Unsafe Consumption of APIs

5

©2023 F5

Access Control

Network Security

App Security

N E W   O W A S P   A P I   T O P   1 0   -   2 0 2 3

How Can You Comply with the new OWASP 2023?

6

©2023 F5

N E W   O W A S P   A P I   T O P   1 0   -   2 0 2 3

Guidelines of the new OWASP API Top 10 - 2023

• Blocking ToR IPs, CORS

configuration, redirection

handlings and etc

• API key, Human/Non-

human detection and

OpenAPI validation

Follow

Principles

Do not

underestimate

weak configs

Use proactive

security when

Always verify

it's available

• Rate limiting, Bot

detection, SSRF

detection and etc.

7

©2023 F5

• Verify the data and

privilege. Even the one

from the trusted partners

API Security Maturity Model

8

©2022 F5

A P I   S E C U R I T Y   M A T U R I T Y   M O D E L

API Security Maturity Model

9

©2023 F5

A P I   S E C U R I T Y   M A T U R I T Y   M O D E L

API Security Maturity Model

10

©2023 F5

A P I   S E C U R I T Y   M A T U R I T Y   M O D E L

API Security Maturity Model

Predictive Security
Proactive Security

Behavioral detection
- Using A.I./ML
detection

- API Discovery
- Bot Protection
- WAF Protection

OAuth Access Control

API G/W
Traffic management
Basic Authentication(API Key)

Reactive Security

Understanding the importance
of the ‘API Security’

11

©2023 F5

Level 1

Level 2

Level 3

Level 4

Level 5

A P I   S E C U R I T Y   M A T U R I T Y   M O D E L

Reactive vs Proactive vs Predictive

Reactive

Proactive

Predictive

Premise

• Reactive cyber security introduces
defending against attacks that
have already happened.

• Proactive cyber security involves

identifying and addressing security risks
before an attack occurs.

• Using contextual analysis to
identify threats before they
become incidents

Examples

• Adding IPs to Deny-list after 10

failed logon attempts

• Payload inspection by a WAF/WAAP

Benefits

• Stop-gap when all controls fail

• Real runtime protection

• Behavioral – Malicious or
Suspicious user and API
client detection

• Advance warning and

protection

Powered By

•

Logs and telemetry data indicating
attacks

• Real time analysis of traffic

• Machine learning on

telemetry data

Gartner
Maturity Model
Levels

12

©2023 F5

•

Level 1 ~ Level 3

•

Level 4

•

Level 5

A P I   S E C U R I T Y   M A T U R I T Y   M O D E L

API Security Maturity Model at Runtime

Predictive
Security

Proactive
Security

Continuous Improvement

Using AI/ML to reduce

False Positive and

improve accuracy

Reactive
Security

13

©2023 F5

Session 1: The new OWASP Top 10 API Security 2023
API8:2023 – Security Misconfiguration

API8: Security Misconfiguration

Security misconfiguration vulnerabilities

occur when an API component is susceptible

to attack due to a misconfiguration or

nonsecure configuration

•

•

•

•

•

API Inventory/ documentation incomplete or missing

APIs don’t conform to OpenAPI specifications

Authentication token includes insecure configuration

PII data exists in the JWT or API request body

CORS misconfiguration

- An F&B outlet had an API not meant for

external users exposed putting PII information
for 100 Million users at risk

- Attacker used brute force to detect the

vulnerable API endpoint

15

©2023 F5

Source: samcurry.net

API8: Security Misconfiguration
Examples

Case#01.

Case#02.

Case#03.

• An attacker finds

• An attacker finds some API

• Some API endpoints include

the .bash_history file under the root

endpoints that are accessible from

potentially critical data in their token

directory of the server, which

the internet but don’t have the

or header or body, and an attacker

contains commands used by the

authentication mechanism.

can exploit those data potentially.

DevOps team to access the API.

16

©2023 F5

API8: Security Misconfiguration
How to Stop the Security Misconfiguration

17

©2023 F5

API8: Security Misconfiguration
How to Stop the Security Misconfiguration

OpenAPI Spec Validation

Strong AuthN/AuthZ

•

It is always recommended to enable OpenAPI

• Need to consider strong authN/authZ methods for your APIs

validation to perform a basic schema validation for

with standard-based protocols such as OAuth/OIDC or

your APIs.

SAML.

Continuous Monitoring

HTTP Methods Control

• Continuous assessment of the security effectiveness

• Enable only relevant HTTP methods for the specific API

of API endpoints.

endpoints.

TLS Policy Setting

• Need to have the capability to set up the different

CORS Policy

TLS policies based on the backend apps’

• Need to configure the correct CORS settings in your apps.

requirements.

18

©2023 F5

API8: Security Misconfiguration
Protection#01 – CORS Configuration

• The webserver has a vulnerable CORS setting with the wildcard(*).

20

©2023 F5

API8: Security Misconfiguration
Protection#01 – CORS Configuration

•

In XC WAAP, a user can configure the CORS policy. In this case,
‘https://*.f5.com’ and ‘https://*.nginx.com’ are only allowed.

21

©2023 F5

API8: Security Misconfiguration
Protection#01 – CORS Configuration

• By default, XC WAAP does not replace the server’s original

header.

• A user needs to remove the server’s original response using this

menu. Then, XC will respond with its CORS configuration.

22

©2023 F5

API8: Security Misconfiguration
Protection#01 – CORS Configuration

• Since the request includes the correct origin server in the header,

XC responds accordingly.

23

©2023 F5

API8: Security Misconfiguration
Protection#01 – CORS Configuration

• Since the request has the ‘un-allowed’ origin server, XC WAAP

does not respond accordingly. Thus, the request would be rejected
in the user’s browser.

24

©2023 F5

API8: Security Misconfiguration
Protection#02 – TLS Configuration

• Users can configure TLS security level in XC WAAP. In this

example, we set it to ‘Low’ which means the TLS1.0 is allowed.

25

©2023 F5

API8: Security Misconfiguration
Protection#02 – TLS Configuration

26

©2023 F5

• TLS v1.0 works correctly.

API8: Security Misconfiguration
Protection#02 – TLS Configuration

• Setting the TLS level to ‘High’ means TLSv1.2+ and PFS will be

only allowed.

27

©2023 F5

API8: Security Misconfiguration
Protection#02 – TLS Configuration

28

©2023 F5

• TLS v1.0 is NOT allowed in XC WAAP.

API8: Security Misconfiguration
Protection#02 – TLS Configuration

• A user also can custom TLS settings in XC WAAP.

29

©2023 F5

API8: Security Misconfiguration
Protection#03 – Continuous Monitoring

• With ‘Security Posture’ feature, XC can discover the potential misconfiguration of API endpoints.

• XC WAAP can discover any sensitive data in the API request or response.

30

©2023 F5

API8: Security Misconfiguration
Protection#03 – Continuous Monitoring

• XC WAAP can discover the Shadow APIs, API authentication types, and

their authentication state.

•

In this example, some APIs don’t have a proper auth mechanism(Un-
Authenticated) and they’re Shadow APIs which means API is unknown to
API owners.

• Those APIs can be categorized as high-risky APIs potentially, and likely it

happened because of ‘Security Misconfiguration’.

31

©2023 F5

API8: Security Misconfiguration
Protection#04 – Monitoring API Metrics

• XC WAAP is not just a security product, but it also provides detailed network

and app performance data.

• With monitoring for error rate or drop rate for the API endpoints, a user can

find any potential service issues earlier.

32

©2023 F5

API8: Security Misconfiguration
Protection#04 – Monitoring API Metrics

33

©2023 F5

API8: Security Misconfiguration
Protection#04 – Monitoring API Metrics

34

©2023 F5

API8: Security Misconfiguration
Protection#05 – OpenAPI Validation

• A user can configure the OpenAPI validation action with ‘Report’ and using

the feature as a ‘validator’ to find potential errors in API endpoint
implementation.

35

©2023 F5

API8: Security Misconfiguration
Protection#06 – HTTP Verbs Control

• A user can limit the HTTP methods, query and headers for specific API

endpoints manually.

36

©2023 F5

API8: Security Misconfiguration
Protection#06 – HTTP Verbs Control

• GET is allowed, but POST is blocked.

37

©2023 F5

API8: Security Misconfiguration
Protection#06 – HTTP Verbs Control

38

©2023 F5

Session 1: The new OWASP Top 10 API Security 2023
API10:2023 – Unsafe Consumption of APIs

API10: Unsafe Consumption of APIs

Developers tend to trust data received from

3rd party APIs, especially for APIs from well-

known companies. Thus, it sometimes has a

lack of input validation and sanitization for

those APIs.

•

•

•

•

Does not properly validate and sanitize the data

from 3rd party companies.

Blindly follows redirections.

No timeout mechanism with 3rd party APIs.

No limit the number of resources.

40

©2023 F5

API10: Unsafe Consumption of APIs
How does it work? And why does it risky?

Payment data gathered from 3rd
party

Map data gathered from 3rd
party

Map service

Payment service

Ride sharing Company - A

41

©2023 F5

API10: Unsafe Consumption of APIs
How does it work? And why does it risky?

C o m p r o m i s e d

Payment data gathered from 3rd
party

Malicious data is being sent in
response from 3rd party API

Malicious data is being sent in
response from 3rd party API
Map data gathered from 3rd
party

Map service

Payment service

Ride sharing Company - A

42

©2023 F5

OWASP Recommendation

43

©2023 F5

API10: Unsafe Consumption of APIs
How to Stop the ‘Unsafe Consumption of APIs’

N G   F / W

R e q u e s t s

R e q u e s t s

R e q u e s t s

44

©2023 F5

API10: Unsafe Consumption of APIs
How to Stop the ‘Unsafe Consumption of APIs’

N G   F / W

R e q u e s t s

M a l i c i o u s
R e s p o n s e

45

©2023 F5

API10: Unsafe Consumption of APIs
How to Stop the ‘Unsafe Consumption of APIs’

N G   F / W

R e q u e s t s

R e q u e s t s

R e q u e s t s

46

©2023 F5

API10: Unsafe Consumption of APIs
How to Stop the ‘Unsafe Consumption of APIs’

Secure Proxy for External API calls

• With proxy configuration with the custom script,

reverse proxy can validate and sanitize the response

data from external APIs.

OpenAPI Spec Validation

• With OpenAPI validation process, you can validate the

response from 3rd party API vendors.

47

©2023 F5

API10: Unsafe Consumption of APIs
Protection#01 – Secure Proxy for External API calls

• The internal app can fetch the user’s data

from the external company via API.

•

•

If the external company’s app is compromised, it could send malicious content.

In this example, the attacker put the SQLi payload in the ‘email’ field. If the internal app trusts the 3rd
party company’s data without additional validation, this could cause the SQLi attack.

• This example is the same example that OWASP described as ‘Scenario #1’.

48

©2023 F5

API10: Unsafe Consumption of APIs
Protection#01 – Secure Proxy for External API calls

3rd Party Company

[api.external.com]

FQDN Node

{

}

{

}

"email": "james@test.com",
"age": "32",
"company": "F5"

Proxy initiates the ‘Server-Side’
access to the external company’s
API endpoint.

Register the external
domain in the local DNS
and resolve it to the VS IP.
Or adding it to the host file
of the app.

"email": "admin' OR 1=1--",
"age": "32",
"company": "F5"

VS: 10.1.1.55

The internal app initiates access to
the VS of the Proxy.

Proxy policy can validate the input data
from the external company.

Company - A

A user accesses the
’Company A’ app.

49

©2023 F5

API10: Unsafe Consumption of APIs
Protection#01 – Secure Proxy for External API calls

•

If the received data is aligned with the defined format in the Proxy policy, the data
is consumed as normal.

• However, if the data format violates the defined format in the Proxy policy, Proxy

reset the session.

50

©2023 F5

API10: Unsafe Consumption of APIs
Protection#02 – OpenAPI Validation

3rd Party Company

[api.external.com]

Public DNS
Pool

Register the external
domain in the local DNS
and resolve it to the API
G/W  VS IP. Or adding it to
the host file of the app.

The request is forwarded to the 3rd
party company’s API endpoint
through the internet.

Proxy VS:
api.external.com

The internal app initiates access to
the API G/W  VS.

{
{

}
}

"email": "admin' OR 1=1--",
"email": "james@test.com",
"age": "32",
"age": "32",
"company": "F5"
"company": "F5"

If the response complies with the
OpenAPI response rule, API G/W
accepts the response.

If the response violates the OpenAPI
response rule, API G/W reports or blocks
the response.

A user accesses the
’Company A’ app.

51

©2023 F5

Proxy

Company - A

Web App and API Attack Pattern

DDoS

Bot Protection

Mobile App Protection

Behavioral App Protection

WAF

Access Control

52

©2023 F5

