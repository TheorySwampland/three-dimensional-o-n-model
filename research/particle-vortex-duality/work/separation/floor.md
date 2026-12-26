# 全频净流协方差的下界可去掉柱条件

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi/2\le b\le\beta_\chi$，$m=m_{\rm ax}(b)$。用[全格频率的约定](../thermal/symbol.md)，$\widehat K_b$ 是键中点约定下含实际同键项的真空整数净流协方差，$p\in[-\pi,\pi]^3,\ d_i=2\sin(p_i/2)$，$\Pi(d)=I-dd^{\mathsf T}/|d|^2$。则有只依赖模型的 $c>0$，
$$
          \boxed{\qquad
           \widehat K_b(p)\succeq
                     c\,\frac{|d|^2}{m+|d|}\Pi(d)\qquad (p\ne0).
                \qquad}                                            \tag{1}
$$
无柱界、磁标度或温标输入。特别在临界点，**每个非零频率的横向响应至少为一次阶**。对 $b<\beta_\chi$，完整二次系数 $\chi_J(b)$ 至少为 $c/m$。每个固定实光滑紧支有旋窗 $h$ 及 $A<\infty$ 满足
$$
       \liminf_{R\to\infty}\,
                  \inf_{b:\,mR\le A}\mathbb E_0 I_R(h)^2>0 .          \tag{2}
$$
这里的 $b$ 仍取上述温区。未在没有柱条件时证明 (1) 的反向。

## 在一条轴上只用正质量

写 $x(t)=2-2\cos t$，$k_b(t)=\widehat K_{b,00}(0,t,0)$。先证
$$
                        k_b(m)\ge c m\qquad (m\downarrow0).           \tag{3}
