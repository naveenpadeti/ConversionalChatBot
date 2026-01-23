import torch
import torch.nn as nn
from torch.nn.utils.rnn import pack_padded_sequence, pad_packed_sequence

class Seq2SeqEncoder(nn.Module):
    def __init__(self, vocab_size, embed_size, hidden_size, dropout=0.3):
        super(Seq2SeqEncoder, self).__init__()

        # Embedding layer with dropout
        self.embedding = nn.Embedding(vocab_size, embed_size, padding_idx=0)
        self.embed_dropout = nn.Dropout(dropout)

        # Bidirectional LSTM
        self.lstm = nn.LSTM(
            embed_size,
            hidden_size,
            batch_first=True,
            bidirectional=True,
            dropout=dropout
        )

    def forward(self, input_seq, lengths):
        """
        input_seq : (batch_size, max_seq_len)
        lengths   : (batch_size,) actual lengths before padding
        """

        # -------- Embedding --------
        embedded = self.embedding(input_seq)
        embedded = self.embed_dropout(embedded)
        # Shape: (batch_size, max_seq_len, embed_size)

        # -------- Padding Support --------
        packed_embedded = pack_padded_sequence(
            embedded,
            lengths.cpu(),
            batch_first=True,
            enforce_sorted=False
        )

        # -------- LSTM Forward Pass --------
        packed_outputs, (hidden, cell) = self.lstm(packed_embedded)

        # -------- Unpack --------
        outputs, _ = pad_packed_sequence(
            packed_outputs,
            batch_first=True
        )
        # outputs shape: (batch_size, max_seq_len, hidden_size*2)

        # -------- Merge Bidirectional Hidden States --------
        # hidden shape: (num_layers*2, batch, hidden_size)
        hidden = torch.cat((hidden[-2], hidden[-1]), dim=1)
        cell = torch.cat((cell[-2], cell[-1]), dim=1)
        # merged hidden shape: (batch, hidden_size*2)

        # -------- Attention Mask --------
        # mask = 1 for real tokens, 0 for padding
        mask = (input_seq != 0)

        return outputs, hidden, cell, mask


# ---------------- SAMPLE TEST ----------------
vocab_size = 6000
embed_size = 128
hidden_size = 256
batch_size = 3
max_len = 6

# Dummy padded input (0 = padding)
input_seq = torch.tensor([
    [12, 45, 67, 89, 0, 0],
    [4, 56, 78, 90, 23, 11],
    [34, 0, 0, 0, 0, 0]
])

lengths = torch.tensor([4, 6, 1])

encoder = Seq2SeqEncoder(vocab_size, embed_size, hidden_size)

outputs, hidden, cell, mask = encoder(input_seq, lengths)

print("Encoder outputs:", outputs.shape)
print("Hidden state:", hidden.shape)
print("Cell state:", cell.shape)
print("Attention mask:", mask.shape)


# output:
# Encoder outputs: torch.Size([3, 6, 512])
# Hidden state: torch.Size([3, 512])
# Cell state: torch.Size([3, 512])
# Attention mask: torch.Size([3, 6])
