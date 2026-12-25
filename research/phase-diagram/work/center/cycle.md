# 有横向二次势时单点谐波块平均的各阶矩

**研究推导，待复核。** 取[两种强度](sensitive.md)的偶周期三维易平面图。$h X+s(X^2+W^2)$ 为单点项，$0<h\le1$、$0\le s\le1$，$Y$ 为平面外一轴。记全图无记录的概率为 $\mu$，记
$$
    M=\mu X_i,\quad K_{ij}=\mu W_i W_j,\quad
       F_i=X_i^2-W_i^2,\quad G_i=W_i^2-Y_i^2 .
$$
下述矩估计保留了 $G$ 的对角小量。只在最后一步用红外界。无须对各个位置逐项假定高阶连通矩的符号。

## 有限图的一个系数估计

用 $z=U+\mathrm i T$，其中 $(U,T)$ 可分别取 $(W,Y),(X,W),(X,Y)$。在此平面上单点势等于非负 $U$ 场及非负二次项 $\lambda U^2$ 之和再加平面外的项，故给定外坐标后，所有 $z,\bar z$ 单项式的均值非负。这用圆周 Fourier 系数的非负性即可。另一方面二次项可以写作常数减其余坐标的非负二次式，所以[球面锥源定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)在这三种平面上都适用。特别对任意点列 $i_1,\ldots,i_n$，允许重合，逐项任取 $Z_a=z_{i_a}$ 或 $\bar z_{i_a}$，则
$$
        P(t)=\mu\exp\left(t\sum_a c_a Z_a\right)
$$
在 $c_a>0$ 时可由不在右半平面为零的实系数多项式局部一致逼近。确实可在所有点的 $U$ 上先补一个正数场，再用锥源多项式逼近，最后送这个正数到零；不必要求列表中每一个点都出现两种符号。逼近可取实系数，因为真实耦合、场及惩罚在 $T$ 同时反向下不变，锥源的单点逼近及施加的边微分、单点惩罚也保持此对称性。

写 $L=\mu\sum c_a Z_a$，$D=\mu(\sum c_a Z_a)^2$。有
$$
          P(t)\le \exp[Lt+(L^2+D)t^2/2]\qquad(t\ge0).
