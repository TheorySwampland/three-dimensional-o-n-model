# 大容量所需的稀点与薄盒

**研究稿，待复核。** 在三维最近邻铁磁 XY 的零场自由态磁化率阈值 $\beta_\chi$，取
$$
 G(x)=\langle s_0\cdot s_x\rangle,\qquad Q_r=[-r,r]^3\cap\mathbb Z^3,\qquad
 X_r=\sum_{Q_r}G,\qquad A_r=X_r/r^3,\qquad D_r=X_r A_r .
$$
本文缩小[坏尺度的命盒判据](criticalcapacity.md)。即使绝大部分盒都被碰过，也只须估计一类自身与祖先盒累计占量很低的盒。全程不假定 Wick 分解。

## 结论

用格点面 $x_1=0$ 的[真空折叠](../sector/fold.md)，令 $F$ 为所有触面迹走过的点在固定深窗 $K_R=RK\cap\mathbb Z^3$ 内的并集，$K$ 是 $\{x_1>0\}$ 内固定闭长方体。先固定 $R$，在关于该面反射对称的自由盒穷竭下取 $F$ 指示向量的任意分布极限。容量用全格自由二点，空集取零，
$$
 C_+(F)^{-1}=\min_{\mu\ \text{为}\ F\ \text{上概率}}(\mu,G\mu).
$$
考虑任意 $R=2^J\to\infty$ 和 $m_R\to\infty$，$m_R\le J$，满足
$$
 r_k=2^{-k}R,\qquad X_{r_k}\ge c_0 2^{-3k/2} X_R
                 \quad(0\le k\le m_R).                              \tag{1}
$$
若全尺度平方泡图比较失败，[坏尺度选择 (1)](criticalcapacity.md)给出这样的列。记
$$
 b_k=2^{3k/2}+\frac{X_{r_k}-X_{r_k/2}}{r_k^3 A_R},\qquad
 H_k=\frac{X_R}{b_k}\le C X_{r_k} ,
$$
仅在 $r_k=1$ 的差分中令 $X_{1/2}=0$。若 $X_{r_k}-X_{r_k/2}\gtrsim X_{r_k}$，则 $H_k\asymp X_{r_k}D_R/D_{r_k}$。

假设某个固定 $\eta>0$ 满足
$$
                 \Pr\{A_R C_+(F)\ge\eta\}\ge\eta .                 \tag{2}
$$
下列常数只依赖 $\eta,c_0,K$ 和模型。在每个满足 (2) 的半径，以至少 $\eta/2$ 的概率存在依赖于样本的概率测度 $\mu$，支于 $F$，满足
$$
\begin{aligned}
  (\mu,G\mu)&\le C A_R,\\
  \sup_{y\in\mathbb Z^3}\sum_{k=0}^{m_R} b_k\mu(y+Q_{r_k})&\le C,\\
  \sup_{x\in\operatorname{supp}\mu}\sum_{k=0}^{m_R}
            \frac{|F\cap(x+Q_{r_k})|}{H_k}&\le C .
\end{aligned}                                                       \tag{3}
$$
第三行数的是**原集合的全部点**。故只留该行和式不超过 $C$ 的稀点，所得子集 $F_*$ 仍有 $A_R C_+(F_*)\ge1/C$。

将全格按边长 $r_k$ 分成半开二进盒。给定任意正阈值 $t_k$，设 $N_k(t_k)$ 为满足
$$
                1\le |B\cap F|\le t_k H_k
$$
且碰到 $F_*$ 的盒数。若取嵌套分割，也可以把“碰到 $F_*$”放宽为
$$
          \sum_{j=0}^k |F\cap B_j|/H_j\le C ,
          \qquad B=B_k\subset B_{k-1}\subset\cdots\subset B_0 , \tag{A}
$$
这里 $B_j$ 是边长 $r_j$ 的祖先盒，$C$ 取 (3) 的常数。此时只需当前层及各祖先的总数，毋须读取更细的格点分布。有
$$
 \boxed{\qquad
   \sum_{k=0}^{m_R}
     \frac{1}{t_k^{-1}+ b_k^{-1}\mathbb E N_k(t_k)}
       \le C .\qquad}                                               \tag{4}
$$
常数不依赖各阈值。分割和平移可以预先逐层独立选择。

例如取 $L(k)=(k+1)\log(k+2)$，固定任意小的 $\epsilon>0$。要排除 (2) 沿子列成立，只须对每个固定 $M<\infty$、每个充分大的固定 $k$ 证明
$$
 \limsup_{R\to\infty} 2^{-3k}\mathbb E\#\{B:
         1\le |F\cap B|\le \epsilon X_{r_k}/L(k),\quad\sum_{j\le k}|F\cap B_j|/X_{r_j}\le M\}
               \le C_{\epsilon,M} 2^{-3k/2} L(k).                      \tag{5}
