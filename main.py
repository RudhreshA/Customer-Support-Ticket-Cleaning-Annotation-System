import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import pandas as pd
from pipeline import TicketProcessingPipeline

def main():
    print("=" * 60)
    print("Customer Support Ticket Cleaning & Annotation System")
    print("=" * 60)
    
    # Load data
    print("\n[1/4] Loading ticket data...")
    df = pd.read_csv('data/support_tickets.csv')
    print(f"Loaded {len(df)} tickets")
    
    # Initialize pipeline
    print("\n[2/4] Initializing processing pipeline...")
    pipeline = TicketProcessingPipeline()
    
    # Process tickets
    print("\n[3/4] Processing tickets...")
    results_df = pipeline.process_dataframe(df, text_column='description', correct_spelling=False)
    
    # Save results
    print("\n[4/4] Saving results...")
    pipeline.save_results(results_df, 'output/processed_tickets.csv')
    
    # Display summary
    print("\n" + "=" * 60)
    print("Processing Summary")
    print("=" * 60)
    print(f"Total tickets processed: {len(results_df)}")
    print(f"\nCategory Distribution:")
    print(results_df['category'].value_counts())
    print(f"\nUrgency Distribution:")
    print(results_df['urgency'].value_counts())
    
    # Display sample
    print("\n" + "=" * 60)
    print("Sample Processed Ticket")
    print("=" * 60)
    sample = results_df.iloc[0]
    print(f"Ticket ID: {sample['ticket_id']}")
    print(f"Original: {sample['original_text'][:100]}...")
    print(f"Cleaned: {sample['cleaned_text'][:100]}...")
    print(f"Tokens: {sample['tokens'][:10]}")
    print(f"Entities: {sample['entities']}")
    print(f"Category: {sample['category']}")
    print(f"Urgency: {sample['urgency']}")
    
    print("\n✓ Processing complete!")

if __name__ == "__main__":
    main()
