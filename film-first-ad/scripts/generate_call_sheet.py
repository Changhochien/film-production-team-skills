#!/usr/bin/env python3
"""
Generate a call sheet for a production day.
Usage: python generate_call_sheet.py --date "2024-01-15" --scenes "1,2,3" --location "INT. WAREHOUSE"
"""

import argparse
import json
from datetime import datetime, timedelta
from typing import List, Dict

def parse_scenes(scene_str: str) -> List[Dict]:
    """Parse scene list from comma-separated string."""
    scenes = []
    for i, scene in enumerate(scene_str.split(',')):
        scene = scene.strip()
        scenes.append({
            'number': i + 1,
            'id': scene,
            'pages': 2,  # Default
        })
    return scenes

def calculate_schedule(scenes: List[Dict], crew_call: str = "06:00") -> List[Dict]:
    """Calculate shooting schedule based on scenes."""
    schedule = []
    current_time = datetime.strptime(crew_call, "%H:%M")

    for scene in scenes:
        schedule.append({
            'time': current_time.strftime("%H:%M"),
            'scene': scene['id'],
            'description': f'Scene {scene["id"]}',
            'pages': scene['pages'],
            'estimated_minutes': scene['pages'] * 15  # ~15 min per page
        })
        current_time += timedelta(minutes=scene['pages'] * 15 + 30)  # Setup time

    return schedule

def generate_call_sheet(
    date: str,
    production_name: str = "Untitled Production",
    location: str = "TBD",
    scenes: str = "",
    cast: List[Dict] = None,
    crew: Dict = None
) -> str:
    """Generate a formatted call sheet."""

    if cast is None:
        cast = []
    if crew is None:
        crew = {}

    scene_list = parse_scenes(scenes)
    schedule = calculate_schedule(scene_list)

    lines = [
        "=" * 80,
        f"{production_name.upper()}",
        "CALL SHEET",
        "=" * 80,
        f"DATE: {date}",
        "",
        "LOCATION",
        "-" * 40,
        location,
        "",
        "CREW CALL              TALENT CALL              FIRST SHOT",
        f"{'06:00':<20}{'07:00':<20}{'08:00'}",
        "",
        "SCHEDULE",
        "-" * 40,
    ]

    for item in schedule:
        lines.append(
            f"{item['time']}  Scene {item['scene']:<10} "
            f"({item['pages']} pgs)  Est: {item['estimated_minutes']}min"
        )

    lines.extend([
        "",
        "CAST",
        "-" * 40,
    ])

    for actor in cast:
        lines.append(
            f"{actor.get('name', 'TBD'):<20} {actor.get('character', 'TBD'):<20} "
            f"Call: {actor.get('call_time', 'TBD')}"
        )

    if crew:
        lines.extend(["", "CREW", "-" * 40])
        for dept, name in crew.items():
            lines.append(f"{dept}: {name}")

    lines.extend([
        "",
        "=" * 80,
    ])

    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description='Generate a film call sheet')
    parser.add_argument('--date', required=True, help='Production date (YYYY-MM-DD)')
    parser.add_argument('--production', default='Untitled Production', help='Production name')
    parser.add_argument('--location', required=True, help='Location (INT./EXT. LOCATION - TIME)')
    parser.add_argument('--scenes', required=True, help='Comma-separated scene IDs')
    parser.add_argument('--cast', help='JSON array of cast members')
    parser.add_argument('--crew', help='JSON object of crew departments')
    parser.add_argument('--output', help='Output file path')

    args = parser.parse_args()

    cast = json.loads(args.cast) if args.cast else None
    crew = json.loads(args.crew) if args.crew else None

    call_sheet = generate_call_sheet(
        date=args.date,
        production_name=args.production,
        location=args.location,
        scenes=args.scenes,
        cast=cast,
        crew=crew
    )

    if args.output:
        with open(args.output, 'w') as f:
            f.write(call_sheet)
        print(f"Call sheet saved to {args.output}")
    else:
        print(call_sheet)

if __name__ == "__main__":
    main()
