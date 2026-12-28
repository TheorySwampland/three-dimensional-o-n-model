# 条件独立参照下的整荷真幅以及第二枚的到达率

**原格研究推导，待复核。** 接[真实平面取等 (2)](../gas/exact.md#结论)及[低权指标的两点对数项 (1)](logpair.md#结论)。在单位 $R$ 的时间零面 $\Pi$ 上取任意一对固定正距、有余量的合格方孔。令 $P_n$ 为真实面律，$Q_n$ 是给定其余面后两孔独立重抽的参照，$k_n=dP_n/dQ_n$。用[共同两孔坐标](offdiag.md#两孔的条件乘积)，记极限角测度 $q$，$S_\chi$ 是标签差为 $\chi$ 的块。方孔和取向一经确定都保持一致。$Q_n$ 上的二阶极限写作 $[\,\cdot\,]_Q$，即在真面上乘 $1/\sqrt{k_n}$ 后的极限再换图。以下所有 $\chi$ 都非磁。

## 本阶出现的荷

取 $S_\chi$ 的任一强指标代表 $D_n$。在 $\chi\in I$ 上，令
$$
        t_\chi=\frac{U}{\kappa c_\chi},\qquad
       W_\chi=\kappa^{-1}\int_{x_3<0}\psi_{\chi,x}\,d^3x,
        \qquad  d_{\chi,A}=W_{\chi,A}/W_\chi .
$$
则对每个 $C<\infty$ 有
$$
 \boxed{\quad
          [\mathbf1_{D_n}(t_\chi\sqrt{k_n}\wedge C)]_Q
               =\mathbf1_{S_\chi}(W_\chi\wedge C).
       \quad}                                                       \tag{1}
$$
不对未截断的一阶或二阶作断言。确实 $u'=\mathbf1_{D_n}/\sqrt{k_n}$ 是 $\mathbf1_{S_\chi}$ 的真实整面强代表。以 $1/C$ 来用 Ga10 的截幅式，回到参照测度后乘 $C$，即得 (1)。特别 $U\sqrt{k_n}$ 在此块依概率收敛到 $\kappa c_\chi W_\chi$，几乎处处正且有限。

对任一紧内盒 $A$，令 $H(A)$ 及 $H_\epsilon$ 如[低权计数](merge.md)，$\epsilon=e^{-\ell}$ 如[第二枚对数项](logpair.md)。条件概率一律按真实原格联合律 $P$ 给定 $\Pi$，再在 $Q_n$ 下观察。则在 $D_n$ 上依概率有
$$
 \boxed{\begin{aligned}
           P(H(A)\mid\Pi) &\longrightarrow d_{\chi,A},\\
           \frac U\ell P(H_\epsilon\mid\Pi)
                        &\longrightarrow
                                    \frac{2\pi w_\chi}{c_\chi}\,d_{\chi,A}.
 \end{aligned}}                                                       \tag{2}
$$
特别在给定 $\Pi,H(A)$ 的真实条件律中，第二枚距第一枚超过 $\epsilon$ 的事件按 $U/\ell$ 放大后，其条件概率趋于常数 $2\pi w_\chi/c_\chi$。这里第二枚指存在一对相距超过 $\epsilon$ 的低权标记。第一行的极限几乎处处严格正，故作比值时可在分母为零处任意定义。

## 任一非磁荷的二阶式

取 $d_\chi=3$。由[所有非磁荷的整面下限](../activation/floor.md#送到整面)用于 $u'$，可将 $D_n$ 换为
$$
                D'_n=D_n\cap\{k_n\le d^{\rho-\eta}\},
$$
其中 $\eta>0$ 预定充分小。这只改动 $o(1)$ 的 $Q_n$ 概率。则有
$$
 \boxed{\begin{aligned}
    [\mathbf1_{D_n}\sqrt{k_n}\,U P(H(A)\mid\Pi)]_Q
                      &=\kappa c_\chi W_{\chi,A},\\
    [\mathbf1_{D'_n}\sqrt{k_n}\,(U^2/\ell) P(H_\epsilon\mid\Pi)]_Q
                      &=2\pi\kappa w_\chi W_{\chi,A}.
 \end{aligned}}                                                       \tag{3}
$$
第一行用[互离读数 (1)](merge.md#固定数目的位置)取 $j=1$ 再换图。第二行先用[两点对数项 (1)](logpair.md#结论)换图。乘上 $D'_n$ 后，磁扣项在 $Q_n$ 下的二阶范数至多 $d^{(\rho-\eta)/2-\eta}/\ell=o(1)$。两行中乘指标与强极限相容。具体可在两孔图中将指标和向量先用有限矩形简单函数逼近，截至有界后相乘，误差以一份模界乘另一份二阶范数控制。指标有统一模界，最后可在向量上撤截断。这里用[真面与两孔图的满性](../armmotion/product.md#坐标)。右端按荷支撑只留 $\chi$。在本阶出现的荷上，(3) 分别除以 (1) 的概率极限 $\kappa c_\chi W_\chi$，即得 (2)。

若 $\chi\in I^2$，即使 $\chi\notin I$，(3) 仍有严格正的第二行。因此
$$
       \lim_{b\downarrow0}\limsup
              Q_n\{D_n,\ U^2\sqrt{k_n}<b\ell\}=0 .
                                                                    \tag{4}
$$
把 $P(H_\epsilon\mid\Pi)$ 以一上盖即可。若 $\chi\notin I$，同时由[未出现荷的低尾](planeunit.md#整面平方质量)用于 $u'$，在 $D_n$ 有 $U\sqrt{k_n}\to0$。相应地，对每个 $b>0$ 有
$$
                 Q_n\{D_n,\ (U/\ell) P(H_\epsilon\mid\Pi)<b\}
                                      \longrightarrow0 .
$$
(4) 比[固定位置词的高度](merge.md#固定数目的位置)多出趋于无穷的因子 $\ell$。这里只需 $\ell=o(L)$ 及 $\ell\|M_3(t(R))\|\to0$，未把该因子直接取成 $\log(1/d)$。