$$
对每个逼近先将常数项化为一，写为 $\prod_b(1+t\lambda_b)$，此处 $\Re\lambda_b\ge0$。若其一、二阶导数为 $L',D'$，则
$$
     \sum|\lambda_b|^2=2\sum(\Re\lambda_b)^2-\sum\lambda_b^2
                            \le (L')^2+D' .
$$
逐项用 $|1+t\lambda|^2\le\exp(2t\Re\lambda+t^2|\lambda|^2)$，再取极限即可。

令 $C_{ab}=\mu Z_a Z_b+(\mu Z_a)(\mu Z_b)\ge0$。代 $t=(L^2+D)^{-1/2}$，用正系数上界提取每一项两次，得到
$$
    0\le\mu\prod_a Z_a^2
      \le C_n\frac{(c^{\mathsf T}C c)^n}{\prod_a c_a^2}.
$$
$L^2+D=0$ 时令 $t$ 任意大。于是
$$
    \boxed{\qquad
        \mu\prod_a Z_a^2
            \le C'_n \sum_{\pi\in\mathfrak S_n}
                          \prod_a C_{a,\pi(a)} .
       \qquad}                                                     \tag{1}
$$
事实上给 $C$ 每项加 $\varepsilon>0$，取 $c_a=e^{x_a}$ 使 $c^{\mathsf T}C c-2\sum x_a$ 最小。加过正数的对角项保证最小值存在。求导见 $\operatorname{diag}(c) C\operatorname{diag}(c)$ 每行及每列之和均一。存在置换使选中的元素都至少 $1/(2n^2)$，因为每 $k$ 行至少要遇到 $k$ 个这样的列，否则总和至多 $k-1+1/2$，用 Hall 匹配定理即可。将此前右端用这组乘积控制，再送 $\varepsilon\downarrow0$ 即得 (1)。

## 块内的置换圈

$W,Y$ 时 $\mu W_i=\mu Y_i=0$，$\mu W_iW_j\ge\mu Y_iY_j\ge0$，前者由平面正系数，后者也可只用符号 Ising。记 $g_0=\mu G_i\ge0$，$A=\mu F_i\in[0,M^2]$。故 $W,Y$ 的 $C$ 有对角 $g_0$，非对角至多 $2 K_{i_a i_b}$。其余两种选择都可用对角 $2M^2+g_0$、非对角 $2M^2+2K_{i_a i_b}$，这是由[强平面同号荷的上界](product.md) $\mu(X_i X_j-W_i W_j)\le M^2$ 得到的。这里对角始终指列表的同一位置。

给任意非负权 $d_i$，总和一，记
$$
       \kappa(d)=\left(\sum_{ij}d_i d_j K_{ij}^2\right)^{1/2}.
$$
对任何固定整数 $k\ge1$，
$$
 \boxed{\quad
 \begin{aligned}
       \left\|\sum_i d_i G_i\right\|_{2k}
            &\le C_k [g_0+\kappa(d)],\\
       \left\|\sum_i d_i F_i\right\|_{2k}
          +\left\|\sum_i d_i X_i Y_i\right\|_{2k}
            &\le C_k [M^2+g_0+\kappa(d)] .
 \end{aligned}
 \quad}                                                            \tag{2}
$$
每种读数都由 $z_i^2$ 的实部或虚部给出。展开 $2k$ 次矩，应用 (1)。一个置换的不动点直接用对角界。一个长度 $b\ge2$ 的圈在位置上求和后，是将非对角上界矩阵左右按 $\sqrt{d_i}$ 加权后的 $b$ 次幂迹，至多为相应 Hilbert–Schmidt 范数的 $b$ 次幂。这给出 (2)。

三维最近邻模型中取 $d$ 是一个边长在 $1/r$ 至 $3/r$ 的长方体的归一指示，$0<r<1/2$。由[两种强度的低频估计](sensitive.md#低频)，$\kappa(d)\le Cr+o_V(1)$。又由[两个缺口的比较](deficit.md#单点下界留下的另一项)有 $g_0\le C\sqrt s+o_V(1)$。故对任何记录的后验均值，条件 Jensen 给出
$$
     \left\|\sum_i d_i\widehat G_i\right\|_{2k}
                \le C_k(\sqrt s+r)+o_V(1).
$$
同样的 $F$ 界要加 $C_k M^2$，在 $s=0$ 与 $M$ 小时这两个加数有所不同。

## 后验上尾

用[两次扫描](defer.md#两阶段的有效信息)的记录及条件，对单点 $Z_i=\widehat G_i+2\widehat Y_i^2$，有
$$
 \boxed{\qquad
   \mathbb E_\circ\big[
          \mathbf1_{\mathcal I}\mathbf1_{\{Z_i>p^{-\epsilon}\sqrt s+z\}}
                         \big]
              \le C_{\epsilon,\eta}p^{-\epsilon} b\,z^{-3}+o_V(1)
            \qquad (0<z\le1).
         \qquad}                                                   \tag{3}
$$
在无记号点、记号点处分别取 $b=p,v$，其余约定与所引文一致。在 $\widehat Y_i^2$ 上直接用该文 (4) 即足够。对 $\widehat G_i$ 可先放大到最终记录，再作边长 $1/r$ 至 $3/r$ 的分块。取 $r=c p^{\epsilon'}z$，$\epsilon'>0$ 比 $\epsilon$ 小足够多。低频按 (2) 的 $2k$ 次矩估计，取 $k\epsilon'$ 足够大即给 $O(p^2)$。高频按[带指示的平方误差](adaptive.md#用一份带指示的估计自举)中不带指示的高频熵试验，费用至多 $C p^{-\epsilon'} b/r+o_V(1)$。这里需要 $r\ge\sqrt b$，如果不成立，(3) 右侧已不小于一，可放大常数。将高频费用除以 $z^2$，各次幂损失吸入 $p^{-\epsilon}$ 即得。由此只须用 $Z_i$ 的一次矩和三次幂尾，而非按一般单点读数支付四次幂尾。
