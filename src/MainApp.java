import java.util.Scanner;

public class MainApp {
	public static ActorCRUD actorCRUD = new ActorCRUD();	
	
	public static void main(String[] args) {
		actorCRUD = new ActorCRUD();
		Scanner scanner = new Scanner(System.in);
		System.out.println("Welcome to INFO-6120-(01)-25F Introduction to Databases Project01");
		System.out.println("==========================================");

		// Main program loop
		while (true) {
			String infoString = "\n===== Menu: =====\n" + "ADD - Add a new actor\n" + "REMOVE - Remove an actor\n"
					+ "LIST - List all actors\n" + "EXIT - Exit the program\n" + "\n========================\n"
					+ "Please Enter Option [ADD, REMOVE, LIST, EXIT]: ";

			System.out.println(infoString);
			String action = scanner.nextLine().trim().toUpperCase();

			switch (action) {
			case "ADD":
				System.out.println("\n=== START ADDING NEW ACTOR ===\n");
				System.out.println("Please Enter Actors' First Name: ");
				String firstName = scanner.nextLine().trim();

				System.out.println("Please Enter Actors' Last Name: ");
				String lastName = scanner.nextLine().trim();

				int rowChanged= actorCRUD.addNewActor(firstName, lastName);
				if(rowChanged ==-1) {
					System.err.println("ERROR: FAIL to ADD ACTOR");
				}

				System.out.println("FINISH ADDING NEW ACTOR.\n Return to the Menu....");
				break;

			case "REMOVE":
				System.out.println("\n=== START REMOVEING ACTOR ===\n");
				System.out.println("Please Enter Actors' First Name: ");
				String firstNameRemove = scanner.nextLine().trim();

				System.out.println("Please Enter Actors' Last Name: ");
				String lastNameRemove = scanner.nextLine().trim();
				
				actorCRUD.removeActor(firstNameRemove,lastNameRemove);
				
				System.out.println("FINISH REMOVEING actor.\n Return to the Menu.... ");
				break;

			case "LIST":
				System.out.println("\n=== START LISTING ALL ACTORS ===");
				actorCRUD.searchAllActor();

				System.out.println("\n=== END of LISTING ALL ACTORS ===");
				break;

			case "EXIT":
				scanner.close();
				System.out.println("Exiting program. Goodbye!");				
				return;

			default:
				System.err.println("ERROR: Invalid input. Please enter ADD, REMOVE, LIST, or EXIT.");
				break;
			}

		}	
		
	}

}