$$
若否，取一列 $R=1/m\to\infty$，$R k_b(1/R)\to0$。则 $Y_R=R(k_b(1/R)+x(1/R))\to0$。由[当温的轴向反射上界](../match/pair.md#一个窗读出尺度)或[两动量差的点态式 (2)](../current/difference.md#结论)，有
$$
             R^4 N_R(\lfloor tR\rfloor)\to0
                                   \qquad(t>0) .
$$
对 $1\le l\le R$ 又有 $R^4N_R(l)\le C(R/l)^7$，因为 $R d(R)$ 有界，$d(l)\le C(R/l)^4 d(R)$，这里的 $d(R)$ 用两动量差记号。故[真空流阈值 (2)–(3)](front.md#结论)适用，$\mu=1$ 时每一个能量聚点的下端正是二，必有非零正时间读数，矛盾。

为明确此处依赖，还可只用[正质量的有界角片](bounded.md)、[横向配对 (1)](transverse.md)及[原格小时间局部荷 (3)](../thermal/discrete.md#结论与谱约定)。取固定大 $L$ 如[两片的空间分隔](front.md#取空间分隔的两片)。在小固定时间段内测试积分一的 $C_c^\infty$ 窗，由该局部荷公式的两个次序得到一份有严格正下界的真空交换子。该段只须在原文固定比例以内。平片作窄高斯及格点低频滤波如[局部荷最后一步](causality.md#局部荷在整段时间不动)，不改极限。可是上面的 $O((R/l)^7)$ 和每个固定距离处趋零，使[真空 Cauchy 上盖 (4)](front.md#取空间分隔的两片)的右侧为零。这个证明不需要将小时间段推到锋面。

对 $0<t<m$，用[单轴 Stieltjes 公式](../current/difference.md)中 $k_b(t)/x(t)$ 随 $t$ 不增，得 $k_b(t)\ge c t^2/m$，先取 $m$ 充分小。对 $t\ge m$ 且 $t$ 充分小，按[精确调温](../mass/inversion.md)选 $b'\le b$ 使 $m(b')=t$。由[相位增边单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md)有 $k_b(t)\ge k_{b'}(t)\ge c t$。这一步包括 $m=0$，只比较**同一真实频率的完整方差**。其余参数用[单位方片环量的下界](../thermal/symbol.md#硬频和上界)，该步只需 $b\ge\beta_\chi/2$，因此
$$
                  k_b(t)\ge c\,\frac{t^2}{m+t}
                                       \qquad(0<t\le\pi).            \tag{4}
$$
取 $t\downarrow0$ 即得 $\chi_J(b)$ 的断言。

## 推到任意方向

若 (1) 失败，单位方片下界迫使在坏列上 $p\to0,m\to0$。令 $R=1/|p|$。此时
$$
            \frac{x(1/R)}{k_b(1/R)}\le C(m+1/R)\longrightarrow0 .
$$
将完整重标乘子 $R\widehat K_b(\,\cdot\,/R)$ 除以 $Y_R$，按[归一谱紧性和旋转](../match/pair.md#一个窗读出尺度)，在离零紧集上可再取一致极限 $f(|u|)\Pi(u)$，且 $f(1)=1$。该处对发散 $Y_R$ 用此归一化，实际所需正是附加项相对消失。具体地全频上盖除以 $Y_R$ 为 $C(1+|u|^2)$，离点的逐阶估计和旋转使用相同上盖，单位频率在一根轴上的值为 $k_b(1/R)/(k_b(1/R)+x(1/R))\to1$，不要求 $Y_R$ 有正下界。故任一收敛的坏方向和横向单位向量都在单位球得到极限一。乘回 (4) 即矛盾，证 (1)。对 (2) 可直接在 $p=u/R$ 的固定紧环带用 (1) 和 Parseval，选环带使 $\Pi(u)\widehat h(u)$ 的平方积分严格为正。

## 同一方差输入也处理零质量

设 $R\to\infty$，$mR\to\mu\in[0,A]$，只要一份[当温有旋窗方差](../match/pair.md#一个窗读出尺度)有上界。则任一完整二点极限
$$
       F(u)=a_\infty u^2+
                \int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M)
$$
都有
$$
          \boxed{\qquad
            F(u)\ge c\frac{u^2}{\mu+u},\qquad
                              \inf\operatorname{supp}\rho=2\mu .
                  \qquad}                                          \tag{5}
$$
第一项直接由 (1)。正质量用[真空流阈值 (1)](front.md#结论)。若 $\mu=0$ 但 $\inf\operatorname{supp}\rho>0$，因 $\int(1+M^2)^{-1}d\rho<\infty$ 而 $F(u)=O(u^2)$，与 $F(u)\ge cu$ 冲突。这里允许零质量原子，没有由 (5) 排除它。

还能定量到小质量端。若 $F(1)\le B$，则存在 $c_B>0$ 使
$$
      \rho([2\mu,\delta])\ge c_B\delta^2
                       \qquad(0<\delta\le1,\ \mu\le c_B\delta^2).
                                                                    \tag{6}
$$
在 $u=\epsilon\delta^2$ 读 (5)，$\mu\le u$ 时下界至少为 $cu/2$。质量大于 $\delta$ 的贡献连同接触项至多 $2 B u^2/\delta^2$，取固定充分小的 $\epsilon$ 即得 (6)，其中 $\operatorname{supp}\rho\subset[2\mu,\infty)$ 用[原格偶隙](../bound/heating.md#质量下限和零动量斜率)。

因此在固定 $A,B$ 下，只要当温 $Y_R\le B,\ Rm\le A$，任意固定 $\epsilon>0$ 均有
$$
        R^4\min_{\nu=\nu_N,\nu_U}
                   \nu([2m,2m+\epsilon/R])\ge c_{A,B,\epsilon}>0
$$
于充分大 $R$ 一致成立，格点两种谱的约定如[正质量的窄窗](../bound/window.md#结论)。若失败先取 $Rm$ 及完整两点极限，按 (5) 和[两轴谱密度](front.md#有质量表示时)，极限的两轴在底以上任意小开段内都有正质量。物理能带的模糊收敛即给矛盾。特别在原列上只要 $Y_R$ 有界、分离流核收敛且不全为零，便有 $Rm$ 收敛到流质量下端的一半。无穷质量聚点会消掉全部分离流，已由正谱隙和正时间上界排除。
