# 一组近邻键控制任意中性荷的场增量

考虑铁磁单位圆自旋，非负纵场 $h$，记 $C_p=\cos(p\cdot\theta)$，$p$ 为整数荷。在同一张图上置
$$
 \Delta_p=\langle C_p\rangle_h-\langle C_p\rangle_0.
$$
对有向边 $e=(i,j)$ 用 $e$ 兼记荷 $\delta_i-\delta_j$。以下比较允许把很远的两条边同时用入，并不要求它们之间有短路。它只计算实现 $p$ 需要的边数。场强趋零时，可以同时控制越来越大的荷。本文为研究推导。

## 有限图局部增强

设 $E$ 为 $m\ge1$ 条不同底边，其耦合都在固定区间 $[a,b]\subset(0,\infty)$。若 $p$ 由这些边的有向差相加得到，边 $e$ 用 $k_e\ge1$ 次，$\ell=\sum_{e\in E}k_e$，则对任意实数 $q\ge2$ 有
$$
 \boxed{\quad
 0\le \Delta_p
 \le C_{a,b}^{\,\ell}
       \left(\frac q{\log q}\right)^{\ell-1}
       \left(\prod_{e\in E} k_e!\right)
       \left(\max_{e\in E}\Delta_e\right)^{1-1/q} .
 \quad}                                                               \tag{1}
$$
常数与图的大小、场强及其支撑无关。若右端所有单边增量均为零，(1) 给出任意这样的 $\Delta_p=0$。同一比较也适用于只把一组非负场逐点加强到另一组非负场。

记 $D=\sum_{e\in E}C_e$。给 $E$ 上全部耦合增加 $t$，其余不变，记配分函数为 $Z_h(t),Z_0(t)$，$V(t)=Z_h(t) Z_0(t)$，用 $\Delta_e(t)$ 表示新的场增量。由[混合角展开](donor.md#保留供体差的-gram-矩阵)，$V(t)\Delta_e(t)$ 关于各边耦合有非负系数幂级数。实际只用同一角差的正弦在两层上的平方展开。令 $t=a\log(q)/q$，$c=b(q-1)$。对每个 $J\in[a,b]$ 和 $0\le s\le t$，
$$
 J(1+s/J)^q\le Jq\le J+c .
$$
逐系数 Hölder，使用 $V(s)\ge V(0)$ 和 $V(c)/V(0)\le e^{2mc}$，得
$$
 \Delta_e(s)
 \le \frac{[V(0)\Delta_e]^{1-1/q}
             [V(c)\Delta_e(c)]^{1/q}}{V(s)}
 \le 2e^{2bm}\Delta_e^{1-1/q}.
$$
因此
$$
 \log\frac{\langle e^{tD}\rangle_h}{\langle e^{tD}\rangle_0}
   =\int_0^t\sum_{e\in E}\Delta_e(s)\,ds
   \le 2tm e^{2bm}\left(\max_{e\in E}\Delta_e\right)^{1-1/q}.
$$
比值的分子至多 $e^{tm}$，于是两期望之差至多为右端再乘 $e^{tm}$。另一方面，按[局部扰动中的谐波提取](../infrared/neutral.md#从局部扰动到谐波)，$e^{tD}$ 的余弦展开全为非负系数，$C_p$ 一项系数至少 $(t/2)^\ell/\prod k_e!$。对每项取场增量仍非负，保留这一项即得 (1)。

同样的方法允许 $E$ 上每条边换成别的整数荷余弦，只需它们出现在 Hamiltonian 的指数里且有正耦合下界。这个证明没有把三个独立正弦的乘积替换成单个正弦。这里利用的是仅有一次场差，可以先对增强后的压强作一次积分。

## 假设温带内的距离

取三维最近邻模型的自由极限，$\beta_\chi<\beta<\beta_m$。记 $h_n=2^{-n}$，$M=M_\beta(h)$，$\Delta=\Delta_{e_1}$，$l(p)$ 为用近邻有向差实现 $p$ 的最小步数。对几乎每个这样的 $\beta$，每个固定整数 $l\ge1$ 均有
$$
 \boxed{\quad
 \sum_{n\ge2}\left(\frac{\log n}{n}\right)^{l-1}
   \frac{\sup_{l(p)\le l}\Delta_p(h_n)}{M_\beta(h_n)^4}<\infty .
 \quad}                                                               \tag{2}
$$
此外对每个 $\epsilon>0$ 和固定 $m_0\in\mathbb N$，存在 $c=c(\beta,\epsilon,m_0)>0$，当 $h$ 充分小时，
$$
 \boxed{\qquad \Delta_p(h)\le h^{1-\epsilon}M_\beta(h)\qquad}              \tag{3}
$$
对下列两类 $p$ 同时成立。

* 有长度至多 $c\log(1/h)$ 的实现，每条底边使用至多 $m_0$ 次。
* 有长度至多 $c\log(1/h)/\log\log(1/h)$ 的实现，不限制重复次数。

特别地，对 $|x|_1\le c\log(1/h)$ 的全部位移，点积增量都满足 (3)。对几条相隔任意远的近邻键也能统一使用这一结论，限制的是所选实现的总长度。

证明 (2) 时在 (1) 取 $q=n$，用 $\Delta^{1-1/n}\le C(\Delta+h_n^2)$，分别按 $\Delta\ge h_n^2$ 和相反情形即可。固定 $l$ 时阶乘积有界，三维自由极限中各近邻的增量相同。结合[四次方的温度积分](donor.md#倒数和转为场强可和性)及 $M\gtrsim h^{1/3}$ 得 (2)。

为证 (3)，在候选带内给定任一闭温区，由[压强温度积分](../lee/pressure.md#压强预算)对 $\log P_\beta(h_n)$ 的应用，有 $\int \Delta(h_n)/(h_n M_\beta(h_n))\,d\beta\le C(n+1)$。因此几乎处处 $\Delta(h_n)\le C_\beta n^3 h_n M_\beta(h_n)$，可对 $n^3$ 门槛用 Markov 后求和。用场单调性及 $M(2h)\le 2M(h)$，写 $L=\log(1/h)$，有
$$
 \Delta(h)\le C_\beta L^3 hM .
$$
给定长度 $\ell\le cL$ 的实现，在 (1) 取 $q=L/\ell$，可设 $c<1/3$，零荷直接略去。因 $M\ge c' h$，
$$
 \Delta_p(h)\le C_\beta L^3 hM
    \exp\!\left[C_\beta\ell+\ell\log(L/\ell)+\sum_e\log(k_e!)\right].
$$
第一类中阶乘和至多 $\ell\log m_0$，第二类至多 $\ell\log\ell$。各自先取 $c$ 充分小，再取 $h$ 充分小，给出 (3)。对闭温区作可数穷竭即可。该方法的增强代价仍随距离至少按指数估计，未能把 (3) 推进到场的幂次长度。
