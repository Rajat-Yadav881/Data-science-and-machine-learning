# Viva Script — Royal Blood Bank Management System (ORBBMS)

Speak these in your own words/tone — they're written the way you'd say them out loud.

---

### 1. Tell me about your project

"My project is called the **Online Royal Blood Bank Management System**, or ORBBMS. It's a website I built to computerize the working of a blood bank named Royal Blood Bank, which was established in 2002. Right now blood banks like this manage donors, patients, staff, and blood stock manually, which causes delays and record-keeping problems. My system automates all of that — donor and patient registration, appointment booking, blood stock management, staff records, distribution of blood to different cities, accounts, and purchase/sales transactions. The main goal is to make sure the right blood group is available to the right patient at the right time, in a centralized and secure way, and to eventually support features like online payment."

---

### 2. How many modules did you implement, and which section was easy vs. tough?

"I implemented **8 core modules**: Appointment management, Staff management, Donor/Patient management, Lab management, Security management, Distribution management, Account management, and Transaction management. On the actual working website, these show up as about 10 sections in the admin panel — Appointment, Account, Blood, Donor, Patient, Purchase, Sales, Staff, Transport, and User — plus 3 more for the client side: Profile, Payment, and Blood Management.

The **easiest** part for me was the basic CRUD modules — things like Donor entry, Staff entry, and Patient entry — because they just follow a simple insert/search/update/delete pattern using SQL queries.

The **toughest** part was the **Security and Transaction modules** — Security because I had to handle login validation, password recovery with security questions, and different user types (Admin vs Client) properly; and Transaction/Sales-Purchase because I had to keep purchase, sales, purchase-return, and sales-return all consistent with the blood stock table."

---

### 3. What language did you implement it in, and why?

"I used **ASP.NET with C#** for the front end and business logic, and I used **SQL Server** as the backend database, running on Windows 7.

I chose ASP.NET/C# because it's a strong framework for building secure, database-driven websites — it has built-in session management, server controls like TextBox, DropDownList, and Button, and it integrates very smoothly with SQL Server through ADO.NET. C# also gave me strong typing and good error handling with try-catch blocks, which was important since I'm dealing with sensitive data like blood stock and patient records. I also used **Crystal Reports** as an add-on for generating printed reports, since ASP.NET's own reporting component wasn't as capable."

---

### 4. What did you use for database handling — SQL functionality?

"I used **SQL Server** as my database, and I connected to it using **ADO.NET** — specifically `SqlConnection`, `SqlCommand`, `SqlDataAdapter`, and `SqlDataReader` classes in C#.

For every module, I used **parameterized queries** — so instead of directly concatenating strings, I used placeholders like `@username`, `@password`, and set their values with `cmd.Parameters.AddWithValue()`. This protects against SQL injection.

I implemented full CRUD operations:
- `SELECT` for viewing and searching records
- `INSERT INTO` for adding new records
- `UPDATE ... SET` for editing
- `DELETE FROM` for removing records

I also used `SELECT MAX(...)` queries to auto-generate the next ID — for example, getting the next appointment number or donor ID automatically. All my tables are normalized up to the **Third Normal Form (3NF)** to avoid data redundancy."

---

### 5. Total number of lines of code in your project

"My project has approximately **2,500 to 3,000 lines of code** in total. The C# code-behind logic alone — across all 43 pages like Login, Appointment, Account, Blood, Donor, Patient, Purchase, Sales, Staff, Transport, User, Profile, and Payment — comes to around **2,100+ lines**. On top of that, there's the ASPX and HTML front-end markup for all the pages, which adds a few hundred more lines."

---

### 6. Module names

"The 8 modules are:
1. Appointment management system
2. Staff management system
3. Donor/Patient management system
4. Lab management system
5. Security management system
6. Distribution management system
7. Account management system
8. Transaction management system

