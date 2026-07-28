import torch
import torch.nn as nn

class LoRALayer(nn.Module):
    def __init__(self, in_features, out_features, r=8, alpha=32):
        super().__init__()
        self.r = r
        self.alpha = alpha
        self.A = nn.Parameter(torch.randn(in_features, r)*0.01)
        self.B = nn.Parameter(torch.zero(r, out_features))
        self.scale = self.alpha/self.r

    def forward(self, x):
        return x @ self.A @ self.B * self.scale

class LoRALinear(nn.Module):
    def __init__(self, in_features, out_features, r=8, alpha = 32):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(in_features, out_features),requires_grad = False)
        self.lora = LoRALayer(in_features, out_features, r, alpha)

    def forward(self, x):
        return x @ (self.weifght + self.A @ self.B * self.scale)

if __name__ == "__main__":
    x = torch.randn(16, 512)
    lora_linear = LoRALinear(512, 512, r = 8, alpha= 32)
    output = lora_linear(x)
    print(output.shape)