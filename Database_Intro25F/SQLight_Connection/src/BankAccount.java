
public class BankAccount {
	private String ownerName;
	private double balance;

	public BankAccount(String ownerName, double balance) {
		super();
		this.ownerName = ownerName;
		this.balance = balance;
	}

	public String getOwnerName() {
		return ownerName;
	}

	public void setOwnerName(String ownerName) {
		if (ownerName == null || ownerName.isBlank() || ownerName.matches(".*\\\\d.*")) {
			throw new IllegalArgumentException("ownerName should only be String and not allow null");
		}
		this.ownerName = ownerName;
	}

	public double getBalance() {
		return balance;
	}

	public void setBalance(double balance) {
		if (balance < 0) {
			throw new IllegalArgumentException("Balance does not allow negative number");
		}

		this.balance = balance;
	}

}
