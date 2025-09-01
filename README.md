**SMB Shared Folder Audit**

A Python-based project that monitors a shared folder and logs changes in real-time, simulating basic file access auditing.

**What It Does**

\-Monitors a specified folder for new or removed files.

\-Logs added and removed files with timestamps.

\-Outputs alerts in the console.

\-No VMs, complex setups, or root access required—just Python.


**File:**

**Purpose:**
```Folder_audit.py```	Monitors the folder and logs changes.

**How to Run**

1.Open the terminal.

2.Navigate to the folder containing ```Folder_audit.py.```

3.Run the script:


```python Folder_audit.py```


4.The console will display logs whenever a file is added or removed from the monitored folder.

**Example Output**

```[INFO] Monitoring folder: C:\Users\laiba\OneDrive\Desktop\smb-shared-folder```

```[ADDED] file1.txt```

```[REMOVED] file2.txt```


**Skills Demonstrated**

1)Python programming and scripting

2)Folder monitoring using os and time modules

3)Logging and simple alerting

4)Basic file system auditing concepts
