
public class BankAccount_Impt {
	public static BankAccount bac;
	
	public static void main(String[] args) {
		BankAccount bankAccount = new BankAccount("Cindy",200000);
		
		System.out.println(bankAccount.getOwnerName()+"; "+bankAccount.getBalance());
		
		bankAccount.setOwnerName("Kerry");
		
		System.out.println("New Owner: "+bankAccount.getOwnerName());
		
		//set <0
//		bankAccount.setBalance(-60.0);
//		
//		System.out.println("Negative Balance: "+bankAccount.getBalance());
		
		bac = new BankAccount("Marvin Lee", 1000000);
		
		System.out.println("new BankAccount: "+bac.getOwnerName()+" | "+bac.getBalance());
	}
}