# Barbie
# README

Firstly, we set up our EC2 instance so we can copy the public IP address and connect to our Ubuntu server.

```bash
ssh -i ~/.ssh/your_key_name.pem ubuntu@IP_ADDRESS
```

Next, we check if Ubuntu has any available package updates:

```bash
sudo apt update
```

We then check the installed Python version:

```bash
python3 --version
```

Next, we go to GitHub and get the SSH details for our repository. We make sure the public SSH key has been configured so that the EC2 server can access the GitHub repository.

```bash
git clone git@github.com:USERNAME/REPOSITORY.git
```

Once the repository has been cloned, we can use `ls` to see the repository folder:

```bash
ls
```

In this instance, the repository is called `Barbie`, so we enter the repository:

```bash
cd Barbie/
```

We can then install the Python virtual environment package if it is not already installed:

```bash
sudo apt install python3-venv -y
```

Next, we create a virtual environment:

```bash
python3 -m venv .venv
```

We activate the virtual environment:

```bash
source .venv/bin/activate
```

We can now install the required libraries, including Flask and Pandas:

```bash
pip install Flask pandas
```

We then run the Flask application:

```bash
python -m basic_app
```

To allow the Flask application to be accessed from outside the EC2 server, we use Nano to edit the Python file:

```bash
nano basic_app.py
```

We change:

```python
app.run(debug=True)
```

to:

```python
app.run(host="0.0.0.0", debug=True)
```

We save the file using **Ctrl + O**, press **Enter**, and then exit Nano using **Ctrl + X**.

We then run the application again:

```bash
python -m basic_app
```

We also need to allow port `5000` through the EC2 Security Group. In AWS, we go to the EC2 instance's Security Group, edit the inbound rules, and add a Custom TCP rule for port `5000`. We can set the source to **My IP** so that only our current IP address can access the application.

Finally, we can access the Flask application through a web browser using the EC2 public IP address:

```text
http://IP_ADDRESS:5000
```

To access the first record from our Barbie movie dataset, we use:

```text
http://IP_ADDRESS:5000/movies/1
```

<img width="1479" height="343" alt="Screenshot 2026-08-14 at 00 56 48" src="https://github.com/user-attachments/assets/4475c9b9-5861-4593-a506-b6f09ef12c43" />


This returns the first movie record from the dataset in JSON format.