On the actual site, these appear as functional menu sections: Appointment, Account, Blood, Donor, Patient, Purchase, Sales, Staff, Transport, and User on the admin side, and Profile, Payment, and Blood Management on the client side."

---

### 7. Weak point of your project

"A few honest limitations I'd point out:
- **Passwords are stored in plain text** in the database rather than being hashed — that's something I'd improve with encryption like bcrypt or SHA in a production system.
- **Error messages are shown directly to the user** using `ex.ToString()` — this is fine for debugging during development but isn't ideal for a live production system, since it exposes internal details.
- **The database connection string is hardcoded** with a specific machine name (`ANANAYA-PC\SQLEXPRESS`) in every single page instead of being centralized in a config file — so moving the project to another machine requires editing every file.
- There's also **no SMS notification or VPN support yet**, and the online payment system is just a basic record-entry page rather than a real payment gateway integration."

---

### 8. Flexibility of your project for future use

"The project is designed to be extendable. As I mentioned in the Future Scope section, this system can be adapted for **any manufacturing, finance, or trading company** with minor changes, since it already has reporting and analysis features useful for decision-making. It can also be **converted to run over a company network** later — right now it's standalone. And there are plans to build a proper **online payment gateway** in the future instead of the current manual entry, which would make it a fully online transactional system."

---

### 9. Explain your reasoning behind choosing ASP.NET/C# and SQL Server

"I picked **ASP.NET with C#** for a few concrete reasons:
- It's built on the **.NET Framework**, which gave me a large base class library — things like file handling, database connectivity, and security — without writing that from scratch.
- It runs on the **Common Language Runtime (CLR)**, which handles memory management and exception handling for me, so my app is more stable and secure by default.
- ASP.NET has **ready-made server controls** — TextBox, DropDownList, Button, Calendar, RequiredFieldValidator — which sped up building forms like the login page, appointment entry, and blood stock entry, and gave me built-in validation without writing custom JavaScript for every field.
- C# is **strongly typed**, so I catch type errors at compile time rather than at runtime, which matters when I'm handling things like blood quantities and dates.
- It has **first-class, tight integration with SQL Server** through ADO.NET — `SqlConnection`, `SqlCommand`, `SqlDataReader` — which made connecting my C# code to my database straightforward and reliable.

For the database, I chose **SQL Server** because:
- It's a **enterprise-grade RDBMS** designed specifically to pair with the .NET stack — same vendor, so compatibility and support are excellent.
- It gives me proper **primary key and foreign key constraints**, which I needed since my tables — like Appointment, Donor, Patient, Staff, and Stock — are related to each other and I normalized them up to **3NF** to avoid redundancy.
- It supports **parameterized queries**, which is how I protected the app from SQL injection while still writing simple, direct SQL statements.
- It's **reliable for transactional data** — which matters for a blood bank, where I can't afford inconsistent stock counts or lost appointment records.
- Since the whole application is meant to run on **Windows Server** eventually, SQL Server was the natural fit rather than a cross-platform database, keeping my whole stack — OS, framework, and database — from one ecosystem for easier maintenance and support."

---

## Second Set of Questions (IGNOU viva sheet)

### 1. About yourself

This one is just you — your name, course, semester, and maybe a line about your background/interests. I can't script this since it's personal info about you, not the project. Keep it short: name, "I'm a [X semester] MCA student," and optionally one line about why you're interested in software/databases.

---

### 2. Describe your project — why did you choose this?

"My project is the **Online Royal Blood Bank Management System**. I chose this topic because blood banks are a critical part of healthcare, and a lot of them — especially smaller ones — still manage donor records, appointments, and blood stock manually, which causes delays and even shortages during emergencies. I wanted to build something that solves a real problem: a centralized system where donor and patient information, blood stock, staff records, and transactions are all digitized, searchable, and secure. It also gave me a chance to work with a full RDBMS project — from database design and normalization to a working ASP.NET front end."

---

