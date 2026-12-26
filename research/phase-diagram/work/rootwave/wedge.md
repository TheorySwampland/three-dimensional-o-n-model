# 方盒斜坡的一块面片只付一份体化学势

研究推导，待复核。三维最近邻单位球面，$N\ge2$ 固定，$\beta$ 在任意正紧温区，$L$ 为充分大偶数，$V=L^3$，严格零场。选自旋内一张平面 $X,Y$，把第一格轴取作时间。记 $I_e$ 为相应的整数净流，$j_e=\beta(X_x Y_y-Y_x X_y)$ 为定向边 $e=(x,y)$ 的实角流。前者先给定平面外分量，再用条件圆周图的 Fourier 展开，后者在原自旋积分上读取。令 $g_\beta(\mu)$ 为[体化学势增压](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)，取
$$
             B_L=\inf_{0<\mu\le1}
                   \frac{g_\beta(2\mu)+L^{-1}}{\mu^2}.
$$
因 $0\le g_\beta(2)\le\beta(\cosh 2-1)$，有 $L^{-1}\le B_L\le C$。若 $\beta_L\to\beta$ 且 $m_*(\beta)=0$，则 $B_L(\beta_L)\to0$，由固定化学势时的压强连续及[剩余刚度与磁化同时消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)。

## 面片矩

取 $n=\lfloor L/64\rfloor$，用到零的周期距离定义
$$
      F(x)=\max(0,\min(1,2-|x|_\infty/n)).
$$
$F(x)-F(y)$ 非零的边按向外定向后分成六块。正第一轴一块为
$$
      S=\{(x,x+e_1): n\le x_1<2n,\ |x_2|,|x_3|\le x_1\}.
$$
各块上差都恰为 $1/n$，特别在棱角处保留并列最大值。置
$$
            J_S=\frac1n\sum_{e\in S} j_e,\qquad
            Q_S=\frac1n\sum_{e\in S} I_e .
$$
对任意固定 $p\ge1$，
$$
 \boxed{\quad
            \mathbb E |Q_S|^p\le C_p (L B_L)^{p/2}.
        \quad}                                                      \tag{1}
$$
允许平移、格轴置换和反射。若 $S_1,\dots,S_{2r}$ 为这样得到的两两边不交的面片，$r$ 固定，则
$$
 \boxed{\quad
           \left|\mathbb E\prod_{l=1}^{2r}J_{S_l}\right|
                            \le C_r (L B_L)^r .
        \quad}                                                      \tag{2}
$$
事实上对各面片分别作实转角偏移，配分比是净流的联合特征函数。在零处各求一次导数，没有同边接触项，故实角流乘积等于净流相应交矩的 $(-1)^r$ 倍。现在用 (1) 及 Hölder。没有将 (1) 直接用于单块实角流的平方。

## 逐时间层的化学势

给第 $t$ 组竖边中横截面子集 $A_t$ 施加实化学势 $\lambda$，其余不变。每个 $A_t$ 是空集或两边长度与 $L$ 可比的横向长方形。记 $P(\lambda)=\log\mathbb E\exp(\lambda\sum_{t,x\in A_t} I_{t,x})$。对 $|\lambda|\le2$，
$$
                 P(\lambda)\le V [g_\beta(\lambda)+C/L].            \tag{3}
$$
特别 $S$ 的每个时间层都符合该条件。使用方盒最大范数是为了避免在横向细分很多小块。

确实一层的竖边作用先按各点同时在该平面的整数荷分解，子集上的化学势将单边核的荷 $q$ 部分乘 $e^{\lambda q}$。因此各点张量积为正的迹类算子，再于两端各乘一半水平作用，仍为正的迹类算子 $T_{\lambda,A_t}$。这一结论不要求水平作用与各点分荷对易。按时间乘积取迹，以 Schatten 指数 $L$ 作 Hölder，
$$
        P(\lambda)\le \frac1L\sum_{t=0}^{L-1}
           \log\frac{\operatorname{Tr}(T_{\lambda,A_t}^L)}
                         {\operatorname{Tr}(T_{0}^L)} .
$$
只需估每个固定截面的项。

删去穿过 $A_t$ 边界的水平边，两个正算子只在两侧相差有界正乘子，乘子与逆的范数至多 $e^{C L}$，故两份对数迹的费用合计 $O(L^2)$。删后补集因子在比值中消去，$A_t$ 内正是统一化学势的自由横截面柱。令 $A=|A_t|$，$T_\lambda'$ 为此柱的单步转移。则
$$
        0\le\log\operatorname{Tr}((T_\lambda')^L)
                    -L\log\|T_\lambda'\|
               \le\log(\operatorname{Tr}T_\lambda'/\|T_\lambda'\|)
               \le C A .
$$
末式中迹按核的对角积分估，范数至少为零化学势的真空首值，因总零荷不变。由[横截面拼接 (5)](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)，
$$
          A^{-1}\log(\|T_\lambda'\|/\|T_0'\|)
                       \le g_\beta(\lambda)+C/L .
$$
具体可用相同长方形平铺更大横截面，切边密度为 $O(1/L)$。代回即得 (3)。

## 放大到固定化学势再缩回

对任意固定实边表 $a$，$P_a(t)=\log\mathbb E\exp(t\sum_e a_e I_e)$ 满足 $P_a(2t)\ge4P_a(t)$。在每份平面外记录上用[共同无向图 (1)](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)及 Cauchy，随后用四次幂的 Jensen 作环境平均。取 $a$ 为面片指示表，$D_\mu=(g_\beta(2\mu)+L^{-1})/\mu^2$。当 $0<|t|\le\mu$，取最小 $k$ 使 $2^k|t|\ge\mu$，由 (3)、偶性及凸性，
$$
                 P_a(t)\le4^{-k}P_a(2^k t)
                                    \le C V t^2 D_\mu .
$$
取 $t=(V D_\mu)^{-1/2}$，因 $D_\mu\ge L^{-1}/\mu^2$ 知 $t\le\mu$。两端符号都可用，给 $\sum_{e\in S}I_e$ 的各阶绝对矩上界 $C_p(V D_\mu)^{p/2}$。最后对 $\mu$ 取下确界再除以 $n^p$，得 (1)。
