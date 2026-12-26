# 物理低能带上小方窗与整个补区的统一分解

**条件定理，研究推导待复核。** 三维最近邻 XY，$\beta_\chi$，全格零场自由态。用[带权压强条件](rank.md#定理)，无须先给任意外场的统一分隔。对一张小方窗及一张有空隙的整个补区，不论分离的两边怎样共享一个量子读数，物理低能上的压缩均可沿小方窗作统一的有限秩逼近。包括任意外辅助。未要求低能向量来自磁极限。

## 结论

取格距 $1/R$，$d=5P\,2^j$，$P=201$，使 $d/R$ 在足够小的固定正紧区间内。假设沿此列
$$
       \sup_{m=2^i,\ 4\le m\le d} (m/d)^\alpha\Pi_m\le C_0,\qquad
       \Pi_m=\log Z(m,m,m)-\mathsf p m^3,\qquad
                      \delta=\frac{2+\alpha}{3+\alpha}<1             \tag{1}
$$
对某个 $\alpha\ge0$ 成立，$\mathsf p$ 为体压强。以 $T$ 为真平面一步正转移，$H=-\log T$，$P_M=\mathbf1_{\{H\le M/R\}}$。取 $A=Q_{\epsilon R}, C=\Pi\setminus Q_R$，$\epsilon$ 固定充分小。在 $\mathcal H_C$ 上可附加任意参考空间 $\mathcal D$，所有投影相应补恒等。$M$ 为任意固定正数。

对每个整数 $L\ge1$，在 $\mathcal B(\mathcal H_A)$ 上存在有限秩正规映射
$$
          Q_{L,R}(U)=\sum_{i=1}^{n_L}\omega_i(U)U_i,\qquad
               \|\omega_i\|_1\le1,\quad\|U_i\|\le1,\quad
                           n_L\le C e^{C L^\delta},
$$
可随 $R$ 改变，不依赖参考空间、外部算子及向量。对 $\mathcal H_A\otimes\mathcal H_C\otimes\mathcal D$ 上的任意联合收缩 $F$，有
$$
 \boxed{\quad
   \limsup_{R\to\infty}\ \sup_{\mathcal D,F}
       \big\| P_M\big(F-(Q_{L,R}\otimes{\rm id})F\big)P_M\big\|
                                  \le C_M e^{-c L}.
 \quad}                                                             \tag{2}
$$
常数 $c>0$ 与 $M$ 无关，$C_M$ 可取 $e^{C(1+M)}$。映射可取保持伴随，未要求完全正。因而对一切该带内归一向量，内外联合偏迹都满足[逐精度有限项条件 (2)](../energy/product.md#有限表条件)，外边可含参考。特别允许把有限表中两向量的交叉项作为一次读数。

## 两份截断后的一端读数

取[双侧截断](outer.md)的几何。内侧两壳和记录都选在 $Q_{\epsilon_1 d}$ 内，$\epsilon_1$ 满足[移动板解析式](moving.md#几何)的要求。外侧两壳及记录均在 $Q_{2d}$ 外。两边壳外再留出给中间壳的空隙。取所有高度至多 $w=O(d^\beta)$，$1/(1+\delta_0)<\beta<1$，$\delta_0$ 是[柱曲率严格幂次](../intersect/stiff.md)而非 (1) 中的 $\delta$。对每个 $\psi\in P_M$ 单位向量，含参考，设所得截断向量为 $\psi_m$，
$$
  \rho=\operatorname{Tr}_B|\psi\rangle\langle\psi|,\qquad
  \rho_m=\operatorname{Tr}_B|\psi_m\rangle\langle\psi_m| ,
                   \qquad B=\Pi\setminus(A\cup C).
$$
由[截断误差 (3)](outer.md#截断的向量误差)，
$\|\rho_m-\rho\|_1=o(1)$ 一致。内侧记录 $m_A$ 只使用一个固定有限自由盒的条件密度，故可对所有 $\psi$ 取同一份。外侧 $m_C$ 可以依赖 $\psi$。

在内侧试验 $U$ 的切口上、下分别附着 $m_A$ 与镜像，取时间 $[-w,w]$ 的转移 $D_U$。对任意固定小 $\kappa>0$，存在至多 $C e^{C L^\delta}$ 个正规坐标，在其公共核内有
$$
                   \|T^{\kappa d}D_U T^{\kappa d}\|
                               \le C e^{-c_1 L}\|U\| .               \tag{3}
$$
说明从[正时间板核](../energy/warm.md#正时间核分解)的变化。仍以普通时间为[两次奇数斜反射](rank.md#第一次反射)的长周期方向，整个带记录插入作一个小块。在最后周期上，全部操作的时间投影两两相距固定正比例。每块由[带记录板的估计](moving.md#只分开一枚未经反射的板)控制，在 (1) 下所有正比例热迹费用为常数。故未经反射的那一枚把夹持板两侧的周期能量 $\le L/d$ 的矩阵元作为坐标，仍有同一指数精度及秩估计。坐标在 $U$ 上是正规泛函，因为固定两半带记录转移后只是对 $U$ 作矩阵元。三线定理从原宽度缩到两端各 $\kappa d$，用 $\|D_U\|\le\|U\|$ 即得 (3)。所需 $\epsilon_1$ 只依固定几何。

考虑 $\|U\|,\|V\|\le1$，外侧 $V$ 含参考。截断偏迹在乘积 $U\otimes V$ 上的读数恰为
$$
          \langle\zeta,T^{L_*-d}\,B(0)\,T^{L_*-d}\zeta\rangle,
               \qquad \zeta=T^{-L_*}\psi,\quad L_*=\lceil bR\rceil ,
$$
其中 $b$ 是[端点盒](endpoint.md#端点与盒)的充分大常数。$B$ 为[带记录的开口转移 (1)](moving.md#几何)。此式先合并上半两枚指示及下半两枚镜像，故无附加误差。

取该处 (2)–(3) 的 $r>0$，使 (3) 中 $\kappa<r/16$。若 $U$ 在坐标公共核内，则在 $\Re z=\pm r/3,\ |\Im z|\le r/4$，分离时间表达 $B_\pm(dz)$ 中夹住 $D_U$ 的两段实热隙均至少有 $\kappa d$，故范数至多 $Ce^{-c_1L}$。共同解析函数在这两边有同一上界加 $e^{-c_2 d}$，在其余两边有常数上界。对数模的最大原理及中心到两长边的正调和测度给
$$
           |\operatorname{Tr}(\rho_m U\otimes V)|
               \le C_M e^{-c_3 L},\qquad 1\le L\le R,               \tag{4}
$$
其中 $C_M\le C e^{2 L_* M/R}$。只对固定开板的一个矩阵元作此论证即可。$U$ 在原切口作用，指标好事件在求和以前已经固定。

## 从乘积误差到联合误差

把 (3) 所取坐标直到 $L$ 的全部线性包记为 $E_L\subset S_1(\mathcal H_A)$，维数 $n_L\le C e^{C L^\delta}$。可加入[无记录的暖板](../energy/warm.md#正时间核分解)的同级坐标及全部伴随，仍有同样的界。取 Auerbach 基 $\omega_i$，各坐标泛函保范延拓得 $\|U_i\|\le1$，$\omega_i(U_j)=\mathbf1_{i=j}$。令 $Q_L=Q_{L,R}$ 为定理中的映射，故 $U-Q_L U$ 被 $E_L$ 消去。若要保持伴随，在厄米部分作实 Auerbach 构造再复化，迹范数对偶中选自伴收缩即可。

记 $R_L=(Q_{L*}\otimes{\rm id})\rho_m$，$\|\cdot\|_\times$ 表由内外两个单独收缩测试给出的范数，$\|\cdot\|_\pi$ 表两侧迹类的投影张量范数。由 (4)，
$$
          \|\rho_m-R_L\|_\times
                  \le C_M(1+n_L)e^{-c_3 L},\qquad 1\le L\le R.       \tag{5}
$$
若张量 $S$ 的分离秩至多 $n$，则 $\|S\|_\pi\le n\|S\|_\times$。事实上在第一侧至多 $n$ 维的因子空间取 Auerbach 基，另一侧每个系数矩阵的迹范数不超过 $\|S\|_\times$。应用于相邻两级的差，有
$$
                \|R_L-R_{L+1}\|_\pi\le C_M' e^{-c_4 L}
                                      \qquad(1\le L<L_0=\lfloor R\rfloor).
$$

末级不能直接把无限维的 $\rho_m-R_{L_0}$ 当作有限秩。取 $n=\lceil e^{\lambda R}\rceil$，$0<\lambda<c_3/4$。用[任意固定的秩幂 (10)](outer.md#任意固定的秩幂)取 $p=3$，得到 $\rho_m^{(n)}$，分离秩至多 $n$，与 $\rho_m$ 的投影张量范数差至多 $e^{-3\lambda R+o(R)}$。于是
$$
 \begin{split}
 \|\rho_m-R_{L_0}\|_\pi
 &\le e^{-3\lambda R+o(R)}
      +(n+n_{L_0})\|\rho_m^{(n)}-R_{L_0}\|_\times\\
 &\le e^{-3\lambda R+o(R)}+
       (n+n_{L_0})\left(e^{-3\lambda R+o(R)}
                     +C_M(1+n_{L_0})e^{-c_3 L_0}\right)
      \le C_M'' e^{-c_5 R}.
 \end{split}                                                        \tag{6}
$$
这里 $o(R)$ 可依赖 $M$，所以 (6) 从依赖 $M$ 的充分大格点尺度开始使用。与相邻级的差求和得到
$$
            \|\rho_m-R_L\|_\pi\le C_M' e^{-c_6 L},\qquad 1\le L\le R.
                                                                         \tag{7}
$$
为回到真实偏迹，先固定 $L$ 再令 $R\to\infty$。把 (7) 改为迹范数后，恢复两处 $\rho_m$ 到 $\rho$ 的代价至多
$(1+n_L)\|\rho_m-\rho\|_1=o_L(1)$。对任意联合 $F$ 测试，再由数值半径不等式得到 (2)。这里没有把 $L=R$ 的指数误差传给未截断的真实偏迹。
