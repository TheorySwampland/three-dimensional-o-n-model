# 穿过一条孤立慢轴时的速度积分

**实变量引理，研究推导待复核。** 给定 $1/2<\theta<1$。考虑一列有限闭区间 $[0,L]$，$L$ 没有共同上限。$W$ 为实向量，$D$ 为实对称矩阵，均绝对连续。设 $H\to\infty$，
$$
    f(t)=(H+t)^{-8}+(H+L-t)^{-8},\qquad
             \max |W|=M\longrightarrow0 ,
$$
且几乎处处
$$
    |W'+D W|\le C(|W|^{1+\theta}+f),\qquad
                         \|D'\|\le C(|W|+f).                       \tag{1}
$$

## 结论

设全段上的 $D$ 在某个固定对称矩阵 $D_0$ 的充分小邻域内。

* 若 $D_0$ 可逆，$\int |W|=o(1)$。
* 若 $D_0$ 的核为一维，取单位核向量 $e$。则
$$
              \int |W|\le 2\left|\int e\cdot W\right|+o(1).
                                                                    \tag{2}
$$
邻域可依赖 $D_0$，不依赖长度。若 $D$ 在全段上一致趋于 $D_0$，上式中的二可换为 $1+o(1)$。只用实变量估计，不限制大特征值的符号。

## 标量的两头误差

[标量速度引理](../comparison/stop.md)的结论仍适用于
$$
       |g'+d g|\le C(|g|^{1+\theta}+f),\qquad |d'|\le C(|g|+f).
                                                                    \tag{3}
$$
说明所需改动。朝近端估计中，保持 $u=|g|\le C_2 p^{-7}$ 的临时上盖。对数积分因子多付
$C\int u^\theta\le C C_2^\theta H^{1-7\theta}/(7\theta-1)=o(1)$，故[引理 (4)](../comparison/stop.md#朝近端估计)仍成立。朝另一端先走稳定段时，将 $Cu\le1/(4p_0)$ 改成 $Cu^\theta\le1/(4p_0)$，因 $u=O(p_0^{-7})$，仍严格保持。于是
$$
                     \int |g|\le\left|\int g\right|+O(H^{-6}).
                                                                    \tag{4}
$$
此处只用 $7\theta>1$。

## 谱隙外的两向控制

取 $D_0$ 各正、负及零谱簇。将相邻矩阵的三份正交投影分别作用到各簇原来的固定正交基，再在每簇用 Gram 逆平方根正交化。得到光滑正交标架，导数上界为 $C\|D'\|$，因围道距谱有固定正余量。空簇略去。记正负两簇的分量合为 $F$，零簇有一维时记分量为 $g$，其根为 $d$，无零簇时 $g=0$。标架微分给 $O((|W|+f)|W|)$，可并入 (1) 的误差。

正簇从左向右，负簇从右向左，各自齐次解范数以 $e^{-c|s-t|}$ 控制，这是沿解对平方范数求导的结果。故写 $l(t)=\min(t,L-t)$，有
$$
 \begin{aligned}
   |F(t)|&\le 2M e^{-c l(t)}+
          C\int_0^L e^{-c|s-t|}(|W(s)|^{1+\theta}+f(s))\,ds,\\
   |g'+dg|&\le C(|W|^{1+\theta}+f).
 \end{aligned}                                                       \tag{5}
$$
取 $0<\eta<c/4$，再缩小矩阵邻域使 $|d|\le\eta/8$。写 $[u](t)=\sup_s e^{-\eta|s-t|}|u(s)|$。有 $[f]\le C f$，因 $(H+s)/(H+t)$ 及其倒数至多 $1+|s-t|$，右端项同理。对 $F$ 用 (5)，对 $g$ 从 $t$ 直接积分到任一 $s$，得
$$
 \begin{aligned}
  [F](t)&\le 2M e^{-\eta l(t)}+C M^\theta[W](t)+C f(t),\\
  [g](t)&\le |g(t)|+(1/8+C M^\theta/\eta)[W](t)+C_\eta f(t).
 \end{aligned}
$$
因 $[W]\le [F]+[g]$，吸收后
$$
              [W](t)\le C_\eta(|g(t)|+M e^{-\eta l(t)}+f(t)).
$$
代回 (5)，用 $(1+\theta)\eta<c$，有
$$
 |F(t)|+|g'(t)+d(t)g(t)|
     \le C\big(|g(t)|^{1+\theta}+\widetilde f(t)\big),\qquad
 |d'(t)|\le C\big(|g(t)|+\widetilde f(t)\big).                      \tag{6}
$$
这里 $\widetilde f$ 只将 $H$ 换成 $\min(H,M^{-1/8})\to\infty$，即可吸收 $M e^{-\eta l(t)}$。$M=0$ 时结论直接成立。

无零簇时对 $F$ 的积分已给第一项。有零簇时 (4) 适用，且 $\int|F|\le C M^\theta\int|g|+o(1)$。标架的慢向量与 $e$ 的距离可先定在 $1/10$ 以内，故
$$
        \left|\int g\right|\le
        \left|\int e\cdot W\right|+\tfrac1{10}\int|g|+\int|F|.
$$
结合 (4) 及 $|W|\le |g|+|F|$ 即得 (2) 和所述加强。
