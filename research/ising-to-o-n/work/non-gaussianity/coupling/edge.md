# 稀疏角密度的极点检验

取[抽点角密度的幂](power.md)的 $G,X,N,C,J,d,b,S,Z_d$，要求该文的尺度条件 (1)，先不要求高斯极限。$p_i\le T/X$，$T$ 只须固定，允许 $b\|C\|\ge1$。记
$$
        F_d(S)=\log Z_d(S)-\binom d2\operatorname{tr} W_S^2,
           \qquad W_S=G_{SS}-I_S .
$$
扣除项为两次换层的高斯圈强度，可能发散。

## 同一集合所有子集的下界

有紧的非负随机变量 $L_R=O_{\mathbb P}(1)$，使
$$
          \boxed{\quad F_d(S)\ge F_d(S')-L_R
                            \quad\text{对全部 } S'\subset S.\quad}   \tag{1}
$$
由此 $F_d(S)$ 的负部总是紧的。在极点内留固定余量时，正部也紧，这是[行列式上界](identify.md#指定点上的行列式)和[迹收敛](power.md#抽点矩阵)的推论。

将大盒切成有限个边长不超过 $\delta R$ 的小长方体，$\delta>0$ 充分小。先固定这次切分。由逐行估计 $X_{c\delta R}\lesssim\delta^{3/2}X$，可使每一块 $B$ 上的 $b\|C_{BB}\|$ 至多 $1/4$。记 $S_B=S\cap B$。由同一迹收敛，在概率趋一的事件上，所有块都有
$$
        b\|W_{S_B}\|\le1/2,\qquad
          \operatorname{tr} W_{S_B}^3+\operatorname{tr} W_{S_B}^4\le C'.
                                                                    \tag{2}
$$
不同块之间的 $\sum_{x,y\in S}G_{xy}^2$ 为 $O_{\mathbb P}(1)$。事实上，给定位移 $v$，跨块的起点数至多 $C_\delta N\min(1,|v|/R)$。乘 $T^2G(v)^2/X^2$ 求和，由 (1) 的尺度前提即[逐壳估计](power.md#抽点矩阵)得到有界期望。额外的 $|v|/R$ 使小尺度壳可求和。

由任意 $S'$ 逐点加至 $S$，在加入 $x\in S_B$ 的一步记已有点集为 $A$，$U=A\cap B$。把 $d$ 份在 $A$ 相认，记 $c_A(x)$ 为两份不同副本在 $x$ 的点积。选择一次交换荷的各个方向，得
$$
       Z_d(A\cup\{x\})/Z_d(A)\ge 1+d b\,c_A(x),\qquad
       c_A(x)\ge c_U(x) .
$$
第二式是 Ginibre 单调性，相认可用铁磁连接强度趋于无穷得到。对于 $U$ 上的共同自旋，条件于它们后，各份独立同分布。因此 $c_U(x)$ 是 $x$ 的条件均值平方模的期望。置 $v=(G_{xy})_{y\in U}$、$r=v^{\mathsf T}v$，用 $v$ 作预测系数。相认后 $x$ 与各个 $y$ 的二点至少为 $G_{xy}$。记共同自旋的二点矩阵为 $\Sigma$，则
$$
                  c_U(x)\ge 2r-v^{\mathsf T}\Sigma v .
$$

按[已归一的磁响应 (6)](identify.md#已归一的磁响应)，逐项有
$$
 \Sigma\le I+W_U+\sum_{k\ge1}(J^k)_{11}
                   (I+W_U)W_U^{k-1}(I+W_U).
$$
只取同一份上的两个外端，故 $k=1$ 项为零。$(J^k)_{11}\le b^k$。记 $W=W_{S_B}$，$a_x=(W^2)_{xx}$，用 $U\subset S_B\setminus\{x\}$ 放大非负展开，得
$$
   c_U(x)\ge r-e_x,\qquad
   e_x=(W^3)_{xx}+
       \sum_{k\ge2} b^k\big(W^{k+1}(I+W)^2\big)_{xx}.
$$
在 (2) 上每块的 $\sum_x e_x=O(1)$，因为三次迹有界，四次及更高用四次迹和谱隙求和。且 $\sum_x a_x^2\le\operatorname{tr} W^4$。由 $c_U(x)\ge(r-e_x)_+$ 和 $\log(1+s)\ge s-s^2/2$（$s\ge0$），对数配分的增量至少为
$$
                  d b\, r-d b\, e_x-(d b)^2 a_x^2/2 .
$$
这正好支付 $x$ 与同块已有点的二圈增量，除去总和有界的误差。跨块额外付前述紧的量。估计与加入次序及起始子集无关，故得 (1)。在 (2) 的例外事件上可直接付全部二圈强度，因为 $Z_d$ 随集合增大。

## 到达或越过极点

现在假设磁场所有子列极限高斯。若 $\liminf b\|C\|\ge1$，则
$$
   \boxed{\qquad
      \log Z_d(S)-\binom d2\operatorname{tr} C^2
                         \longrightarrow+\infty\quad\text{依概率}.
          \qquad}                                                   \tag{3}
$$
将 $\log Z_d(S)$ 换成 $\log \mathbb E Z_d(S)$ 也成立。这里没有对抵达极点的速率作假设。

确实，固定 $0<\epsilon<1/2$，将 $S$ 以比例 $\alpha=(1-\epsilon)/(b\|C\|)$ 独立稀释到 $S'$，对充分大 $R$ 有 $\alpha<1$。由[极点内定理 (2)](power.md)和迹收敛，
$$
       F_d(S')=\sum_{k\ge3}\frac{\operatorname{tr}J^k
                      \operatorname{tr}(\alpha C)^k}{k}
                           +o_{\mathbb P}(1).
$$
保留偶数 $k\ge4$，每一项至少 $(1-\epsilon)^k/k$，故右侧主项随 $\epsilon\downarrow0$ 一致趋于无穷。先对固定的概率误差取 (1) 中 $L_R$ 的紧性上界，再选 $\epsilon$ 和 $R$，可见 $F_d(S)\to+\infty$ 依概率。最后仍用二次迹收敛即得 (3)。对配分本身取期望只需将其置于任意固定倍数的二圈指数以上，保留概率趋一的事件。

所以要否定高斯极限，一个充分的检验是在 $b\|C\|=1$ 上控制去除二圈后的角密度幂。比如可在全盒用等概率 $1/(b\|G\|)$，由位置比较和位移计数 $\|G\|\asymp X$。尚缺这一步上界。这个检验使用真实抽中自旋的连续角密度，和[双层固定弱连接的极点](../../dimer-hit/deficit.md)有相同的二圈扣除。
