# 由分离横场小盒向热力学李杨边传递谱权

**研究定理，推导待复核。** 采用[正纵场里的横向探针](perpendicular.md)及其 (3) 的长度、场强条件。全格里只在有限点集 $A$ 上加横场，零点倒数平方 $s_{A,j}$ 对应测度 $\sigma_A=\sum_j s_{A,j}\delta_{s_{A,j}}$。$Q_L$ 为边长 $L$ 的立方体，$n=L/r$，$\lambda=\lim n^{-3}\sigma_{Q_L}$。下文估计不需要柱曲率，也不使用环面。它们将[周期盒的谱权估计](edge.md)所用的端点检测方法移到全格横场表上。

## 结论

有
$$
      A_*=\frac{\zeta^2}{\alpha_b^2+h^2}
                =\sup\operatorname{supp}\lambda,\qquad
      A_L=\max_j s_{Q_L,j}.
$$
对 $n$ 充分大，
$$
          \boxed{\qquad
              0\le A_*-A_L
                      \le C\,\frac{\log^4(2+n)}{n^2}.
                 \qquad}                                            \tag{1}
$$
若 $A_*\ge\eta>0$，则 $0<d\le\min(\eta/2,1/2)$ 时，
$$
          \boxed{\qquad
           \lambda([A_*-d,A_*])
                     \ge c_\eta\,\frac{d^{3/2}}{\log^6(2/d)} .
                 \qquad}                                            \tag{2}
