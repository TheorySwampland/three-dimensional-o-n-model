# 插入一枚壳磁腿后的二阶传递

**研究推导，待复核。** 在[填满弱观测的球](filled.md)的假设下，设 $F$ 是真磁场的反号偶测试，$[F]$ 的径向投影在 $[0,\sigma)$ 消失，$\sigma>0$。令 $0<d\le s$，$s\lesssim r\le t/64$，$t\le 1/2$，记
$$
             \mathcal Z_t=\sigma(\Phi|_{B_{t/2}^c}),\qquad
             M_i=r^{-\alpha}\Phi(h_i),\qquad \alpha=3/2-\Delta .
$$
取一批壳窗 $h_i$，仍为半径 $d$、上界 $C d^{-3/2}$、有界交叠，支于 $B_{3r}\setminus B_{r/2}$，$s\le r/8$。或者在最后核心情形，支于 $B_{3r}$，$s\asymp r$ 且 $s\le r$。取 $F_s=\mathscr D_s F$，先设 $\|F\|_2=1$，$F$ 有界。则对每个 $\epsilon>0$，
$$
 \boxed{\quad
       U=\mathbb E[F_s M\mid\mathcal Z_t],\qquad
       \|U\|_{L^2(\ell^2)}\le C_\epsilon
                      (s/r)^{\sigma-\epsilon}(r/t)^\Delta .
       \quad}                                                       \tag{1}
