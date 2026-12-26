# 从圆周图邻边亏损到固定窗总变差

**研究推导，待复核。** 在[有限圆周图](deficit.md)上记实际角律为 $\lambda$，同强度全零角外界为 $\lambda_+$。固定有限内点集 $W$，取一棵连通 $W$ 的树 $T$，树边在 $W$ 内。设各树边的耦合至少为 $b>0$，接触 $W$ 的全部耦合之和至多为 $B$。记 $C_{ij}=\cos(\theta_i-\theta_j)$，$m_i=\lambda_+(\cos\theta_i)$，则存在只依赖 $|W|,b,B$ 的 $c,C>0$，使
$$
  \boxed{\quad
  \|\lambda_W-\lambda_{+,W}\|_{\rm TV}
       \le C\left[\sum_{ij\in T}(\lambda_+ C_{ij}-\lambda C_{ij})
                              +\sum_{i\in W}m_i\right]^c .
  \quad}                                                           \tag{1}
$$
只比较共同正交平均后的两份律时，可去掉单点项。这里借用[边能量识别](../../../ising-to-o-n/work/continuity/state.md#平移不变-gibbs-态)的双角正性，将有限批边**增强**。所用的树只需连通，不要求有单位方格。

## 一次同时增强

写 $L$ 为全部内边和外边的耦合。对 $a\in T$，置 $D_a(L)=\lambda_+ C_a-\lambda C_a$，$d=\sum_{a\in T}D_a(L)$。固定非树边耦合，$D_a$ 乘两份未归一配分 $Z_+,Z$ 后，是树边耦合的非负系数级数。这由[逐荷比较 (2) 的双角证明](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)逐项得到。对 $0\le t\le1$，将各树边同时增大 $t$，所得表为 $L(t)$。另以 $L'$ 在树边取 $L'_a=L_a(t)^2/L_a$，非树边不改。非负级数的 Cauchy 不等式给
$$
    (Z_+ Z D_a)(L(t))
       \le \sqrt{(Z_+ Z D_a)(L)\,(Z_+ Z D_a)(L')} .
$$
两配分在这些表间都只差固定倍数，$D_a(L')\le2$，故 $D_a(L(t))\le C\sqrt d$。沿 $t$ 积分两份对数配分的导数差，再取指数，得到
$$
        0\le(\lambda_+-\lambda)\exp\left(\sum_{a\in T}C_a\right)
                                                           \le C\sqrt d .
                                                                    \tag{2}
$$

## 各种荷的符号相同

任意 $W$ 上的整数荷 $k$ 满足
$$
          |\lambda(e^{\mathrm i k\cdot\theta})|
                        \le\lambda_+(e^{\mathrm i k\cdot\theta}) ,
$$
因此每一种荷的实部差都非负。总荷为零时，可在 $T$ 上逐边送整数流 $m_a$ 使散度为 $k$，且 $|m_a|\le |k|_1$。于是 (2) 中这一荷的 Fourier 系数至少为
$$
      \prod_{a\in T} I_{|m_a|}(1)
         \ge \prod_{a\in T}\frac{2^{-|m_a|}}{|m_a|!}
         \ge \exp[-C(1+|k|_1)\log(2+|k|_1)] .
$$
故可由 (2) 单独上估其对应的实部差。若 $|z|\le r\le1$，则 $|z-r|^2\le2(r-\Re z)$。从而对所有中性荷有
$$
        |(\lambda_+-\lambda)e^{\mathrm i k\cdot\theta}|
            \le C d^{1/4}\exp[C(1+|k|_1)\log(2+|k|_1)] .           \tag{3}
$$

非中性荷只需上估全零角值。由[单次反射耦合](../../../ising-to-o-n/work/continuity/mirror.md)，将全零外角换成任意一个共同外角时，$i$ 点方向的平均弦长变化至多 $2m_i$。对共同外角取均匀平均后，所得荷矩为零。按逐因子望远镜相减，原矩的模至多 $2 |k|_1\sum_{i\in W}m_i$。若只比较共同正交平均后的两律，非中性荷在两侧都为零。

## 截断

给定 $W$ 外的全部方向，两图各自在 $W$ 上的密度是总强度至多 $B$ 的作用指数除以其积分。Taylor 展开到第 $l$ 项，只出现 $|k|_1\le2l$ 的荷。因此对两律及它们的任意外角混合，$|k|_1>2l$ 时单个系数的模均至多 $e^{2B}B^{l+1}/(l+1)!$。对每个 $k$ 单独取 $l=\lfloor(|k|_1-1)/2\rfloor$，于是 $|k|_1>M$ 的系数绝对值之和至多 $C\exp[-c_0M\log(2+M)]$。

写 $u=d+\sum_W m_i$。由 (3) 及非中性估计，低频系数差的绝对值之和至多 $C u^{1/4}\exp[C_0M\log(2+M)]$，这里只需考虑 $0<u<1$。取 $M\log(2+M)$ 与充分小的固定倍数的 $\log(1/u)$ 同阶，即得 (1)。$u=0$ 用每个荷的等号。对于外角混合，若每份外角的强度表相同，可先对固定外角使用 (1)，再由总变差的凸性和 $c\le1$ 时幂的凹性求平均。

## 上界的外场可更强

(1) 和[圆周二点亏损 (1)](deficit.md)还允许比较图的外场强度增加。具体地，实际图的内点 $i$ 有实向量场 $h_i$，比较图沿首轴有 $H_i\ge|h_i|$，两图内边相同。总强度上界 $B$ 对两图都取。作双角变换，将两份角写成 $a-b,a+b$。写 $v(a)=(\cos a,\sin a)$，则两场项之和为
$$
       v(a_i)^{\mathsf T}
         \begin{pmatrix}H_i+h_i^1&h_i^2\\ h_i^2&H_i-h_i^1\end{pmatrix}
             v(b_i).
$$
中间矩阵半正定，故能分解成若干 $f(a_i)f(b_i)$ 的和。双角证明的逐项平方和非负性原样成立，包括任意荷上界和 (2) 用的非负系数。

再看[径向比较](deficit.md#按配分比停下)。内点配分导数中的外场项仍由较强的同向场上估。两式相减时，外端结束项在几何平均配分以外为
$$
      \frac{q_j}2
      \left[ H_i\langle v_j^1\rangle_{+,t}
                         -h_i\cdot\langle v_j\rangle_t\right].
$$
由单点上界，它仍至多是比较图相应外端项的两倍。内部结束项及门槛完全不改，故二点亏损的上界使用原图 $K$ 与较强同向图的 $m$ 即可。