$$
除 $\eta$ 外，常数只依赖[正场单位条件 (3)](perpendicular.md#结论)中的 $a,B$。特别地，**有限表的每个根都受真实热力学边约束**。这个方向不靠将测度弱收敛当作支撑收敛。

## 子盒控制最近根

记 $a_D=\max_j s_{D,j}$，空表取零，$A^\circ=\sup_D a_D=\lim_{L\to\infty} A_L$。后一个等号由平移不变和[逐根比较 (4)](perpendicular.md#对横向变量的稳定性和逐根比较)得到。先有 $A_*\le A^\circ\le B_0$，其中 $B_0\ge1$ 是该页 (8) 的一致上界。

对非空 $D$ 用
$$
          v=1+r^{-1}\sum_i\operatorname{diam}\operatorname{proj}_i D.
$$
在最长方向取前、后各四分之三作重叠子表 $D_1,D_2$，交为 $D_{12}$。如 $v$ 足够大，子径至多 $\rho v,\ \rho<1$，独有部分距离至少 $c v r$。由[正交场重叠比较 (7)](perpendicular.md#正交场的重叠比较)，对任意固定 $C_0>1$，有 $\epsilon,c>0$，使系数模之和至多 $C_0^{k+1}$、次数不超过 $k\le\epsilon v/\log(2+v)$ 的多项式 $P$ 满足
$$
       \left|\int P\,d(\sigma_D+\sigma_{D_{12}}
                             -\sigma_{D_1}-\sigma_{D_2})\right|
                           \le C e^{-c v}.                           \tag{3}
$$
确实每个次数 $j$ 的幂矩调用该式中第 $j+1$ 个幂和，且可取 $N=C v^3$。

设 $x=\max(a_{D_1},a_{D_2})$，$y=a_D$。在 (3) 取
$$
      P(s)=T_l(1+(s-x)/B_0)^2,\qquad
                 l=\lfloor\epsilon v/(2\log(2+v))\rfloor .
$$
$T_l$ 是第一类 Chebyshev 多项式。三项递推给固定的系数底数，先据此定 $C_0$ 再选 $\epsilon$。在 $[0,x]$ 上有 $0\le P\le1$，交集项非负。若 $y>x$，$P(y)\ge c e^{c l\sqrt{y-x}}$。因单个最靠近的根在 $\sigma_D$ 里至少有权 $y$，两份子测度总质量为 $O(v^3)$，得
$$
                    y e^{c l\sqrt{y-x}}\le C v^3.
$$
当 $y>v^{-2}$ 时取对数，另一种情形直接放大，均得
$$
               y\le x+C\,\frac{\log^4(2+v)}{v^2}.
$$
从任一大表沿较大子根递推，直至 $v\le n$，届时该表能放入 $Q_L$。此前各步径从末端往回至少按固定比例增长，误差之和至多 $C\log^4(2+n)/n^2$。故
$$
                 0\le A^\circ-A_L
                            \le C\log^4(2+n)/n^2 .                  \tag{4}
$$
尚需排除 $A^\circ>A_*$。

## 递增多项式与分层装箱

对 $[0,A^\circ]$ 上非负且不减的多项式 $P$，取固定底数 $C_0>1$，系数模之和至多 $C_0^{k+1}$，次数至多 $k\le\epsilon n/\log(2+n)$。则
$$
              \int P\,d\lambda\ \ge\
                 c n^{-3}\int P\,d\sigma_{Q_L}
                            -C e^{-c' n}.                          \tag{5}
$$
其中 $\epsilon$ 可按 $C_0$ 充分缩小。这里 $P$ 固定后要放任意多份小盒，不能付正比于所有小盒总体积的指数费用。

从 $L_0=L$ 起取
$$
             L_{j+1}=2L_j+(j+1)L,\qquad
                     2^j L\le L_j\le3\cdot2^j L .
$$
在 $Q_{L_{j+1}}$ 的八角放八个 $Q_{L_j}$，两两相距至少 $(j+1)L$，并记为 $D_j$。逐份合并，用 (3) 之前所引的重叠比较，每次交为空集，$N$ 至多 $C\,8^{j+1}n^3$，指数误差的衰减项至少为 $c(j+1)n$。放大系数的对数至多 $C(k+1)(j+1+\log(2+n))$。所以共同选好 $\epsilon$，有
$$
       \left|\int P\,d\sigma_{D_j}
                        -8\int P\,d\sigma_{Q_{L_j}}\right|
                                     \le C e^{-c'(j+1)n}.
$$
由于 $P\ge0$ 且不减，$sP(s)$ 不减。按逐根比较，左边第一份积分不超过 $I_{j+1}=\int P\,d\sigma_{Q_{L_{j+1}}}$。得到
$$
                  I_{j+1}\ge8 I_j-C e^{-c'(j+1)n}.
$$
除以 $8^{j+1}$ 后求和，利用 $L_j/2^j\to3L$ 和[齐次极限](perpendicular.md#齐次极限和真实支撑)，即得 (5)。留出的间隙逐代增长而总占比有界，使 (5) 在任意长的迭代中保留固定倍数。

## 递增的端点检测

令 $A=A^\circ\ge\eta>0$，$0<d\le\min(\eta/2,1/2)$。选择整数 $L$ 使
$$
           D d^{-1/2}\log^2(2/d)\le n
                         \le D d^{-1/2}\log^2(2/d)+1.
$$
固定常数 $D$ 充分大时由 (4) 得 $A_L\ge A-d/8$。需要一个满足 (5) 的多项式，在 $[0,A]$ 上从零递增至一，在 $[0,A-d]$ 至多 $\epsilon_1 n^{-3}$，而在 $[A-d/8,A]$ 至少 $1/2$。这里 $\epsilon_1>0$ 可预先任意取小。

用 $s=A-B_0(1-\cos\theta)$，$s\in[0,A]$ 对应 $0\le\theta\le\pi/2$ 的一段。令 $\theta_*$ 对应 $A-d/2$。取整数
$$
    q=\lceil C_*d^{-1/2}\rceil,\qquad
    l=\lceil C_{**}\log(2/d)\rceil,\qquad
    U(\theta)=\left|\frac{\sin(q\theta/2)}
                                      {q\sin(\theta/2)}\right|^{2l}.
$$
将 $U(\theta-\theta_*)+U(\theta+\theta_*)$ 写成 $s$ 的多项式 $W(s)$，再取
$$
                P(s)=\frac{\int_0^s W(v)\,dv}
                             {\int_0^A W(v)\,dv}.
$$
$W$ 非负，因为写回余弦之前为两个非负项。由 $2\theta^2/\pi^2\le1-\cos\theta\le\theta^2/2$，在两段 $[0,A-d]$ 和 $[A-d/8,A]$ 上两个角与 $2\pi\mathbb Z$ 的距离都至少 $c\sqrt d$。取 $C_*$ 充分大，则这两段上 $W\le 2\cdot4^{-l}$。在 $|\theta-\theta_*|\le1/(q\sqrt l)$ 上第一项有固定正下界，同时 $\sin\theta\ge c\sqrt d$，该角区间完整落在 $s\in[0,A]$。故分母至少 $c \sqrt d/(q\sqrt l)$。

偶三角多项式的 Fourier 系数有界，按 $T_j(1+(s-A)/B_0)$ 写回，系数模之和至多为次数上限 $k=l(q-1)+1$ 的固定指数，分母的倒数也能吸收在这个指数内。故 $C_0$ 可先固定再选 (5) 的 $\epsilon$。取 $C_{**}=C_{\epsilon_1}(1+\log D)$ 足够大，上述误差给所需的两段界。最后放大 $D$ 使 $k\le\epsilon n/\log(2+n)$，兼顾 (4) 的精度。于是 (5) 给
$$
  \lambda([A-d,A])
       \ge c n^{-3} A_L/2
                   - C e^{-c'n}-C\epsilon_1 n^{-3}
       \ge c_\eta n^{-3}.
$$
末步先取 $\epsilon_1$ 小，再取 $D$ 大。对任意 $A^\circ>0$ 可固定相应 $\eta$，再令 $d$ 任意小，故 $A_*=A^\circ$。当 $A^\circ=0$ 相等自动成立。由此得到 (1)、(2)。

## 极限的支撑

考虑任意满足 (3) 所引长度和场强条件的参数列。若相应的 $\lambda_j$ 弱收敛到 $\lambda_\circ$，则
$$
                \sup\operatorname{supp}\lambda_j
                        \longrightarrow
                      \sup\operatorname{supp}\lambda_\circ ,
$$
空测度的上端取零。沿任一端点收敛到 $s>0$ 的子列，对 $[s-d,s+d]$ 用 (2) 和闭集上半连续性，就得到极限测度在 $[s-d,s]$ 的相同类型下界。端点趋零时无需下界。

取 $h=0,\ r=\ell,\ \zeta=(\chi(b)\ell^3)^{-1/2}$，这里 $\ell=\max(1,\lceil1/m_{\rm ax}\rceil)$。上述结论和[换回磁压强单位的推导](edge.md#正质量缩放后无端点逃逸)证明该页 (5) 对所有正质量磁聚列成立，**无须柱曲率**。端点质量中的对数幂由三换为六，奇性仍使 $-d^2\Psi(\sqrt x)/dx^2$ 在负实端点发散。本页只对全格内施加横场的有限点集作逐根比较，未给无柱界时周期盒最近根的近似速度。
