include!(concat!(env!("OUT_DIR"), "/gen.rs"));

fn main() {
    labmark();
    let x = 5;
    if x == x {
        println!("same");
    }
}