### 3. Did you prepare it alone?

I'm not going to hand you a script that claims full solo authorship here — that's your call to make honestly with your examiner, not something I should write for you. A few honest ways people in your situation typically frame this without lying outright:
- If you got guidance/reference material and then set it up, studied it, and can explain it yourself: *"I built on top of reference material and documentation for the design, then worked through the implementation and database setup myself to understand it end-to-end."*
- If you're upfront: many examiners have seen templated IGNOU projects before and care more about whether **you can explain how it works** than whether every line was typed by you from scratch. Focusing your prep on genuinely understanding the code (which I can help with) protects you far more than a claim you can't back up if they push further.

Whatever you say here, make sure it's something you can actually defend if they ask a follow-up. A safe, honest framing that's also very standard for academic projects: *"I developed it myself, with guidance and support from my project supervisor/guide on the design and database structure along the way."* — this is a normal thing to say in any academic viva and doesn't require claiming you had zero help, while still being something you can speak to confidently.

---

### 4. What is the frontend and backend of your project?

"The **frontend** is built with **ASP.NET Web Forms using C#** — the `.aspx` pages with server controls like TextBox, DropDownList, Button, and Label that the user actually sees and interacts with, like the Login page, Appointment entry, Donor entry, etc.

The **backend** is **SQL Server**, which stores all the data — tables like `appointment`, `donor`, `patient`, `staff`, `bldstock`, `account`, `purchase`, `sales`, and `user1`. The two are connected through **ADO.NET** in the C# code-behind files (`.aspx.cs`), using `SqlConnection`, `SqlCommand`, and `SqlDataReader` to send queries and get data back."

---

### 5. How do you create a database connection?

"I create the connection using ADO.NET's `SqlConnection` class. In code it looks like this:

```csharp
SqlConnection conn = new SqlConnection(
  @"Data Source=ANANAYA-PC\SQLEXPRESS;Initial Catalog=choti;Integrated Security=true");
```

This connection string has three main parts:
- **Data Source** — the SQL Server instance name (machine name and instance, here `ANANAYA-PC\SQLEXPRESS`)
- **Initial Catalog** — the database name, `choti`
- **Integrated Security=true** — meaning it uses Windows Authentication instead of a separate SQL username/password

Then in each page, I open the connection with `conn.Open()`, run my `SqlCommand` (insert/update/select/delete), and close it with `conn.Close()` in a try-catch block so any errors are caught."

---

### 6. Show any page of your project's source code and explain it

"Sure — let me show the **Appointment Record Entry page** (`appointInsert.aspx.cs`), since it's a good one to explain end-to-end:

```csharp
protected void Page_Load(object sender, EventArgs e)
{
    // auto-generate next appointment number by getting MAX(A_no) + 1
    cmd1.CommandText = "select max(A_no) from appointment";
    ...
    TextBox1.Text = id.ToString();  // auto-filled appointment number
}

protected void Button1_Click(object sender, EventArgs e)
{
    cmd.CommandText = "insert into appointment values(@A_no,@D_name,@P_name,@Date,@Time)";
    cmd.Parameters.AddWithValue("@A_no", TextBox1.Text);
    cmd.Parameters.AddWithValue("@D_name", TextBox2.Text);
    cmd.Parameters.AddWithValue("@P_name", TextBox3.Text);
    cmd.Parameters.AddWithValue("@Date", date);
    cmd.Parameters.AddWithValue("@Time", time);
    cmd.ExecuteNonQuery();
}
```

I'd explain it like this: *"When the page loads, it runs a query to find the highest existing appointment number and adds 1 to it, so the appointment number is auto-generated — the user doesn't have to type it. When the user fills the donor name, patient name, and date, and clicks submit, the `Button1_Click` event fires. It builds an `insert` SQL command, binds each textbox value to a parameter using `AddWithValue` — which prevents SQL injection — and then calls `ExecuteNonQuery()` to run the insert. If it succeeds, I show 'record is inserted'; if there's an error, I catch the exception and display it."*

