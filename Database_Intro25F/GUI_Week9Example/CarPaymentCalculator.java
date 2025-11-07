import javafx.application.*;
import javafx.stage.*;
import javafx.scene.layout.*;
import javafx.scene.*;
import javafx.scene.control.Label;
import javafx.scene.control.*;
import javafx.geometry.Pos;

/**
 * Write a description of class CarPayment here.
 *
 * @author (your name)
 * @version (a version number or a date)
 */
public class CarPaymentCalculator extends Application
{
    public void start(Stage stage)
    {
        stage.setTitle("CarPaymentCalculator");
        GridPane grid = new GridPane();
        Scene scenes = new Scene(grid, 500,500);
        
        stage.setScene(scenes);
        
        stage.show();
        
        grid.setAlignment(Pos.CENTER);
        
        //Label
        Label input = new Label("Enter amount to borrow");
        Label iMonthly = new Label("Monthly Payment");
        Label iTotal = new Label("Total payment");
        
        //Field
        TextField inputAmt = new TextField("2000");
        TextField imonthlyAmt = new TextField();
        TextField totalAmt = new TextField();
        
        //Radio
        RadioButton rbOne = new RadioButton("1 year at 5.04%");
        RadioButton rbTwo = new RadioButton("2 years at 5.44%");
        RadioButton rbThree = new RadioButton("3 years at 5.78%");
        RadioButton rbFour = new RadioButton("4 years at 5.59%");
        
        //prevent mutilple choice
        ToggleGroup group = new ToggleGroup();
        rbOne.setToggleGroup(group);
        rbTwo.setToggleGroup(group);
        rbThree.setToggleGroup(group);
        rbFour.setToggleGroup(group);
        
        
        //set readonly for textfiled
        imonthlyAmt.setEditable(false);
        totalAmt.setEditable(false);
        
        
        //col =0, row =1 向量: y,x 
        grid.add(input,0,1); 
        grid.add(inputAmt,1 ,1);
        grid.add(rbOne,1,2);
        grid.add(rbTwo,1,3);
        grid.add(rbThree,1,4);
        grid.add(rbFour,1,5);
        grid.add(iMonthly,0,5);
        grid.add(imonthlyAmt,1,5);
        grid.add(iTotal,0,0);
        grid.add(totalAmt,1,6);
        
        
        
        
        
        scenes.getStylesheets().add(getClass().getResource("week9_Exercies.css").toExternalForm());
    }

    public static void main(String[] args)
    {
        launch(args);
    }
    
}
