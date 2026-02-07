import subprocess
import sys

def install_dependencies():
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✓ Dependencies installed")

def download_spacy_model():
    print("\nDownloading spaCy model...")
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    print("✓ spaCy model downloaded")

def verify_installation():
    print("\nVerifying installation...")
    try:
        import spacy
        import nltk
        import pandas
        from textblob import TextBlob
        
        nlp = spacy.load("en_core_web_sm")
        print("✓ All packages verified successfully")
        return True
    except Exception as e:
        print(f"✗ Verification failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("Customer Support Ticket System - Setup")
    print("=" * 60)
    
    try:
        install_dependencies()
        download_spacy_model()
        
        if verify_installation():
            print("\n" + "=" * 60)
            print("Setup completed successfully!")
            print("Run 'python main.py' to start processing tickets")
            print("=" * 60)
        else:
            print("\nSetup completed with warnings. Please check the errors above.")
    except Exception as e:
        print(f"\nSetup failed: {e}")
        sys.exit(1)