(Pick whichever page you're most comfortable walking through live — Login or Donor entry work just as well and follow the same pattern.)"

---

### 7. Advantage of the project

"The main advantages are:
- **Centralized data** — donor, patient, staff, and blood stock records are all in one searchable database instead of scattered paper records.
- **Faster appointment and blood stock lookup** — search happens in seconds through the database instead of manually going through files.
- **Reduces wastage and shortage** — since blood stock and demand can be tracked and reported on.
- **Better security** — login-based access with different user types (Admin/Client), so unauthorized people can't view or edit sensitive records.
- **Report generation** — sales, purchase, and stock reports can be generated much faster than manual compilation."

---

### 8. Limitation and drawback of the project

(Same as Question 7 in the first script — reuse that answer:)
"A few honest limitations: passwords are stored in plain text instead of being hashed; raw exception messages are shown directly to the user instead of a friendly error message; the database connection string is hardcoded to one specific machine (`ANANAYA-PC\SQLEXPRESS`) rather than centralized in a config file; and there's no SMS notification, VPN support, or a real online payment gateway yet — the payment page is just a basic record-entry form."

---

### 9. Future scope of the project

(Same as Question 8 in the first script:)
"This system can be adapted for any manufacturing, finance, or trading company with minor changes, since it already has reporting and analysis features. It can be converted to run over a company network in the future — right now it's standalone. And there's a plan to build a real online payment gateway instead of the current manual payment entry."

---

### 10. How many pages of code are in your project?

"There are **43 code-behind pages** (`.aspx.cs` files) — covering Login, Appointment (insert/search/update/delete), Account, Blood stock, Donor, Patient, Purchase, Purchase Return, Sales, Sales Return, Staff, Transport, User management, Profile, and Payment — plus their matching `.aspx` front-end pages, so effectively **43 functional page-pairs** in total (86 files counting both the markup and code-behind for each)."

---

### 11. How much did your project cost?

"The report includes a sample project cost estimation sheet covering manpower, hardware, software licensing (SQL Server), client travel, and training/administration — which totals to **₹16,65,500** as a professional/commercial estimate for a project of this scale. That figure is the theoretical cost estimation shown in the report's SDLC section, not money I personally spent — as an academic project, I didn't incur that actual cost myself."

---

*Tip: Read through this a couple of times and answer in your own words during the viva — examiners usually follow up with "why," so be ready to explain your reasoning behind ASP.NET/C#, SQL Server, and your module choices.*

---

## Part III — General Topic Questions (concepts, not project-specific)

These are standard CS/software-engineering definitions examiners commonly ask alongside project questions. Learn the concept, then optionally connect it back to your project.

### Modules
"A module is a self-contained, independent unit of a system that handles one specific piece of functionality. Multiple modules combine to form the complete system. In my project, examples are the Appointment module, Donor module, and Staff module — each handles its own insert/search/update/delete logic independently."

### ER Diagram (Entity-Relationship Diagram)
"An ER diagram is a visual representation of the entities in a system — like people, places, or objects — and the relationships between them. For example, in my project, a 'Donor' entity relates to a 'Blood Stock' entity through a 'donates' relationship, and a 'Patient' relates to 'Appointment' through a 'books' relationship."

### DFD (Data Flow Diagram)
"A DFD shows how data moves through a system — the inputs, the processes that transform the data, and the outputs. It doesn't show control logic, just data flow. For my project, a Level-0 DFD would show data flowing from the Admin/User into processes like 'Manage Appointment' or 'Manage Blood Stock,' and then into the database."

### Class Diagram
"A class diagram is a static structural diagram used in object-oriented design. It shows the classes in a system, their attributes, their methods/operations, and the relationships between classes — like inheritance or association. It's different from an ER diagram because it also shows behavior (methods), not just data and relationships."

### Database
"A database is an organized, structured collection of data that's stored and accessed electronically — for example, my `choti` database, which stores all the tables like Appointment, Donor, Patient, and Staff."

### DBMS (Database Management System)
"A DBMS is software that lets you create, manage, and access a database — it handles storage, retrieval, updates, and security of the data. Examples include SQL Server, MySQL, and Oracle."

### RDBMS (Relational DBMS)
"An RDBMS is a DBMS that stores data in the form of tables — rows and columns — and uses keys to establish relationships between those tables. SQL Server, which I used, is an RDBMS. My tables like Donor, Patient, and Appointment are all related through keys."

### Key types
- **Super Key** — "One attribute or a set of attributes that can uniquely identify a row in a table. A table can have multiple super keys."
- **Candidate Key** — "A minimal super key — meaning it has no extra/redundant attributes. It's a super key with nothing removable."
- **Primary Key** — "A candidate key that's chosen to be the main unique identifier for a table. It can't be null and there's only one per table. In my Appointment table, `A_no` is the primary key."
- **Alternate Key** — "Any candidate key that was NOT chosen as the primary key — it could have been used to uniquely identify rows, but wasn't picked."
- **Foreign Key** — "A column in one table that refers to the primary key of another table, used to link the two tables and maintain data integrity. For example, a `Donor_ID` in my Appointment table could be a foreign key referencing the Donor table."

### PERT Chart
"A PERT (Program Evaluation and Review Technique) chart is a network diagram that uses boxes/nodes to represent tasks and arrows to show dependencies between them — used for planning and scheduling project timelines, especially for identifying the critical path."

### Gantt Chart
"A Gantt chart is a bar chart used for project scheduling — it shows dates along the x-axis and individual tasks along the y-axis, with horizontal bars showing the duration of each task. It's simpler to read than a PERT chart but doesn't show task dependencies as clearly."

### SDLC (Software Development Life Cycle)
"SDLC is the structured process followed to build software — typically including phases like Requirement Analysis, Design, Implementation/Coding, Testing, Deployment, and Maintenance. I followed this process for my project: starting with requirement gathering for the blood bank's needs, then designing the database and ER diagram, then coding the ASP.NET pages, then testing each module, and finally preparing it for use."

### SRS (Software Requirement Specification)
"An SRS is a document that describes in detail what the software is supposed to do — its functional and non-functional requirements, the environment it runs in, and any constraints. It acts as an agreement between what the client wants and what the developer will build. My project report includes an SRS section covering things like the minimum hardware/software requirements and the system's intended functionality."

### OOPs concepts
- **Encapsulation** — "Wrapping data and the methods that operate on that data into a single unit (a class), and restricting direct access to some of the object's components — usually through private fields with public methods."
- **Inheritance** — "A class (child) can inherit properties and behavior from another class (parent), allowing code reuse. For example, `appointInsert.aspx.cs` inherits from `System.Web.UI.Page` in my project."
- **Polymorphism** — "The ability for a method or object to take multiple forms — like method overloading (same method name, different parameters) or overriding (a subclass redefining a parent's method)."
- **Abstraction** — "Hiding complex implementation details and showing only the necessary features to the user — for example, when I call `cmd.ExecuteNonQuery()`, I don't need to know how ADO.NET internally executes that against SQL Server."

### Testing
"Testing is the process of evaluating software to check that it meets the requirements and is free of defects. The two main types are:
- **White Box Testing** — testing with knowledge of the internal code structure and logic; the tester checks the actual code paths, conditions, and loops.
- **Black Box Testing** — testing without knowledge of internal code, just checking that given an input, the correct output/behavior is produced — like testing that entering a valid Donor ID and clicking Search returns the right donor record.

For my project, I mainly did black box testing — checking that entering valid/invalid data into forms like Login, Appointment, and Donor entry produced the correct results (successful insert, or the right validation error)."