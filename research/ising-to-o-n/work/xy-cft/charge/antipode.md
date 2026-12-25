# 反向真端角下的报告熵

取[标准柱](soft.md)及[局部匹配](local.md)的假设，$R$ 是曲率的纪录半径，$T=\mathcal T_R\ge1$。两端角 $a,b$ 任取，**允许差角恰为 $\pi$**。要求 $D$ 与两端的距离至少 $cR$，局部匹配的 $r\le cR/8$。$V$ 仍为距 $D$ 至少 $4r$ 的任意真实记录。写 $Y=\sqrt\lambda s_D+N$，$Q_\lambda=\mathcal N(0,I+\lambda A)$ 为同一局部自由参考，其中 $0\le\lambda\le t_0/Z_d(r)$。定义
$$
 \delta_3=\delta,\qquad
 0<\delta_2<2\delta/3,\qquad
 H_d=1+\frac{|D|}{r^d}
                \left[T^{1-\delta_d}+\Lambda_d(r)\right] ,
$$
这里 $\delta$ 来自[一臂上界](soft.md#一臂与软场)，$\Lambda_d$ 是[四步卷积和](mixed.md#定理)。则
$$
 \boxed{\quad
   \mathbb E D(\mathcal L_{a,b}(Y\mid V)\Vert Q_\lambda)
              + I_J(Y,V)\le C H_d .
 \quad}                                                               \tag{1}
$$
常数与端角无关。因而对任意先验也有 $I((a,b,V):Y)+ I_J(Y,a,b,V)\le C H_d$，$J$ 只转动报告。特别在体积报告 $\lambda=t/X_R$ 中，任取 $2\Delta<p<2$，$1\le t\le R^{3-p}$，右端可取
$$
                C_p\left[1+(|D|/R^3)t^{3/(3-p)}T^{1-\delta}\right],
$$
此时需按[增长精度的选取](local.md#固定端的增长精度)给 $r$ 和远端间距。若 $V$ 为空并用相同参考，把 (1) 应用于双倍精度再用[高斯输运](barrier.md#噪声精度降低一半)，任意两组端角给出的报告律间相对熵也至多 $C H_d$。

## 全部削弱历史上的角比较

在以 $p$ 作逐点削弱的原图上，令 $Z_\phi(p)$ 是端角差 $\phi$ 时的配分函数，$T(p)$ 是零差角曲率。先说明
$$
  \left|\partial_\phi\log Z_\phi(p)\right|\le\pi T(p)\le\pi T .
                                                                         \tag{2}
$$
确实，由[双角不等式 (3)](../../walsh/finite/opposite.md#任意相位)，在两组相位取 $(A+B)/2,(A-B)/2$ 后，对负对数配分比有
$$
                 F(A+B)+F(A-B)\le 2F(A)+2F(B).
$$
在差角方向取无穷小的 $B$，得到 $(\log Z_\phi(p))''\ge-T(p)$。函数的导数均值为零，分别沿正负方向在长度 $2\pi$ 的区间上积分即得绝对值界。最后一步由[相位 Rayleigh 比较](../../lee/phase/rayleigh.md#任意偏移的比较)，因为原有的削弱只减小边强度。

按[开半圆的路径](cone.md#用路径终点的投影)写 $W_\phi^x$。设 $0\le\phi\le\pi$ 且 $\phi'=\min(\phi,\pi-1/T)$。每条路径的权只通过末图与起始图的配分比依赖角度。由 (2) 在这两张图分别应用，
$$
          dW_\phi^x\le e^{2\pi}dW_{\phi'}^x,
  \qquad \int dW_\phi^x\le C T m_x^+.
$$
因此用[中性差的平方根权界](../../lee/phase/exterior.md#全对齐的路径律)及 Cauchy，再与 $|g_{ij}|\le G_{ij}$ 合并，有
$$
       0\le G_{ij}-g_{ij}
          \le C\min\{G_{ij},\sqrt T m_i^+m_j^+\}.                    \tag{3}
$$
这里 $G_{ij}$ 仍是两端对齐时的点积期望，$g_{ij}$ 是给定真实角差时的点积期望。到此不需全格距假设，只需 $T\ge1$。

## 在距离和里截断

写 $\gamma_{ij}$ 为全格自由单分量二点，$A=G_*\otimes I_2$。在 $i,j\in D$ 且 $G_*(i,j)>0$ 时，
$$
   m_i^+m_j^+\le C a_r^2 T^{1-\delta},\qquad
   0\le G_{ij}\le 2\gamma_{ij}+C a_r^2 T^{1-\delta}.
$$
由[局部自由盒及增场比较](local.md#参考的构造)，因 $\Xi(r)\le 2T^{1-\delta}$。代入 (3)，并用 $G_*\le\gamma$，得
$$
 G_{ij}-g_{ij}
   \le C a_r^2\left[T^{1-\delta}
             +\min\{\gamma_{ij}/a_r^2,T^{3/2-\delta}\}\right].
$$

取 $2\Delta<b<d$ 并任取 $0<\kappa<1$ 使 $b(2-\kappa)<d$。距离 $1+|i-j|\asymp l\le Cr$ 的二进档上，$\gamma_{ij}\le C_b a_r^2 (r/l)^b$。用 $\min(x,y)\le x^{1-\kappa}y^\kappa$，固定根 $i$ 后有
$$
 \begin{aligned}
 \sum_j G_*(i,j)(G_{ij}-g_{ij})
 &\le C a_r^4 r^d\left[
       T^{1-\delta}
       + T^{(3/2-\delta)\kappa}
                 \sum_l(l/r)^{d-b(2-\kappa)}\right]\\
 &\le C a_r^4 r^d\left[T^{1-\delta}+T^{(3/2-\delta)\kappa}\right].
 \end{aligned}
$$
$d=3$ 时，即使 $2\Delta=3/2$ 也可先取充分小的 $\kappa>0$，再选 $b$ 充分靠近 $2\Delta$，使 $(3/2-\delta)\kappa\le1-\delta$。$d=2$ 时，$\kappa$ 可取略大于 $2/3$，使 $(3/2-\delta)\kappa<1-\delta_2$。若 $2-2/(2\Delta)<(1-\delta)/(3/2-\delta)$，平面也可用 $\delta_2=\delta$。

所以对原始真实二阶矩 $M=\mathbb E_{a,b}s_Ds_D^{\mathsf T}$ 有
$$
       \operatorname{Tr}(A^2-A M)
          \le C Z_d(r)^2 (|D|/r^d) T^{1-\delta_d}.
$$
这正是[开半圆匹配](cone.md#角度不同的端场)唯一出现负幂角损失的位置，替换后即证 (1)。在 $d=2,\Delta=3/4$ 的端点，$\Lambda_2(r)$ 的损失仍保留。
