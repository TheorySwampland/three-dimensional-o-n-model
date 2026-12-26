# 二类探针同时递推与扫描前的二次谐波

**研究推导，待复核。** 沿用[精确坐标](../center/precise.md)的三维偶周期易平面图、单点测试族、$0<h\le1$ 及 $0\le s\le1$，$N\ge4$。写
$$
     M=\mu X_i,\qquad F_i=X_i^2-W_i^2,\qquad A=\mu F_i .
$$
先独立以概率 $p>0$ 读取各点精确 $Y$，$\max(h,s)\le p^\eta$，其中 $\eta>0$ 固定。再加入[普通二值组](../center/probe.md#记录)，强度合计 $c$，和只读 $F$ 的二值组，强度合计 $b$。给定自旋后各次记录独立。以帽号表示给定全记录后的均值，$V$ 表示体积。下文按固定各参数后送 $V$ 趋于无穷，允许 $h$ 在正紧区间中变动。

## 二类探针

记 $z_0=p+c$。若 $z_0+b\le1$，则对任何固定 $\epsilon>0$ 有
$$
 \begin{aligned}
  \mathbb E|\widehat U_i-\mu U_i|^2
      &\le C_\epsilon p^{-\epsilon}
           (\sqrt{z_0}+M^{2/3}\sqrt b+b^{2/3})+o_V(1),\\
  \mathbb E|\widehat F_i-A|^2
      &\le C_\epsilon p^{-\epsilon}
           (M^{4/3}\sqrt{z_0}+z_0^{3/4}+M^2\sqrt b+b)+o_V(1).
 \end{aligned}                                                       \tag{1}
$$
第一行中 $U$ 是任一普通测试。当 $b=c=0$ 且 $0<r\le1$，取垂直于常数的正交投影 $P$，满足 $P(-\Delta)^{-1}P\preceq Cr^{-2}I$，则
$$
 \boxed{\quad
     V^{-1}\mathbb E\|P\widehat F\|^2
         \le C_\epsilon p^{-\epsilon}
           \left(\frac{p^{3/2}}{r^2}+
                 \frac{pM^{2/3}}{r}+\frac{p}{r^{2/3}}\right)+o_V(1).
       \quad}                                                        \tag{2}
$$
与[分开二类强度](../center/sensitive.md#两种强度)时已做的有限次回代相比，这里要把 $b$ 强度对普通信号和对 $F$ 的代价同时估到收敛。

### 递推式

取 $0<\delta<\min(1/4,\epsilon/4)$，令 $z=p^{1-\delta}+c$。固定有限图、$p,h,s$，对不超过 $(c,b)$ 的两类强度和任意普通读数或 $F$ 本身，令 $T_U(z,b),T_F(z,b)$ 分别表示 (1) 左侧的上确界。各自的上界一与图无关。给定目标 $G=U,F$ 之一和尺度 $r$，记
$$
    (z',b')=
       \begin{cases}
          (z+r^2/4,b),&G=U,\\
          (z,b+r^2/4),&G=F .
       \end{cases}
$$
则
$$
       V^{-1}\mathbb E\|P\widehat G\|^2
         \le C_\delta r^{-2}
                  \{z T_U(z',b')+bT_F(z',b')+p(r^2+p)\}.             \tag{3}
$$
确实，另加一组强度 $r^2/4$ 的 $G$ 探针，按[精确坐标的链式计算 (3)](../center/precise.md#链式互信息中的精确坐标)先处理所有精确坐标，所需的误差只是普通测试中各阶幂的误差。普通二值组和 $F$ 二值组按[二值链式估计](../center/probe.md#新记录和旧记录的互信息)分别保留所读信号的后验误差。代入[高频熵试验](../center/probe.md#高频试验与自举)即得 (3)。

令 $P$ 为减去长方块平均的投影，块的边长均在 $1/r$ 至 $3/r$ 之间。离散 Poincaré 不等式保证所需的投影界。用[两类低频费用](../center/sensitive.md#低频)及平移不变性，得 $T_G(z,b)$ 至多为 (3) 的右侧加上
$$
         C L_G(r)+o_V(1),\qquad L_U(r)=r,\qquad L_F(r)=M^2r+r^2 .
$$

### 两个尺度

置
$$
 \begin{aligned}
      S_U&=\sqrt z+M^{2/3}\sqrt b+b^{2/3},\\
      S_F&=M^{4/3}\sqrt z+z^{3/4}+M^2\sqrt b+b,\\
      \rho&=\min\{\sqrt z/M^{2/3},z^{3/8}\}.
 \end{aligned}
$$
在 $z+b\le1$ 时有 $\rho\ge\sqrt z$，且 $M^2\rho+\rho^2\asymp M^{4/3}\sqrt z+z^{3/4}$。在 $G=U$ 时取 $r=K S_U$，在 $G=F$ 时取 $r=K(\sqrt b+\rho)$，这里 $K\ge2$ 充分大。只需处理 $z+b<\kappa_K$，其中 $\kappa_K>0$ 取到使两种 $r$ 都不超过一。各自有 $L_G(r)\le C K^2 S_G$，且 $r\ge K\sqrt{z+b}/2$。因此 (3) 的最后一项可并入 $C S_G$。

写 $S'_G=S_G(z',b')$。目标为普通信号时，$S'_U\le C r$，$S'_F\le C(M^{4/3}r+r^{3/2}+M^2\sqrt b+b)$。代入给
$$
           r^{-2}(z S'_U+b S'_F)\le C K^{-1/2} S_U ,
$$
因为 $S_U$ 分别不小于 $\sqrt z$、$M^{2/3}\sqrt b$ 和 $b^{2/3}$。目标为 $F$ 时，
$$
 \begin{aligned}
       S'_U&\le C(\sqrt z+M^{2/3}r+r^{4/3}),\\
       S'_F&\le C(S_F+M^2r+r^2).
 \end{aligned}
$$
于是
$$
           r^{-2}(z S'_U+b S'_F)
                 \le C(K^{-2/3}S_F+b).
$$
其中 $z^{3/2}/\rho^2$、$zM^{2/3}/\rho$、$z/\rho^{2/3}$ 均至多为 $C S_F$，按 $\rho$ 的两个分支直接代入。末项 $b$ 仍与 $S_F$ 同阶，要在递推时使用一个小幂。

对两个目标和所有 $z+b$ 取
$$
          \mathcal T=\sup_{G,z,b}
              \frac{\min(1,z+b)^\delta T_G(z,b)}{S_G(z,b)} .
$$
因 $z\ge p^{1-\delta}$，此上确界有限。在 $z+b\ge\kappa_K$ 上直接有常数界。在余下部分，取 $\kappa_K$ 还满足 $\kappa_K\le1/2$，则
$$
         \left(\frac{z+b}{z'+b'}\right)^\delta\le C K^{-2\delta}.
$$
所以 (3) 及低频费用给
$$
     \mathcal T\le C_{\delta,K}
                        +C_\delta K^{-2\delta}\mathcal T+o_V(1).
$$
取 $K$ 使第二项可吸收。这里固定 $p$ 后，使用的分块尺度离零有界，所有余项一致。由 $p^{1-\delta}\le z\le p^{-\delta} z_0$ 得 (1)。最后在 (3) 取 $G=F,b=c=0$，在 $T_U(z,r^2/4)$ 上代入 (1)，记住可先减小 $\epsilon,\delta$，即得 (2)。

## 扫描前的下尾

设 $u\downarrow0$，$A\ge c_*u^4$，$M\asymp u^a$，$1\le a\le2$，$p=u^b$，此处 $b$ 改为读取概率的指数，在固定正紧区间内。每点使用一份子信息 $\mathcal H_i$，可依赖 $i$，包含于全部精确记录与独立随机数所生的信息中。记 $A_i=\mathbb E(F_i\mid\mathcal H_i)$，$\mathbb E_\circ$ 表示平均点再取期望。则
$$
 \boxed{\quad
     \mathbb E_\circ\mathbf1_{\{A_i<A/2\}}
          \le C_\epsilon u^{d_A-\epsilon}+o_V(1),\qquad
      d_A=\min\{3b/2-24+4a,\ b-16+8a/3,\ b-40/3+4a/3\}.
     \quad}                                                         \tag{4}
$$
这可以直接用于[多次扫描](../center/sequence.md#第二种起始)的第一轮，先给各点预留独立的成功指标，实际扫描可能跳过部分点。

取 $r=u^{8-2a+\lambda}$，$\lambda>0$ 充分小。把全记录的 $\widehat F-A$ 分成分块平均和减去平均两项，再对每项分别给定 $\mathcal H_i$。低频处由[分组实根 (1)](group.md#标号及结论)及条件 Jensen，任一固定 $2l$ 阶范数至多
$$
         C_l(M\sqrt r+r)+o_V(1)
                           \le C_l u^{4+\lambda/2}+o_V(1).
$$
所以偏离 $A/4$ 的概率至多为 $C_l u^{l\lambda}+o_V(1)$。取 $l$ 足够大。高频处用 (2) 和条件 Jensen，平均平方除以 $(A/4)^2$，代入 $r$，得到 (4)，其中 $\lambda$ 及 (2) 的幂损失可先取到充分小。
