"""Exercise photos (start and finish position) from free-exercise-db, public domain (github.com/yuhonas/free-exercise-db).

Each entry: library name -> (photo set id, note shown under the photos). The app bundles the photos as
assets/exercises/<id>_0.jpg and <id>_1.jpg. Only photos that really show the movement are listed; the note says
when the photo uses gym equipment in place of your backpack, jerrycan or bottles.
"""

DB = 'Wrong load in the photo: use your'
IMAGES: dict[str, tuple[str, str]] = {
    'Backpack goblet squat': ('Goblet_Squat', f'{DB} backpack held at the chest instead of the weight'),
    'Backpack pause squat': ('Goblet_Squat', f'{DB} backpack at the chest; pause 2 s at the bottom'),
    'Bodyweight squat': ('Bodyweight_Squat', ''),
    'Backpack Bulgarian split squat': ('Split_Squat_with_Dumbbells', f'{DB} backpack instead of dumbbells; back foot on a chair'),
    'Jerrycan Romanian deadlift': ('Stiff-Legged_Dumbbell_Deadlift', f'{DB} jerrycan instead of dumbbells; knees soft, hips back'),
    'Reverse lunge': ('Dumbbell_Rear_Lunge', 'Same movement without weights'),
    'Backpack reverse lunge': ('Dumbbell_Rear_Lunge', f'{DB} backpack instead of dumbbells'),
    'Walking lunge': ('Bodyweight_Walking_Lunge', ''),
    'Backpack walking lunge': ('Bodyweight_Walking_Lunge', 'Same movement with your backpack on'),
    'Glute bridge': ('Barbell_Glute_Bridge', 'Same movement without the bar'),
    'Backpack hip thrust': ('Barbell_Hip_Thrust', f'{DB} backpack on the hips and the sofa or bed edge for your back'),
    'Single-leg glute bridge': ('Single_Leg_Glute_Bridge', ''),
    'Kegel glute bridge': ('Barbell_Glute_Bridge', 'Same movement without the bar: lift the pelvic floor first, then the hips'),
    'Bridge march with kegel': ('Single_Leg_Glute_Bridge', 'Hold the bridge and lift one foot only a few cm, then switch'),
    'Calf raise on a step': ('Standing_Dumbbell_Calf_Raise', 'Do it with the balls of the feet on a step, heels hanging'),
    'Single-leg calf raise': ('Standing_Dumbbell_Calf_Raise', 'Same movement on one leg, on a step, holding a wall'),
    'Dead bug': ('Dead_Bug', ''),
    'Front plank': ('Plank', ''),
    'Incline push-up': ('Incline_Push-Up', 'Hands on a table, bed edge or wall'),
    'Push-up': ('Pushups', ''),
    'Feet-elevated push-up': ('Decline_Push-Up', 'Feet on a chair'),
    'Backpack bent-over row': ('Bent_Over_Two-Dumbbell_Row', f'{DB} backpack held by the straps'),
    'Single-arm jerrycan row': ('One-Arm_Dumbbell_Row', f'{DB} jerrycan; free hand and knee on a chair'),
    'Backpack overhead press': ('Dumbbell_Shoulder_Press', f'{DB} backpack, standing'),
    'Chair dip': ('Bench_Dips', 'Use a sturdy chair'),
    'Jerrycan biceps curl': ('Dumbbell_Bicep_Curl', f'{DB} jerrycan'),
    'Jerrycan hammer curl': ('Hammer_Curls', f'{DB} jerrycans or bottles'),
    'Backpack thruster': ('Kettlebell_Thruster', f'{DB} backpack held at the chest'),
    'Farmer carry': ('Farmers_Walk', f'{DB} jerrycans, one in each hand'),
    'Jerrycan swing': ('One-Arm_Kettlebell_Swings', f'{DB} jerrycan, both hands'),
    'Backpack good morning': ('Good_Morning', f'{DB} backpack on the upper back'),
    'Water-bottle lateral raise': ('Side_Lateral_Raise', f'{DB} 1.5 L bottles'),
    'Water-bottle front raise': ('Front_Dumbbell_Raise', f'{DB} 1.5 L bottles'),
    'Bent-over rear-delt raise': ('Seated_Bent-Over_Rear_Delt_Raise', 'Same movement standing bent over, with bottles'),
    'Wrist curls (palms up and down)': ('Seated_Dumbbell_Palms-Up_Wrist_Curl', 'Use a bottle; then repeat palms down'),
    'Reverse crunch': ('Reverse_Crunch', ''),
    'Mountain climber': ('Mountain_Climbers', ''),
    'Pallof press': ('Pallof_Press', 'Same movement with a band tied to a door handle'),
    'Step-up': ('Dumbbell_Step_Ups', 'Use a sturdy chair or step; backpack instead of dumbbells'),
    'A-skips': ('Fast_Skipping', ''),
    'Pogo hops': ('Rope_Jumping', 'The same quick bounce, without a rope'),
    'Single-leg pogo hops': ('Single-Leg_Hop_Progression', 'Hop in place on one leg'),
    'Arm circles forward and back': ('Arm_Circles', ''),
    'Towel shoulder pass-through': ('Chest_And_Front_Of_Shoulder_Stretch', 'Use a towel or broomstick'),
    'Cat-cow': ('Cat_Stretch', ''),
    "World's greatest stretch": ('Worlds_Greatest_Stretch', ''),
    'Inchworm': ('Inchworm', ''),
    'Child pose': ('Childs_Pose', ''),
    'Child pose with side reach': ('Childs_Pose', 'Then walk both hands to one side, then the other'),
    'Child pose belly breathing': ('Childs_Pose', ''),
    'Half-kneeling hip flexor stretch': ('Kneeling_Hip_Flexor', ''),
    'Lying hamstring stretch with a towel': ('Hamstring_Stretch', 'Use a towel around the foot'),
    'Cross-body shoulder stretch': ('Shoulder_Stretch', ''),
    'Overhead triceps stretch': ('Triceps_Stretch', ''),
    'Standing calf stretch on a wall': ('Calf_Stretch_Hands_Against_Wall', ''),
    'Knees-to-chest rock': ('Hug_Knees_To_Chest', ''),
    'Outer-thigh roll on a full water bottle': ('Iliotibial_Tract-SMR', 'Use a full 1.5 L bottle instead of the foam roller'),
    'Side-lying external rotation': ('External_Rotation', 'Lie on the floor; use a small bottle'),
    'Table row': ('Inverted_Row', 'Use the edge of a sturdy table instead of the bar; body straight like a plank'),
    'Jump squat': ('Freehand_Jump_Squat', 'Arms can swing to help the jump; land softly'),
    'Eccentric heel drop': ('Standing_Dumbbell_Calf_Raise', 'No weight: on a step, rise on two feet, lower slowly (3 s) on one'),
    'Cossack squat': ('Barbell_Side_Split_Squat', 'No bar: hold a door frame; sit deep into one side, other leg straight, toes up'),
    'Pancake stretch': ('The_Straddle', 'Hinge forward from the hips with a long back'),
}


def photos(name: str) -> dict:
    hit = IMAGES.get(name)
    if not hit:
        return {}
    pid, note = hit
    return {'images': [f'assets/exercises/{pid}_0.jpg', f'assets/exercises/{pid}_1.jpg'], 'image_note': note}
