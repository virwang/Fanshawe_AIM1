
/**
 * Write a description of class FirstJavaFXExample here.
 *
 * @author (your name)
 * @version (a version number or a date)
 */

import javafx.application.*;
import javafx.scene.*;
import javafx.stage.*;
import javafx.scene.layout.FlowPane;
import javafx.scene.control.*;

public class FirstJavaFXExample extends Application
{
    public void init(){
        System.out.println("the starter method");
    }
    
    public void start(Stage myStage){
        System.out.println("Inside the start method");
        
        myStage.setTitle("JFX Example 01");
        
        FlowPane flow = new FlowPane();
        
        Scene myScene = new Scene(flow,500,500);
        
        //add label
        Label label = new Label("Here is an example of a label object");
        
        flow.getChildren().add(label);
        myStage.setScene(myScene);
        
        myStage.show();
    }
    
    public void stop(){
        System.out.println("Inside the stop method");
    }
    
    public static void main(String[] args){
        launch(args);
    }
}