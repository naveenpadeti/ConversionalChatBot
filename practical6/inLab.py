import torch
import torch.nn as nn

# ---------------- ENCODER DEFINITION ----------------
class Seq2SeqEncoder(nn.Module):
    def __init__(self, vocab_size, embed_size, hidden_size):
        super(Seq2SeqEncoder, self).__init__()

        # Embedding layer
        self.embedding = nn.Embedding(vocab_size, embed_size)

        # LSTM encoder
        self.lstm = nn.LSTM(embed_size, hidden_size, batch_first=True)

    def forward(self, input_seq):
        """
        input_seq shape: (batch_size, sequence_length)
        """

        # Step 1: Convert word indices to embeddings
        embedded = self.embedding(input_seq)
        # embedded shape: (batch_size, sequence_length, embed_size)

        # Step 2: Pass embeddings through LSTM
        outputs, (hidden, cell) = self.lstm(embedded)

        # outputs: encoder outputs for all timesteps
        # hidden: final hidden state
        # cell: final cell state

        return outputs, hidden, cell


# ---------------- SAMPLE INPUT ----------------
vocab_size = 5000
embed_size = 128
hidden_size = 256
batch_size = 2
sequence_length = 5

# Dummy input (batch of sentences as word indices)
input_seq = torch.randint(0, vocab_size, (batch_size, sequence_length))

# Create encoder
encoder = Seq2SeqEncoder(vocab_size, embed_size, hidden_size)

# Forward pass
encoder_outputs, hidden_state, cell_state = encoder(input_seq)

# ---------------- OUTPUT SHAPES ----------------
print("Encoder Outputs Shape:", encoder_outputs.shape)
print("Hidden State Shape:", hidden_state.shape)
print("Cell State Shape:", cell_state.shape)

# output:
# Encoder Outputs Shape: torch.Size([2, 5, 256])
# Hidden State Shape: torch.Size([1, 2, 256])
# Cell State Shape: torch.Size([1, 2, 256])