$$
$U$ 有任意多坐标。若[外侧细分](rim.md#设置)所得 $\mathscr V$ 如前，$H(\mathscr V)\ge1$ 为任意固定多个该页允许的条件密度二阶矩的固定正幂之积，仍有
$$
       \limsup_{b\downarrow0}\|H U\|_{L^2(\ell^2)}
                   \le C_\epsilon(s/r)^{\sigma-\epsilon}(r/t)^\Delta .
                                                                    \tag{2}
$$
估计 (1) 也按二阶稠密性用于无界测试。

## 一端先传播

由[固定外部的条件重叠 (4)](../exit/pinning.md#送到一条子列的极限)，给定 $\mathcal Z_t$ 后，$M$ 的两份条件样本满足
$$
             \mathbb E[e^{A M\cdot M'}\mid\mathcal Z_t]\le C_A
                        \qquad(A>0).
                                                                    \tag{3}
$$
这是在以 $r$ 作单位的固定球中。亦有无条件版本。左边逐阶展开后各项均为条件矩张量的平方。故 $M$ 的条件二阶矩矩阵的 Hilbert–Schmidt 范数有共同上界，特别每个单位方向 $u\cdot M$ 有一致的条件二阶矩。各固定偶次矩同理。

令 $G=\mathbb E[F_s\mid\Phi|_{B_{r/2}^c}]$，最后核心情形取 $G=F_s$。则 $U=\mathbb E[GM\mid\mathcal Z_t]$，且 $\|G\|_2\le C(s/r)^\sigma$。在每个条件值取 $u$ 沿 $U$，Cauchy 得
$$
       |U|^2\le C\,\mathbb E[|G|^2\mid\mathcal Z_t] .
$$
因此 $\|U\|_2\le C(s/r)^\sigma$。$H$ 只读 $\mathcal Z_t$ 及独立私有噪声。按条件 Jensen 及[外侧平方权](rim.md#设置)有
$$
          \limsup_{b\downarrow0}\|H^p U\|_2\le C_p
                       \qquad(1\le p<\infty).
                                                                    \tag{4}
$$

## 另一端截断

记 $X,Z$ 为 $B_{4r}$ 内及 $B_{t/2}$ 外的真磁场，边缘为 $\mu,\nu$。如[真实端点核](lift.md#真实边缘的平方可积核)，由[径向迹](../stress/volume.md#薄环与全正时间的迹)，以 $v=8r/t$ 写联合密度
$$
      K_v=\sum_{\lambda\le L,j} v^\lambda a_{\lambda,j}(X)b_{\lambda,j}(Z)
                                 +E_L,\qquad
              \|E_L\|_{2,\mu\otimes\nu}\le C_L v^L .                \tag{5}
$$
其中和含常数。$L$ 待取任意大的固定数。每个 $a,b$ 有所有有限矩。

把 (5) 用于 $U$，低带项记 $U_0$。因 $F_s M$ 是奇的，非零低项均有 $\lambda\ge\Delta$。每个向量系数有
$$
                 |\mathbb E[F_s M a_{\lambda,j}]|
                            \le C_{L,\delta}(s/r)^{\sigma-\delta}
                       \quad(\delta>0).                              \tag{6}
$$
证明时取固定单位方向 $u$，只用 $u\cdot M$。按[谱带准备](band.md#带任意精度的准备)，对 $a=a_{\lambda,j}$ 取支于 $B_{4r}$ 外的普通测试 $A_h$，使
$$
            \|A_h\|_4\le C h^{-\lambda},\qquad
            \|\mathbb E[A_h\mid X]-a\|_4\le C h^J
$$
对任意给定的 $J$ 成立。具体作径向准备后反演，二阶误差由径向配对直接给任意幂，八阶由 $a$ 的有限矩及普通测试代价给 $O(h^{-\lambda})$，插值即足够。替换 $a$ 时用 $F_s$ 的二阶和 $u\cdot M$ 的四阶，误差 $O(h^J)$。替换后用 $G$ 代 $F_s$，得到 $C(s/r)^\sigma h^{-\lambda}$。取 $h=(s/r)^{\delta/(1+L)}$，再取 $J$ 足够大，得 (6)。核心情形直接用固定四阶。故
$$
          \limsup_{b\downarrow0}\|H^p U_0\|_2
               \le C_{L,\delta,p}(s/r)^{\sigma-\delta}v^\Delta .
                                                                    \tag{7}
$$
这里 $b_{\lambda,j}$ 与 $H$ 各有固定高矩，按 Hölder 即可。

## 余项只需一段任意大的幂

取 $U_1=U-U_0$。只用远端，可得
$$
                            \|U_1\|_2\le C_L v^{L/2} .                \tag{8}
$$

的确设
$$
     d\rho=|F_s(x)F_s(x') E_L(x,z)E_L(x',z)|
                            \,d\mu(x)d\mu(x')d\nu(z).
$$
由 (5) 对核的绝对值作 Hilbert–Schmidt 估计有 $\int d\rho\le C_L v^{2L}$，而
$$
          \|U_1\|_2^2\le\int |M(x)\cdot M(x')|d\rho,\qquad
          \int |M(x)\cdot M(x')|^2d\rho\le C_L .
$$
末式中以 $K_v+\sum |a_{\lambda,j} b_{\lambda,j}|$ 上盖 $|E_L|$。对固定 $z$，核 $|M(x)\cdot M(x')|^2$ 正定，各交叉项由各自平方项支付。$K_v$ 的平方项正是条件于 $Z$ 的两样本，用 Cauchy 和 (3) 的四阶项，代价至多 $C\mathbb E[F_s^2\mid Z]$。每个有限层的平方项用无条件 (3) 的八阶项和 $a_{\lambda,j}$ 四阶矩，再积 $b_{\lambda,j}^2$ 即可。故两式之间用 Cauchy 得 (8)。

由 (4)、(7) 和第一段的无权上界，对任意 $\delta>0$，稍减 (7) 中的 $\delta$ 再插值，有
$$
          \limsup_{b\downarrow0}\|H^2 U_1\|_2
                    \le C_{L,\delta}(s/r)^{\sigma-\delta} .
$$
将 (8) 取权重 $2\Delta/L$，其余权重用上式，$L\ge4\Delta$。先取 $L$ 足够大，再取 $\delta$ 足够小，保留 $(s/r)^{\sigma-\epsilon}$ 及恰好 $v^\Delta$。合并 (7) 即为 (1)、(2)。