$$
以前的[命盒条件 (9)](criticalcapacity.md)要求管住所有非空盒。这里关键的限制是祖先和。若只看当前层点数，则由 $\mathbb E|F|\lesssim X_R$ 与 (1)，当前层超出门槛的盒本来就符合右边上界。祖先和超出固定常数的盒却可能包括大量当前层只有寥寥几个点的盒。更一般地，(5) 中门槛分母和右端的 $L$ 可分别换成正函数 $L_1,L_2$，只要 $\sum_k 1/(L_1(k)+L_2(k))=\infty$。也可只在此和发散的指标子集上检验。

## 证明

先对任意支于 $K_R$ 的正测度 $\nu$ 写出能量下界
$$
 \sum_k b_k\sum_x \nu(x)\nu(x+Q_{2r_k})
                           \le C (\nu,G\nu)/A_R .                  \tag{6}
$$
这里及下文未注明的和均限于 (1) 的指标。若 $|x-y|_\infty\le 2r_k$，则两点所在的格盒每个方向的盒编号相差至多三。由 $2uv\le u^2+v^2$，左边每一层至多为 $7^3 b_k\sum_B\nu(B)^2$。系数 $2^{3k/2}$ 的部分用[固定幂能量 (7)](criticalcapacity.md)，差分部分用[逐层能量 (6)](boxcapacity.md)，即得 (6)。这两项格点输入用到临界自由态的频率比较和滑动红外界，前一项还需要 (1)。

由[触面概率 (5)](../sector/residue/fold-moment.md)和[二点位置比较](../infrared/scale.md)有
$$
             \mathbb E |F|\le 2\sum_{x\in K_R}G(2x_1e_1)
                         \le C_K X_R .
$$
因此在 (2) 事件中还可要求 $|F|\le C_1 X_R$，$C_1$ 充分大时剩余概率至少 $\eta/2$。在这样的样本上取极小能量概率 $\nu$，有 $(\nu,G\nu)\le A_R/\eta$。由 (6) 可选质量至少一半的子集 $S\subset F$，使每个 $z\in S$ 都有
$$
                 \sum_k b_k\nu(z+Q_{2r_k})\le C_2 .
$$
将 $\nu$ 限于 $S$ 并重新归一为 $\sigma$。对任意 $y$ 选离它最近的 $z\in S$，距离用最大范数。若 $x\in S\cap(y+Q_{r_k})$，则 $|z-y|\le |x-y|$，从而 $x\in z+Q_{2r_k}$。同一个 $z$ 可用于各层，故
$$
              \sup_y\sum_k b_k\sigma(y+Q_{r_k})\le 2 C_2 .
$$
这一步避免了从 $X_r$ 的盒平均推断 $G$ 在盒边有逐点下界。现在交换两种测度求和，
$$
 \sum_x\sigma(x)\sum_k\frac{|F\cap(x+Q_{r_k})|}{H_k}
      =\frac1{X_R}\sum_{y\in F}\sum_k b_k\sigma(y+Q_{r_k})
      \le 2 C_1 C_2 .
$$
再保留 $\sigma$ 质量至少一半的点使内和处处有界，重新归一为 $\mu$。因 $0\le\mu\le4\nu$ 且 $G\ge0$，能量至多乘十六，第二行的势至多再乘二。这证明 (3)。

若盒 $B$ 碰到 $F_*$，取其内一点 $x\in F_*$，则每个祖先 $B_j$ 都在 $x+Q_{r_j}$ 内，因此 (A) 成立。令 $e_k=b_k\sum_B\mu(B)^2$，$d_k=\sum_B\mu(B)|F\cap B|/H_k$。同盒点距不超过 $r_k$，故 (3) 给出 $\sum_k(e_k+d_k)\le C$。对薄盒上的质量使用 Cauchy–Schwarz，对其余盒使用点数下界，
$$
        1\le\sqrt{e_k N_k(t_k)/b_k}+d_k/t_k .
$$
若第一项至少为 $1/2$，则 $(t_k^{-1}+N_k(t_k)/b_k)^{-1}\le4e_k$，否则同一量至多为 $t_k\le 2d_k$。逐层相加后在上述好样本事件下取条件期望。由 Jensen 不等式和好样本概率至少 $\eta/2$，得到 (4)。全部选择均在有限个可能点集上进行，条件期望没有可测选择问题。

最后取 $t_k=c_0\epsilon/L_1(k)$，由 (1) 有 $t_k H_k\le\epsilon X_{r_k}/L_1(k)$。又因 $H_j\le X_{r_j}/c_0$，(A) 蕴含 (5) 中 $M=C/c_0$ 的祖先条件。若 (5) 的一般版本成立，则 $b_k\ge2^{3k/2}$ 给出 $\limsup_R b_k^{-1}\mathbb E N_k(t_k)\le C_{\epsilon,M} L_2(k)$。在 (4) 先保留有限多个固定 $k$，送 $R\to\infty$ 再增加项数，与倒数和发散矛盾。故 $A_R C_+(F)\to0$ 依概率成立，亦由 (6) 的第零层和有界窗知其均值趋零。

(5) 仍需新的触面迹低访问估计。仅由 $\mathbb E|F|\lesssim X_R$ 可控制点数超过门槛的盒，方向相反。即使排除 (2)，[固定正源删点](criticalcapacity.md)中的另一支也尚需处理。
