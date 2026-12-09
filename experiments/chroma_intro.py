import chromadb
from sentence_transformers import SentenceTransformer

# Pre-trained model that we have been using our last experiments
model = SentenceTransformer("all-MiniLM-L6-v2")

# chromadb: we storage info in memory and doesn't persist on disk
client = chromadb.EphemeralClient()
collection = client.create_collection(name="owasp_top10")

chunks = [ 
    # Origin: https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/
    {
        'id': 'A01:2025',
        'title': 'Broken Access Control',
        'description': 'Access control enforces policy such that users cannot act outside of their intended permissions. Failures typically lead to unauthorized information disclosure, modification or destruction of all data, or performing a business function outside the users limits. Common access control vulnerabilities include: Violation of the principle of least privilege, commonly known as deny by default, where access should only be granted for particular capabilities, roles, or users, but is available to anyone. Bypassing access control checks by modifying the URL (parameter tampering or force browsing), internal application state, or the HTML page, or by using an attack tool that modifies API requests. Permitting viewing or editing someone elses account by providing its unique identifier (insecure direct object references) An accessible API with missing access controls for POST, PUT, and DELETE. Elevation of privilege. Acting as a user without being logged in or or gaining privileges beyond those expected of the logged in user (e.g. admin access). Metadata manipulation, such as replaying or tampering with a JSON Web Token (JWT) access control token, a cookie or hidden field manipulated to elevate privileges, or abusing JWT invalidation. CORS misconfiguration allows API access from unauthorized or untrusted origins. Force browsing (guessing URLs) to authenticated pages as an unauthenticated user or to privileged pages as a standard user.'
    },
    # Origin: https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/
    {
        'id': 'A02:2025',
        'title': 'Security Misconfiguration',
        'description': 'Security misconfiguration is when a system, application, or cloud service is set up incorrectly from a security perspective, creating vulnerabilities. The application might be vulnerable if: It is missing appropriate security hardening across any part of the application stack or improperly configured permissions on cloud services. Unnecessary features are enabled or installed (e.g., unnecessary ports, services, pages, accounts, testing frameworks, or privileges). Default accounts and their passwords are still enabled and unchanged. A lack of central configuration for intercepting excessive error messages. Error handling reveals stack traces or other overly informative error messages to users. For upgraded systems, the latest security features are disabled or not configured securely. Excessive prioritization of backward compatibility leading to insecure configuration. The security settings in the application servers, application frameworks (e.g., Struts, Spring, ASP.NET), libraries, databases, etc., are not set to secure values. The server does not send security headers or directives, or they are not set to secure values. Without a concerted, repeatable application security configuration hardening process, systems are at a higher risk.'
    },
    # Origin: https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/
    {
        'id': 'A03:2025',
        'title': 'Software Supply Chain Failures',
        'description': 'Software supply chain failures are breakdowns or other compromises in the process of building, distributing, or updating software. They are often caused by vulnerabilities or malicious changes in third-party code, tools, or other dependencies that the system relies on. You are likely vulnerable if: you do not carefully track the versions of all components that you use (both client-side and server-side). This includes components you directly use as well as nested (transitive) dependencies. the software is vulnerable, unsupported, or out of date. This includes the OS, web/application server, database management system (DBMS), applications, APIs and all components, runtime environments, and libraries. you do not scan for vulnerabilities regularly and subscribe to security bulletins related to the components you use. you do not have a change management process or tracking of changes within your supply chain, including tracking IDEs, IDE extensions and updates, changes to your organizations code repository, sandboxes, image and library repositories, the way artifacts are created and stored, etc. Every part of your supply chain should be documented, especially changes. you have not hardened every part of your supply chain, with a special focus on access control and the application of least privilege. your supply chain systems do not have any separation of duty. No single person should be able to write code and promote it all the way to production without oversight from another human being. components from untrusted sources, across any part of the tech stack, are used in or can impact on production environments. you do not fix or upgrade the underlying platform, frameworks, and dependencies in a risk-based, timely fashion. This commonly happens in environments when patching is a monthly or quarterly task under change control, leaving organizations open to days or months of unnecessary exposure before fixing vulnerabilities. software developers do not test the compatibility of updated, upgraded, or patched libraries. you do not secure the configurations of every part of your system (see A02:2025-Security Misconfiguration). your CI/CD pipeline has weaker security than the systems it builds and deploys, especially if it is complex.'
    },
    # Origin: https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/
    {
        'id': "A04:2025",
        'title': 'Cryptographic Failures',
        'description': 'Generally speaking, all data in transit should be encrypted at the transport layer (OSI layer 4). Previous hurdles such as CPU performance and private key/certificate management are now handled by CPUs having instructions designed to accelerate encryption (eg: AES support) and private key and certificate management being simplified by services like LetsEncrypt.org with major cloud vendors providing even more tightly integrated certificate management services for their specific platforms. Beyond securing the transport layer, it is important to determine what data needs encryption at rest as well as what data needs extra encryption in transit (at the application layer, OSI layer 7). For example, passwords, credit card numbers, health records, personal information, and business secrets require extra protection, especially if that data falls under privacy laws, e.g., EUs General Data Protection Regulation (GDPR), or regulations such as PCI Data Security Standard (PCI DSS). For all such data: Are any old or weak cryptographic algorithms or protocols used either by default or in older code? Are default crypto keys in use, are weak crypto keys generated, are keys re-used, or is proper key management and rotation missing? Are crypto keys checked into source code repositories? Is encryption not enforced, e.g., are any HTTP headers (browser) security directives or headers missing? Is the received server certificate and the trust chain properly validated? Are initialization vectors ignored, reused, or not generated sufficiently secure for the cryptographic mode of operation? Is an insecure mode of operation such as ECB in use? Is encryption used when authenticated encryption is more appropriate? Are passwords being used as cryptographic keys in the absence of a password based key derivation function? Is randomness used that was not designed to meet cryptographic requirements? Even if the correct function is chosen, does it need to be seeded by the developer, and if not, has the developer over-written the strong seeding functionality built into it with a seed that lacks sufficient entropy/unpredictability? Are deprecated hash functions such as MD5 or SHA1 in use, or are non-cryptographic hash functions used when cryptographic hash functions are needed? Are cryptographic error messages or side channel information exploitable, for example in the form of padding oracle attacks? Can the cryptographic algorithm be downgraded or bypassed? See references ASVS: Cryptography (V11), Secure Communication (V12) and Data Protection (V14).'
    }
]

toEmbedde = []
for chunk in chunks:
    chunk["embedding_text"] = chunk["id"] + "---" + chunk["title"] + "---" + chunk["description"]
    toEmbedde.append(chunk["embedding_text"])

owasp_embedding = model.encode(toEmbedde)

for i, chunk in enumerate(chunks):
    collection.add(ids=chunk["id"], documents=chunk["embedding_text"], embeddings=owasp_embedding[i], metadatas={'title': chunk["title"]})

# Now we'll re-use a question from owasp_chunk_embedding.py
question = "My website it's duplicated, they modifying my url that provides an accesible API with missing access controls for POST, PUT and DELETE. The worst of all this situaation is they made a elevation of privilege on my system."
question_embedding = model.encode(question)

result = collection.query(query_embeddings=question_embedding, n_results=2)
print(result)

