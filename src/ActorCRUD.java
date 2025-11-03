import java.sql.SQLException;
import java.util.Scanner;

public class ActorCRUD extends BasicCRUD {
	
	private boolean inputValidation(String name) {
		if (name == null || name.isBlank() || !name.matches("^[a-zA-Z0-9]+$")) {
			System.err.println("Illegal Input: Name cannot be empty, contain digits or contain special charaters.");
			return false;
		}
		return true;
	}

	public int addNewActor(String firstName, String lastName) {
		String sql = "INSERT INTO actor (first_name, last_name) VALUES (?, ?)";
		try {
			if (!inputValidation(firstName) || !inputValidation(lastName))
				return -1;
			

			return executeUpdateWithKey(sql, new Object[] { firstName.toUpperCase(), lastName.toUpperCase() });
		} catch (SQLException | IllegalArgumentException e) {
			System.err.println("Failed to insert actor - " + e.getMessage());
			return -1;
		}
	}

	public void searchAllActor() {
		String sql = "SELECT actor_id, first_name, last_name FROM actor ORDER BY last_name, first_name, actor_id";
		try {
			selectResult(sql, null, rs -> {
				boolean hasData = false;

				// Header
				System.out.printf("%-10s %-25s %-25s%n", "actor_id", "first_name", "last_name");
				System.out.println("---------------------------------------------------------------");

				// Data rows
				while (rs.next()) {
					hasData = true;
					System.out.printf("%-10d %-25s %-25s%n", rs.getInt("actor_id"), rs.getString("first_name"),
							rs.getString("last_name"));
				}

				if (!hasData)
					System.out.println("No actor data found in the database");
				System.out.println("---------------------------------------------------------------");
			});
		} catch (SQLException e) {
			System.err.println("Failed to list actors - " + e.getMessage());
		}
	}

	public void searchActorByNames(String firstName, String lastName) {
		String sql = "SELECT actor_id, first_name, last_name FROM actor where first_name ='?' and last_name ='?';";

		try {
			selectResult(sql, new Object[] {firstName,lastName}, rs -> {
				boolean hasData = false;

				// Header
				System.out.printf("%-10s %-25s %-25s%n", "actor_id", "first_name", "last_name");
				System.out.println("---------------------------------------------------------------");

				// Data rows
				while (rs.next()) {
					hasData = true;
					System.out.printf("%-10d %-25s %-25s%n", rs.getInt("actor_id"), rs.getString("first_name"),
							rs.getString("last_name"));
				}

				if (!hasData)
					System.out.println("No actor data found in the database");
				System.out.println("---------------------------------------------------------------");
			});
		} catch (SQLException e) {
			System.err.println("Failed to list actors - " + e.getMessage());
		}

	}
	
	public int removeActor(String firstName, String lastName) {
	    String querySql = "SELECT actor_id FROM actor WHERE first_name = ? AND last_name = ?";
	    String deleteSql = "DELETE FROM actor WHERE first_name = ? AND last_name = ?";

	    if (!inputValidation(firstName) || !inputValidation(lastName)) {
	        return -1;
	    }

	    try {
	        // Step 1️: Check if actor exists
	        final boolean[] found = { false };
	        selectResult(querySql, new Object[]{ firstName.toUpperCase(), lastName.toUpperCase() }, rs -> {
	            if (rs.next()) found[0] = true;
	        });

	        // Step 2️: If not found
	        if (!found[0]) {
	            System.err.println("⚠️ No actor found with name: " + firstName.toUpperCase() + " " + lastName.toUpperCase());
	            return -1;
	        }

	        Scanner scanner = new Scanner(System.in);
	        System.out.print("Are you sure you want to delete actor '" + firstName + " " + lastName + "'? (Y/N): ");
	        String confirm = scanner.nextLine().trim();

	        if (!confirm.equalsIgnoreCase("Y")) {
	            System.out.println("❎ Delete cancelled.");
	            scanner.close();
	            return 0;
	        }

	        // Step 4️: Execute deletion
	        int rowsDeleted = executeUpdate(deleteSql, new Object[]{ firstName.toUpperCase(), lastName.toUpperCase() });

	        if (rowsDeleted > 0) {
	            System.out.println("✅ Successfully deleted " + rowsDeleted + " record(s) for actor: " + firstName + " " + lastName);
	        } else {
	            System.err.println("⚠️ Error: No records were deleted. Please check again.");
	        }

	        scanner.close();
	        return rowsDeleted;

	    } catch (SQLException e) {
	        System.err.println("❌ Error: Database error: " + e.getMessage());
	        return -1;
	    }	   
	}	
}
