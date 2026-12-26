# 单轴估计中的正权和真实过点项

研究推导，待复核。任意有限铁磁单位球面图，$N\ge2$，边强 $J_{ij}\ge0$。在实场 $\sum_i h_i X_i$ 下取 $h_i\ge0$。选一处 $i$，写
$$
 q_i=X_i^2,\quad
 U_i=\sum_j J_{ij}s_i\cdot s_j,\quad
 V_i=U_i+h_i X_i,\quad M_i=\langle X_i\rangle_h,\quad
 C_2(i)=\langle X_i^2-Y_i^2\rangle_h\quad(Y\perp X).
$$
$T_i$ 为实际配对图上经过 $i$ 的不同场路数，见[过点与边缘密度](../neutrality/thermal.md#边界密度)。$\lambda_h$ 为真图下单轴平方表 $q$ 的律。给定表后使用边强 $J_{jk}\sqrt{q_j q_k}$、场 $h_j\sqrt{q_j}$ 的 Ising 图，写
$$
      L_i^h(q)=\mathbb E\left[X_i\left(h_i+\sum_j J_{ij}X_j\right)
                                    \ \middle|\ q\right].
$$
这里 $L_i^0$ 只把条件号图中的场关掉。下文 $\Delta$ 为实场减零场。

## 可调的单轴函数

令 $\nu=\operatorname{Beta}(1/2,(N-1)/2)$ 为单球平方律。取多项式 $\phi$，令
$$
 \begin{aligned}
    w(q)&=q\phi(q),\qquad \nu w=1,\qquad
    W_n=\frac{\nu(q^n w)}{\nu(q^n)},\\
    b_\phi(q)&=(1-Nq)\phi(q)+2q(1-q)\phi'(q),\\
    H_i^\phi(q)&=b_\phi(q_i)+\phi(q_i)L_i^0(q).
 \end{aligned}
$$
$\phi$ 可以严格正。则有
$$
 \boxed{\begin{aligned}
     \Delta\langle V_i\rangle
       &= (\lambda_h-\lambda_0) H_i^\phi
           +\lambda_h\left[\phi(q_i)(L_i^h-L_i^0)\right]\\
       &\quad+\sum_{n\ge1}\Pr_h(T_i=n)(2n+B_{2n})(1-W_n).
 \end{aligned}}                                                     \tag{1}
$$
$B_{2n}\ge0$ 是[固定星的径向系数](../neutrality/coefficient.md#根处系数)，在 $N\ge3$ 时还有 $B_{2n}\le\sum_j J_{ij}$。对 $\phi\ge0$，第一行的第二项逐表非负，由条件符号 Griffiths 得到。

为证明，取 $p(t)=t\phi(t^2)$。球面切向量场 $p(X_i)\nabla X_i$ 的散度为 $b_\phi(q_i)$。因而
$$
       \lambda_h\left[b_\phi(q_i)+\phi(q_i)L_i^h\right]
                    =\langle w(q_i) V_i\rangle_h .
$$
零场时 $U_i$ 给定 $s_i$ 的均值为常数，故 $\lambda_0 H_i^\phi=\langle U_i\rangle_0$。实场时先配完 $i$ 以外各点。只看偶测试，$T_i=n$ 这一项在本点为 $q_i^n$ 乘球面先验。把入射边和本点场同乘 $e^\tau$ 后在零处微分，分子多出 $V_i$，每个系数按所引星形公式乘 $2n+B_{2n}$。这里也可直接用未配至根的段计数，$2n$ 是从根到场的段数，其余回到根的段各给两次入射。$B_0$ 是把根固定到垂直方向后的入射均值，至多是入射强度和，且 $B_{2n}\le B_0$。这就证明 (1)。若用星形公式的 $N\ge3$ 版本，$N=2$ 时相同系数结论直接由根外配对得到，这里只需其非负性。

## 保留几乎所有过点次数

固定任意 $0<\epsilon<1$，可取仅依赖 $N,\epsilon$ 的多项式及常数 $c,C>0$，使
$$
               c\le\phi\le C,\qquad
               W_0=1,\qquad 0\le W_n\le\epsilon\quad(n\ge1).
$$
取 $\phi_p=(1-q)^p/\nu(q(1-q)^p)$，则 $W_1=3N/(N+2+2p)$，且
$$
            W_{n+1}/W_n=
               \frac{(3+2n)(N+2n)}{(1+2n)(N+2p+2+2n)} .
$$
$p\ge N-1$ 时比值不超过一。取充分大的 $p$ 再混入充分小的固定份额的常数 $N$，因后者所有 $W_n$ 至多 $N$ 即得。由 $C_2(i)=\mathbb E_h[T_i/(N/2+T_i)]$，
$$
 \boxed{\quad
     \Delta\langle V_i\rangle
        \ge (\lambda_h-\lambda_0)H_i^\phi+
             c\,\lambda_h(L_i^h-L_i^0)+(1-\epsilon)(N+2)C_2(i).
       \quad}                                                       \tag{2}
$$
这里的 $N+2$ 用 $n\ge1$ 时 $2n\ge(N+2)n/(N/2+n)$。即使温度不变，平方表分布也会随外场改变。式 (2) 没有控制首项的负部。

## 另一种选择保留星能量估计

取 $p=N-1$ 时 $W_1=1$，所有 $W_n\le1$。还可以在保持 $W_1=1$ 的同时使 $\phi$ 一致严格正并使 $n\ge2$ 时 $W_n<1$。例如从 $\phi_{N-1}$ 出发，先取常数 $N$ 与 $\phi_N$ 的一个凸组合使 $W_1=1$，再混入极小份额的该组合。$W_2(\phi_{N-1})<1$ 且以后不增，所有组合的 $W_n$ 一致有界，故可一次选定份额。

对于任一满足 $W_0=W_1=1$ 的固定多项式，在零场下定义只用实际坐标的
$$
        F_i^\phi=b_\phi(q_i)+\phi(q_i)X_i\sum_j J_{ij}X_j.
$$
对任意固定轴 $Z$ 的单分量二点有
$$
   \operatorname{Cov}_0(F_i^\phi,Z_a Z_b)
      =\operatorname{Cov}_0(U_i,Z_a Z_b)
       -\left\langle p(X_i)\nabla X_i\cdot\nabla_i(Z_aZ_b)\right\rangle_0 .
                                                                    \tag{3}
$$
右边末项只在 $a,b$ 中有 $i$ 时出现。确实分部后只须把 $w(q_i)U_i$ 换成 $U_i$。绕 $s_i$ 平均后 $U_i Z_a Z_b$ 的条件均值关于 $s_i$ 是常数加一个二次型，因零场整体转动不变。前两矩匹配足够。对 $Z=X$，每个等于 $i$ 的标签给末项中一个 $\langle s_a\cdot s_b\rangle-\langle q w\rangle_\nu\langle s_a\cdot s_b\rangle=(1-1/N)\langle s_a\cdot s_b\rangle$ 的贡献。

三维 $m_*=0$ 时，[单轴估计 (1)、(5)](prism.md)仍对 $F_i^\phi,H_i^\phi$ 成立。说明高阶项的处理。在零场逐点写
$$
        F_i^\phi-U_i=A_i^\phi+(w(q_i)-1)U_i ,
$$
其中 $A_i^\phi$ 为上文向量场的条件散度。它逐点有界且非邻处正交。$w(q_i)-1$ 展开成偶阶球谐，前两矩使零阶和二阶消失。乘 $U_i$ 后按同一旋转群仍为相同阶数。各阶为 $z_i^k$ 的实部在轴旋转下的线性组合（$z$ 取任一正交坐标对的复组合）。故只需对每个 $k\ge4$ 估计 $c_{ij}z_i^k$。

对 $c_{ij} z_i^k$，在两端相距充分远时，把两处星的相应真实边强分别微增一个固定小量。带 $z_i^k\bar z_l^k$ 的未归一化配分在边强上的幂系数非负，所以原来两次单边微分至多为新配分乘常数。新真实二点直接按符号展开控制。具体地，在改动的至多两条边上先给定第一轴绝对值及其它自旋，符号图 $\tanh J_e|X_i X_j|$ 的新旧比值有界，余权之比也有界。两点期望在改动后至多增加固定倍数。再用荷矩比较及原三维格距上界即可。不同转动间的求和用固定方向分开取二范数。于是加权误差方差仍受 $C_\phi\sum a_i^2$ 控制。$H_i^\phi$ 版本沿用[条件符号中心化](prism.md#只看一根轴的平方)，只须系数有界。

## 未解的单侧条件

三维齐次周期图，$N\ge3$。固定 $\epsilon$ 并取 (2) 的 $\phi$。若在每个正紧温区间内的**零磁化点**，对小场、充分大偶盒有
$$
    (\lambda_h-\lambda_0)H_i^\phi
         \ge -[(1-\epsilon)(N+2)-\eta] C_2(i)-C h M,\qquad \eta>0 ,
                                                                    \tag{4}
$$
则足以解决阈值重合。这里 $\eta,C$ 和小场门槛在所用温区上统一，固定正场后的盒长下限可依温区和场。因为 $\Delta\langle V_i\rangle$ 恰为 $2\beta\partial_\beta P+hM$，其中 $P$ 为每点增压。由 (2) 和[开迹步数下界](../disorder/duration.md)得到
$$
     2\beta\partial_\beta P+C' h M
                   \ge c\,h M(M/h)^{9/14}.
$$
用 $P\le hM\le2P$，按[真实温度的积分论证](../neutrality/thermal.md)即可。具体地 $u=P/h^2$ 满足 $2\beta u'\ge c u^{1+9/14}-C'' u$。若阈值间有间隔，取左端为 $\beta_*$ 且右端严格小于 $\beta_c$ 的固定区间。在左端，按[发散点的实场下界](../disorder/average.md)先固定小场再取充分大的偶盒可使 $u$ 任意大。微分式不允许 $u$ 在这个固定区间上处处有限，矛盾。此处没有假设中间各点都发散。

另若在有序点有 $\partial_\beta P\ge-C P$，线性估计与前者在所用正紧温区上有统一小场门槛，则可排除重入。对整个温度段先积分再除以 $h$ 撤场，已为正的磁化不会在右侧消失。本文尚未证明 (4) 或有序点的线性界。
