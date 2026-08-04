# ft_transcendence — Régua de avaliação (peer evaluation)

**Critérios usados na defesa entre pares para validar o projeto e a entrega.**  
O texto abaixo corresponde à escala de avaliação; as perguntas originais do sujeito estão em inglês, como no Intra.

## Summary

- A avaliação deve restringir-se ao trabalho presente no repositório Git do grupo.
- O projeto precisa de **no mínimo 14 pontos de módulos** para ser aprovado.
- Todos os membros da equipa devem estar presentes e participar na defesa; o README (incl. módulos e justificações) é verificável.

## Contents

- [Chapter I: Introduction and guidelines for evaluators](#chapter-i-introduction-and-guidelines-for-evaluators)
- [Chapter II: Preliminaries](#chapter-ii-preliminaries)
  - [II.1 Team presence](#ii1-team-presence)
  - [II.2 Individual contributions](#ii2-individual-contributions)
  - [II.3 README verification](#ii3-readme-verification)
  - [II.4 Project coherence](#ii4-project-coherence)
  - [II.5 Git history](#ii5-git-history)
- [Chapter III: General requirements](#chapter-iii-general-requirements)
- [Chapter IV: Technical requirements](#chapter-iv-technical-requirements)
- [Chapter V: Modules verification](#chapter-v-modules-verification)
  - [V.1 Module points](#v1-module-points)
  - [V.2 Major modules](#v2-major-modules)
  - [V.3 Minor modules](#v3-minor-modules)
  - [V.4 Modules of choice](#v4-modules-of-choice)
- [Chapter VI: Code quality](#chapter-vi-code-quality)
- [Chapter VII: Functionality](#chapter-vii-functionality)
- [Chapter VIII: Final verification](#chapter-viii-final-verification)
- [Chapter IX: Bonus](#chapter-ix-bonus)
- [Chapter X: Extra modules](#chapter-x-extra-modules)
- [Chapter XI: Rating flags](#chapter-xi-rating-flags)
- [Chapter XII: Conclusion of the evaluation](#chapter-xii-conclusion-of-the-evaluation)

**Attachments (referência no Intra)**

- [Subject (PDF, EN)](https://cdn.intra.42.fr/pdf/pdf/190062/en.subject.pdf)
- Escala de equipas: `https://projects.intra.42.fr/scale_teams/9244232/edit` (pode exigir sessão Intra)

---

## Chapter I: Introduction and guidelines for evaluators

### Rules of conduct

- Remain polite, courteous, respectful and constructive throughout the evaluation process. The well-being of the community depends on it.
- Identify with the student or group whose work is evaluated the possible dysfunctions in their project. Take the time to discuss and debate the problems that may have been identified.
- You must consider that there may be differences in how your peers have understood the project’s instructions and the scope of its functionalities. Always keep an open mind and grade them as honestly as possible. The pedagogy is only effective if the peer evaluation is done seriously.

### Grading guidelines

- Only grade the work that is in the Git repository of the evaluated student or group.
- Verify each step carefully and test thoroughly.
- The project must reach at least **14 module points** to pass.
- Check the **README.md** for the list of chosen modules and their justifications.
- **All team members** must be present and participate in the review.
- Double-check that the Git repository belongs to the student(s), that the project is the one expected, and that `git clone` is used in an **empty** folder.
- Check carefully that no malicious **aliases** were used to trick you into evaluating something other than the content of the official repository.
- To avoid surprises, if applicable, review together any scripts used to facilitate grading (testing or automation scripts).
- If you have not completed the assignment you are going to evaluate, you have to read the **entire subject** prior to starting the evaluation process.
- Use the available **flags** to report an empty repository, a non-functioning program, a Norm error, cheating, and so forth.

> **When a flag applies:** the evaluation process **ends** and the final grade is **0** (or **-42** in case of **cheating**). Except for cheating, students are strongly encouraged to **review together** the work that was turned in, to learn from mistakes.

---

## Chapter II: Preliminaries

*Verify team presence, roles, and project understanding before proceeding with technical evaluation.*

### II.1 Team presence

Verify that **ALL** team members (4–5 people) are present for the evaluation.

- Each **absent** member will result in a **−10** point penalty on the final grade.

| Question | Yes | No |
| --- | --- | --- |
| Are all team members present? | | |

If not all members are present, note the number of absent members and apply the appropriate penalty (−10 points per absent member).

### II.2 Individual contributions

Ask **each** team member individually to explain:

- Their role in the project (PO, PM, Tech Lead, Developer).
- Their specific contributions and what they worked on.
- At least one feature or module they **personally** implemented.

| Question | Yes | No |
| --- | --- | --- |
| Can each team member clearly explain their role and contributions? | | |

If any team member cannot explain their role or contributions, this indicates a problem with team collaboration and individual participation.

### II.3 README verification

Verify the **README.md** contains **all** required sections:

- Project name and description.
- Team members with assigned roles (PO, PM, Tech Lead, Developers).
- Project management approach (how work was organized).
- Technologies used with justifications.
- Database schema.
- List of features and who implemented them.
- Chosen modules with justifications and point calculation.
- Individual contributions of each member.

| Question | Yes | No |
| --- | --- | --- |
| Is the README.md complete with all required sections? | | |

> A missing or incomplete README will **significantly** impact the evaluation.

### II.4 Project coherence

Ask at least **two** different team members to explain:

- The project concept and what it does.
- The main technologies used and why.
- How the team coordinated the work.

| Question | Yes | No |
| --- | --- | --- |
| Can different team members explain the project coherently? | | |

This verifies that all team members understand the project as a whole, not just their individual parts.

### II.5 Git history

Verify team collaboration in Git:

- Repository shows commits from **all** team members.
- Commit messages are clear and meaningful.
- Work is **distributed** among team members.

Ask a team member to show the **commit history**.

| Question | Yes | No |
| --- | --- | --- |
| Does the Git history show proper team collaboration? | | |

The Git history should reflect **genuine** teamwork, not just one person committing everyone’s work.

---

## Chapter III: General requirements

*Verify the mandatory technical requirements are met.*

### Architecture components

Does the project have **all three** required components: **frontend**, **backend**, and **database**?

- Ask different team members to briefly explain each component.
- All three must be **present and functional** for the project to be considered complete.

| Question | Yes | No |
| --- | --- | --- |
| Do frontend, backend, and database all exist and work? | | |

### Deployment

Can the entire application be deployed with a **containerization** solution (Docker, Podman, etc.) using a **single command**?

- Ask a team member to **demonstrate** the deployment.
- The deployment should be straightforward and work **without** manual intervention.
- Verify that all services start correctly and the application is accessible.

| Question | Yes | No |
| --- | --- | --- |
| Single-command containerized deployment? | | |

### Browser compatibility

Does the application run on the **latest stable Google Chrome** without **errors** or **warnings** in the console?

- Open Chrome DevTools and verify the console.
- There should be no errors or warnings visible. Minor warnings from third-party libraries may be acceptable if **explained**.

| Question | Yes | No |
| --- | --- | --- |
| Chrome: no console errors/warnings (or explained)? | | |

### Privacy Policy and Terms of Service

Are **both** Privacy Policy and Terms of Service **accessible** and do they contain **relevant** content?

These pages must:

- Be easily accessible from the application (e.g. footer links).
- Contain relevant and appropriate content for the project.
- **Not** be placeholder or empty pages.

| Question | Yes | No |
| --- | --- | --- |
| Are Privacy Policy and ToS present, accessible, and substantive? | | |

> Missing or inadequate Privacy Policy / Terms of Service pages can result in **project rejection** (rubric wording).

---

## Chapter IV: Technical requirements

*Verify the technical implementation meets the mandatory requirements.*

### Frontend responsiveness

Is the frontend **clear**, **responsive**, and **usable** across different devices?

- Test on at least **two** different screen sizes (e.g. desktop and mobile/tablet).
- The interface should adapt to different screen sizes and remain usable.

| Question | Yes | No |
| --- | --- | --- |
| Is the UI responsive and usable on multiple form factors? | | |

### Styling solution

Is a **CSS framework** or **styling solution** used?  
Examples: Tailwind CSS, Bootstrap, Material-UI, Styled Components, etc.

- Ask a team member to show examples of its usage in the code.
- **Plain CSS alone** is not sufficient.

| Question | Yes | No |
| --- | --- | --- |
| Is a modern CSS framework or styling solution used? | | |

### Environment variables

Are credentials **properly secured**?

- `.env` file exists and is in `.gitignore`.
- `.env.example` file is **provided**.
- **No** sensitive credentials in the repository.

| Question | Yes | No |
| --- | --- | --- |
| .env, .gitignore, .env.example, no secrets in repo? | | |

> Any credentials, API keys, or sensitive information found in the repository **outside** of safe practice can result in **immediate project failure** (rubric wording).

### Database design

Does the database have a **clear schema** with **well-defined relations**?

- Ask a team member to show and explain the database schema (from README or directly).
- The database should be properly structured with clear relationships between tables/collections.

| Question | Yes | No |
| --- | --- | --- |
| Clear schema and relations? | | |

### Authentication security

Does the user management system provide **secure authentication** with:

- **Email and password** signup / login.
- **Properly hashed and salted** passwords.

Ask the team to explain their password security implementation. Passwords must **never** be stored in plain text. The team should be able to explain their hashing / salting approach.

| Question | Yes | No |
| --- | --- | --- |
| Secure signup/login, hashing and salting explained? | | |

### Form validation

Are **all** forms and user inputs validated in **both** the **frontend** and **backend**?

- Test with invalid inputs (empty fields, wrong formats, SQL injection attempts, XSS attempts, etc.).
- Both **client-side** and **server-side** validation must be present. **Server-side** validation is critical for security.

| Question | Yes | No |
| --- | --- | --- |
| Frontend and backend validation on user inputs? | | |

### Secure connections

Is **HTTPS** used for all backend / API connections?

- Verify the connection is secure (e.g. browser address bar). All communication between frontend and backend must be **encrypted** using HTTPS.

| Question | Yes | No |
| --- | --- | --- |
| HTTPS for backend connections? | | |

---

## Chapter V: Modules verification

*Verify the chosen modules are properly implemented and the required **minimum 14 points** (from working modules) is met.*

### V.1 Module points

Review the README **modules** section:

- List all **claimed** modules (Major = 2 pts, Minor = 1 pt).
- Calculate the **total** points.

| Question | Yes | No |
| --- | --- | --- |
| Does the project *claim* at least 14 points from modules? | | |

The team must have selected modules totaling at least 14 points. This is checked in the README **before** testing the actual implementation.

### V.2 Major modules

For **each** **Major** module (2 points) claimed:

- Ask the team to **demonstrate** it.
- Verify it is **fully** implemented and functional.
- Check it meets **Major** module complexity requirements.
- Confirm it adds real value to the project.
- Verify module **dependencies** are met (e.g. gaming modules require a game).

| Question | Yes | No |
| --- | --- | --- |
| Are **all** claimed **Major** modules fully implemented and functional? | | |

> **Only count working modules.** Non-functional or incomplete modules = **0** points.  
> **Each** major module is verified **individually**. A module that does not work or does not meet the **subject PDF** = **0** points.

### V.3 Minor modules

For **each** **Minor** module (1 point) claimed:

- Ask the team to **demonstrate** it.
- Verify it is **fully** implemented and functional.
- Check it adds meaningful value.
- Verify module **dependencies** are met.

| Question | Yes | No |
| --- | --- | --- |
| Are **all** claimed **Minor** modules fully implemented and functional? | | |

> **Only count working modules.** Non-functional or incomplete = **0** points. **Each** minor module verified **individually** against the **subject PDF**.

### V.4 Modules of choice

If custom “**Modules of choice**” are claimed, verify in the README **justification** explaining:

- **Why** they chose this module.
- **What** technical challenges it addresses.
- **How** it adds value.
- **Why** it deserves Major/Minor status.
- That it is **not** a shortcut: must show **technical complexity** and be **relevant** to the project.

| Question | Yes | No |
| --- | --- | --- |
| Are custom modules properly justified and substantially implemented? | | |

> Trivial features or shortcuts should **not** be accepted as module-equivalent.

---

## Chapter VI: Code quality

*Assess overall code quality, organization, and team understanding.*

### Code structure

Is the code reasonably **well-organized** and **readable**?

- Clear file / folder structure.
- Code is understandable; no **major** quality red flags.
- **Consistent** coding style.
- Review some code files to assess organization. It does not need to be perfect, but should be **maintainable**. Major code quality issues may count against the project.

| Question | Yes | No |
| --- | --- | --- |
| Is the code organized and maintainable? | | |

### Technical decisions

Can the team **explain** their technical choices?

Ask about: tech stack, application structure, challenges and solutions, trade-offs.

| Question | Yes | No |
| --- | --- | --- |
| Does the team justify decisions and show understanding? | | |

### Teamwork evidence

Is there evidence of **effective** teamwork?

- All members contributed (Git history).
- Members can **explain each other’s** work.
- Work appears **coordinated** and integrated; README shows distribution.
- **Not** a single person doing all the work.

| Question | Yes | No |
| --- | --- | --- |
| Does the project show meaningful collaboration? | | |

> This is a **group** project. All members must have contributed **meaningfully**.

---

## Chapter VII: Functionality

*Test overall functionality and stability.*

### Stability and functionality

Is the application **functional** and reasonably **stable**?

- No **critical** bugs or crashes during demonstration.
- **Main** features work as expected.
- Basic error handling; acceptable UX.
- **Multi-user** support works (several users can use the app simultaneously — test as required).

| Question | Yes | No |
| --- | --- | --- |
| Stable demo, no critical failures, multi-user works? | | |

> **Minor** bugs may be acceptable; **critical** failures are not. The app should be stable enough for a demonstration.

### Overall quality

Does the project demonstrate **effort** and **learning**?

- Understanding of web development concepts.
- Goes **beyond** minimal requirements where expected.
- Team learned new technologies; creativity / solid execution.

| Question | Yes | No |
| --- | --- | --- |
| Does the work reflect real effort and learning? | | |

> The project is about **learning** and **demonstrating** skills.

---

## Chapter VIII: Final verification

### Final module count

**Count only** modules that were **successfully demonstrated** and work properly:

- Major = **2** points each.  
- Minor = **1** point each.  
- Non-functional or incomplete = **0** points.

| Question | Yes | No |
| --- | --- | --- |
| Does the total of **validated** modules reach **at least 14** points? | | |

> Be **fair** but **strict**: only count modules that **work** and meet the **subject PDF**. If the total of validated module points is **< 14**, the project **fails** this requirement.

### Project success

Overall assessment: mandatory part complete and functional? all members meaningful contributors? team can explain work? README complete? **Would you consider this a successful group project?**

| Question | Yes | No |
| --- | --- | --- |
| Final: meets standards for a successful project? | | |

This is the **final** integrative check against the standard expected for the assignment.

---

## Chapter IX: Bonus

> Evaluate the **bonus** part **if, and only if,** the **mandatory** part is **entirely** and **perfectly** done **and** the app **handles** unexpected or bad usage appropriately. If mandatory requirements were **not** all passed in defense, **ignore bonus entirely**.

Bonus is for modules **beyond** the required 14 points: each **additional** **validated** module adds bonus points in line with the scale:

- **Major** module: **+2** bonus points (each)
- **Minor** module: **+1** bonus point (each)

*(Exact phrasing on the Intra form may add caps; align with the official form when recording scores.)*

---

## Chapter X: Extra modules

You must verify any **extra** modules **beyond** the 14 **required** points. For each extra module:

- Verify it is **fully functional** and matches **subject PDF** requirements.
- Check it **adds value** and has proper **justification** in the README.
- **Count** validated extra modules: Major = 2 bonus points, Minor = 1 bonus (per rubric; **maximum bonus** e.g. **25** points — confirm on the live Intra form).

A module counts as valid when:

- It functions as intended.  
- It meets the subject PDF.  
- No **visible** errors.  
- Explanation is sufficient to understand the implementation in depth.

**Rate** bonus quality from **0** (failed) through **5** (excellent) *where the form asks for a rating*.

---

## Chapter XI: Rating flags

*Don’t forget to set the flag corresponding to the defense when submitting the evaluation on the Intra.*  
(Nomes e ícones vêm do formulário; a lista abaixo reflete o ficheiro exportado.)

- Ok  
- Empty work  
- Incomplete work  
- Outstanding project  
- Cheat (nota -42)  
- Crash  
- Forbidden function  
- Incomplete group  
- Norm / concentration issues *(campos abreviados no txt original)*  
- Can’t support / explain code  

> Em caso de repositório vazio, aplicação que não funciona, Norm, batota, etc., a avaliação **termina** e a nota é **0** (ou **-42** se batota), exceto o que a escala oficial disser para leres no momento da defesa.

---

## Chapter XII: Conclusion of the evaluation

- **Comment** on the evaluation (maximum **2048** characters, if the form still uses this limit).
- **Finish** / submit the evaluation in the Intra as instructed.

---

*Documento baseado no export `docs/regua.txt` (Escala 42 / ft_transcendence). Em caso de divergência, prevalece o enunciado e a escala publicados no* Intra*.*
