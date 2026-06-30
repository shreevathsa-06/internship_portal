# Internship Portal: Comprehensive System Overview & User Manual

Welcome to the **Internship Portal**. This document provides a complete, end-to-end overview of the platform. It is designed to help new clients, stakeholders, and users understand exactly how the system operates, who uses it, and the specific workflows assigned to each user role.

The platform is designed to bridge the gap between **Students** seeking industry experience and **Companies** looking for talent, all governed by a central **Administrator**.

---

## 1. System Architecture at a Glance
The system operates on three primary user roles:
1. **The Student (Applicant):** Browses and applies for internships.
2. **The Company (Employer):** Posts opportunities, sets academic criteria, and reviews applications.
3. **The Administrator (Moderator):** Oversees platform health, moderates data, and manages users.

> [!NOTE]
> The system utilizes automated academic verification. When a company posts an internship, they can set minimum grade thresholds (CGPA, PUC/Diploma, SSLC). If a student does not meet these exact thresholds, the system automatically blocks their application.

---

## 2. The Student Role (Applicant)
**Objective:** To find relevant internships, apply seamlessly, and track application progress.

### What the Student Can Do:
*   **Register & Create Profile:** A student signs up by selecting the "Student" role. Their account is automatically tied to a student dashboard.
*   **Browse Opportunities:** Upon logging in, the student lands on their Dashboard. Here, they see statistics (Total Applications, Shortlisted, Selected) and a real-time feed of all active internships posted by companies.
*   **View Details:** Students can see the job title, company name, description, stipend amount, location, and application deadline.
*   **Apply for Internships:** 
    *   By clicking "Apply Now," the student is taken to an application form.
    *   They input their contact details (Email, Phone) and their exact academic records (Degree CGPA, PUC/Diploma Percentage, SSLC Percentage).
    *   *Automated Check:* The system instantly verifies their grades against the company's hidden requirements. If they fail, they are shown a specific error. If they pass, their application is securely submitted.
*   **Track Application Status:** At the bottom of the dashboard, a tracking table shows a history of all their applications along with live, color-coded status badges (`Applied`, `Shortlisted`, `Selected`, `Rejected`).
*   **Receive Email Notifications:** When the company reviews their application, the student automatically receives an email detailing the next steps, interview links, or rejection notices.

---

## 3. The Company Role (Employer)
**Objective:** To post internship vacancies, filter candidates automatically, and manage the hiring pipeline.

### What the Company Can Do:
*   **Register & Profile Setup:** A company registers by selecting the "Company" role, giving them access to the Employer Dashboard.
*   **Post New Internships:** 
    *   The company navigates to the "Post Internship" form. 
    *   They define the job (Title, Description, Stipend, Deadline).
    *   *Setting the Bar:* They can optionally define strict academic minimums (e.g., Minimum 7.5 CGPA, 75% PUC, 70% SSLC). The system enforces this automatically, saving the HR team from reviewing unqualified candidates.
*   **Manage Live Internships:** The dashboard displays a summary of all active postings the company has created.
*   **Review Student Applications:** 
    *   Companies see a clean table of every student who successfully bypassed the academic filter and applied.
    *   They can see when the student applied and their current status.
*   **Take Action (Hiring Pipeline):**
    *   **Reject:** Clicking this instantly updates the student's status to "Rejected" and sends an automated polite rejection email to the student.
    *   **Shortlist / Select:** Clicking these opens a secure "Send Email" form. The company can type a custom message (like a Zoom interview link or a technical assignment). Upon submission, the student's status upgrades, and the custom email is immediately dispatched to the student's inbox.

---

## 4. The Administrator Role (Platform Moderator)
**Objective:** To govern the platform, ensure data integrity, and resolve user issues.

> [!IMPORTANT]
> The Administrator does not use the standard frontend. They operate entirely from the secure, password-protected backend (The Django Admin Console).

### What the Administrator Can Do:
*   **Total User Management:** The admin can view every registered Student and Company. If a company is fraudulent, the admin can ban or delete their account. If a student forgets a password, the admin can trigger a reset.
*   **Content Moderation:** The admin has a bird's-eye view of every internship posted. They can edit descriptions for clarity, fix typos, or forcefully delete job postings that violate platform terms.
*   **Application Oversight:** The admin can see the flow of applications. In the event of a system dispute, the admin has the ultimate authority to manually change an application's status from the backend database.
*   **Database Control:** The admin interface allows for direct manipulation of the raw data without writing database code (SQL), ensuring that the platform owner always remains in control of their platform's data.

---

## Summary of the Core Workflow

1. **Company A** logs in and posts a "Software Developer Intern" position requiring an 8.0 CGPA.
2. **Student B** (with a 7.5 CGPA) attempts to apply. The system blocks them immediately, keeping Company A's inbox clean.
3. **Student C** (with an 8.5 CGPA) applies. The application goes through.
4. **Company A** sees Student C on their dashboard. They click "Shortlist", type an interview date into the custom form, and hit submit.
5. **Student C** instantly receives the interview email and sees their dashboard status change to a yellow "Shortlisted" badge.
6. The **Administrator** silently monitors the platform ensuring zero downtime or spam.
