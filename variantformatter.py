import json


def consolidate_variants(input_file, output_file):
    """
    Consolidate all maps from multiple variants into a single variant.
    """
    # Read the input JSON file
    with open(input_file, 'r') as f:
        data = json.load(f)
    
    # Collect all unique map IDs from all variants
    all_maps = []
    seen_map_ids = set()
    
    # Iterate through all variants
    variant_keys = [k for k in data.keys() if k.startswith('Variants[')]
    for variant_key in variant_keys:
        variant = data[variant_key]
        
        # Extract all maps from this variant
        map_keys = [k for k in variant.keys() if k.startswith('Maps[')]
        for map_key in map_keys:
            map_id = variant[map_key]['MapVariantID']
            
            # Skip duplicate maps
            if map_id not in seen_map_ids:
                all_maps.append(map_id)
                seen_map_ids.add(map_id)
    
    # Create the consolidated variant
    first_variant = data['Variants[0]']
    consolidated = {
        'Version': data['Version'],
        'Variants[0]': {
            'VariantId': first_variant['VariantId'],  # DONT change this!
            'Name': first_variant.get('Name', 'Custom Variant'),
            'LibraryId': first_variant['LibraryId'],
            'GameVariantID': first_variant['GameVariantID'],
            'Tag': first_variant['Tag'],
            'Mode': first_variant['Mode']
        }
    }
    
    # Add all collected maps to the consolidated variant
    for i, map_id in enumerate(all_maps):
        consolidated['Variants[0]'][f'Maps[{i}]'] = {'MapVariantID': map_id}
    
    # Write the output JSON file with pretty formatting
    with open(output_file, 'w') as f:
        json.dump(consolidated, f, indent=2)
    
    print(f"✓ Consolidated {len(variant_keys)} variants into 1 variant")
    print(f"✓ Total maps: {len(all_maps)}")
    print(f"✓ Output saved to: {output_file}")


if __name__ == '__main__':
    input_file = 'PlaylistVariants.json'
    output_file = 'PlaylistVariants.json'
    
    consolidate_variants(input_file, output_file)