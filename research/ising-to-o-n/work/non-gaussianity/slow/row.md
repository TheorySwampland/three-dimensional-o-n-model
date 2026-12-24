# 弱终端分布和两种访问矩阵

**有限图推导，待复核。** 取任一零场铁磁 XY 图，允许实际平方振幅 $0<a_i\le1$，边耦合已经乘 $\sqrt{a_i a_j}$，$z_i=\sqrt{a_i}e^{\mathrm i\theta_i}$。两种访问均使用同一张角图。前一项使用[双副本开迹](../../ising-i/trace.md#结论)，后一项使用[单副本实际时间](../traceaxis/active.md#普通链的绝对时间)。令
$$
 \begin{aligned}
      V_{ij}&=\langle z_i\bar z_j\rangle,\qquad
      H_i(g,h)=\langle z_i^2\bar z_g\bar z_h\rangle,\\
      P_i&=V(i,f),\quad m_i=V(i,w),\quad W=V(w,f)>0,\qquad
      \nu_i=f_i m_i/W .
 \end{aligned}
$$
$f,w$ 非负，允许 $w$ 任意弱。$\nu$ 是 $w\to f$ 桥的实际终点分布。下文的矩阵以 $f_i>0$ 的位置为指标，此时 $P_i>0$。若有零振幅，先删去相应点。

## 双副本给终端集的限制

取转移矩阵和不变测度
$$
       K_{ij}=\frac{V_{ij} f_j}{P_i},\qquad
              \pi_i=\frac{f_i P_i}{V(f,f)} .
$$
任意 $h_i\ge0$ 都有
$$
       \boxed{\quad
             \left(\sum_i\nu_i h_i\right)^2
                        \le 4\sum_i\nu_i h_i (K h)_i .
           \quad}                                                  \tag{1}
$$
确实在双副本开迹上，首尾按 $w_x\sqrt{a_x},f_y\sqrt{a_y}$ 加权后按 $W$ 归一。其访问 $i$ 的概率等于 $m_i P_i/(a_i W)$，同时访问 $i,j$ 的概率至多
$$
          2 V_{ij}(m_i P_j +m_j P_i)/(a_i a_j W).
$$
对访问指示加权 $a_i f_i h_i/P_i$ 后求和，二阶矩不小于均值平方，即得 (1)。这里毋须任一行有逐点正下界。$K$ 关于 $\pi$ 可逆，但 $\nu$ 一般不是不变测度。

对任意子集 $D$ 及 $p_i(D)=V(i,f\mathbf1_D)/P_i$，有
$$
       \nu(D)^2\le4\sum_{i\in D}\nu_i p_i(D),\qquad
       \nu(D)\le 4\sup_{i\in D}p_i(D).                             \tag{2}
$$
若 $\nu(D)\ge\delta>0$，在 $D$ 内就至少有 $\delta^2/8$ 的 $\nu$ 质量满足 $p_i(D)\ge\delta/8$。反过来，对任意 $E$ 有
$$
   \left(\sum_{i\in D}\nu_i\,\frac{V(i,f\mathbf1_E)}{P_i}\right)^2
             \le4\nu(E)
                      \sum_{i\in D}\nu_i\,
                            \frac{V(i,f\mathbf1_D)}{P_i} .          \tag{3}
$$
这里对 $E$ 的下标不作不交要求。在双副本开迹上改用终端 $f\mathbf1_E$，访问权仍为 $a_i f_i/P_i$ 于 $D$，其余为零。总质量现在是 $\nu(E)$，一访给左端开根的量，二访上界把 $V(j,f\mathbf1_E)$ 放大到 $P_j$ 后即得 (3)。例如 $p_i(E)\ge c$ 于 $D$，便有 $\nu(D)\le 4c^{-2}\nu(E)$。取 $f=\mathbf1_{D\cup E}$ 时只需在 $D$ 上控制跨行相对内行的大小。

## 单副本中的小行

对任何非负速率 $v$，支在 $\{f>0\}$，有
$$
       \frac1W\int T(v)\,d\mu_{w,f}
              =\frac1{2W}\sum_i v_i H_i(w,f)
              \le 2\sum_i \nu_i\,\frac{v_i P_i}{f_i}.              \tag{4}
$$
这里最后一步只用[四标签三角](../../large-charge/labelexchange.md#三角不等式)对相同两根 $z_i$ 腿的上界。特别在 $f$ 为 $C$ 上的均匀概率时，$D=\{i\in C:P_i\le \epsilon m/|C|\}$ 对时间 $T(D)/m$ 的贡献至多 $2\epsilon\nu(D)$。时间乘在桥上，不限制该桥真实终点属于 $D$。

若 $f=\mathbf1_C$，还可以读出一个有方向的非负矩阵
$$
     Q_{ji}=\frac{H_i(j,f)}{2P_j},\qquad
                  R_i=\frac{H_i(f,f)}{2P_i}\qquad(i,j\in C).
$$
$Q_{ji}$ 是 $j\to f$ 概率桥在 $i$ 的平均实际时间。对任一 $D\subset C$，
$$
        \sum_{j\in C}P_j Q_{ji}=P_i R_i,\qquad
        \|Q_{D,D}\|_{\ell^1(P)\to\ell^1(P)}\le\sup_{i\in D}R_i .
                                                                    \tag{5}
$$
第一式只对 $j$ 求和，第二式用非负性。由[一访型在核上半负](../traceaxis/active.md#一访的矩阵)，
$$
              \frac1W\int T(D)\,d\mu_{w,f}
                          \ge\tfrac12\sum_{i\in D}\nu_i R_i .        \tag{6}
$$
确实取 $u=w-f m_i/P_i$，在 $H_i(u,u)\le0$ 中舍去非负的 $H_i(w,w)$ 即得。

所以 $R_i$ 既是 (6) 中的点态下界系数，也给出 (5) 中的精确加权列和。不过 $Q^k$ 每次使用同一张新图，实际桥每次继续时已扣掉前段时间，不能直接用 (5) 支付高次访问。上节的 (1)–(3) 只约束普通终端分布，并未将双副本开迹当作单副本的实际步列。
