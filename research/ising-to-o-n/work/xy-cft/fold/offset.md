# 任意强度单色高斯报告的镜奇投影

**定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁极限，二点 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。尤其适用于[非零磁场全格距极限 W](../normalization.md)。以下不用标准柱曲率、正边界磁化或单盒恢复，不预设真场分隔。

在 $Q_s(0)$ 内读任意有限维的同色报告
$$
     Y=X(f)+\xi,\quad X=\Phi^1,\quad
              |f(x)|_{\ell^2}\le b\,s^{\Delta-3},\qquad b\ge1,
$$
$\xi$ 为独立标准高斯。令 $h$ 为模至多一的任意 Borel 偶函数，$H_0=E_\xi h(Y)$。$M$ 反射第一空间坐标，作用在磁场上。$0<s\le1/64$。任给 $\epsilon>0$，有有限的 $B,C_\epsilon$，不依赖 $s,b$、报告数及 $h$，使
$$
 \boxed{\begin{aligned}
     |E[(H_0-MH_0)F]| &\le C_{\epsilon,L} b^B s^{q+1-\epsilon},\\
     |E[(H_0-MH_0)J]| &\le C_\epsilon b^B s^{q+1-\epsilon}\|J\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
第一式中 $F=\cos\Phi(u)$ 可读两色，$\operatorname{supp}u\subset Q_L(0)$，$\|u\|_{C^1}\le L$，允许完全覆盖小端。第二式中 $J$ 为任意距原点至少一的坐标半空间上的平方可积读数，可有独立私有噪声。内部正交平均、小端换成任一内部轴均可。普通偶投影即使在两色报告上也有 $C b^2 s^q$ 上界，由[二阶导数比较](../concentration/hessian.md)及反射平方即可。

证明分为三步。在若干张略偏的镜面，分别用一枚真实正源上盖小端的高斯卷积。移动镜面时保留该源的归一化。最后用两个副本消掉所有正源，不要求任何给定振幅后的配分比较。

## 辅助正源

只需 $0<\epsilon<1/2$。置
$$
  \kappa=\epsilon/4,\quad \lambda=\kappa/20,\quad
  \rho=\lambda\omega/4,\quad
  d=s^{1-\kappa},\quad g=s^{-\lambda},\quad n=\lceil 8/\kappa\rceil ,
$$
其中 $\omega>0$ 来自[体窗严格次二次增压](../coboundary/power.md#结论)。先要求 $b\le s^{-\rho}$ 且 $s$ 足够小，门槛只依赖固定常数。

取 $d\le t_j\le3d/2$ 分散的 $n$ 个等距点，$p_j=-t_j e_1$，$w_j=s^{\Delta-3}\mathbf1_{Q_s(p_j)}$，置
$$
       A_j=\frac{\cosh(g X(w_j))}{E\cosh(g X(w_j))},\qquad
       A_I=\prod_{j\in I}A_j,\qquad A_\varnothing=1.
$$
对所有 $I\subseteq [n]$ 有 $1\le E A_I\lesssim_n1$，用同色 Ginibre 和[指数相乘 (8)](compare.md#带若干正源的单色测量)。确实 $g^2(s/d)^q\le1$。

## 任意非空源集

只要 $I$ 非空，取其中一个 $i$，$M_i$ 为关于 $x_1=-t_i/2$ 的反射。令 $H=H_0 A_I$。对第一式的大端，以及法向为第二、第三方向的任一面距原点在 $[1/2,2]$ 的反射 $\Theta$，有
$$
       |E[(H-MH)F]|+N_\Theta(H-MH)
        \lesssim_{n,L} b^2 d g^2 s^q(1+|\log s|)
                               +\exp(-c_n g^{2-\omega/2}).           \tag{2}
$$
这里 $N_\Theta(U)^2=E[U\Theta U]$。事实上 $b\le g^{\omega/4}$，由[正源的折叠上盖 (1)](cover.md#用偏移镜面的正场上盖任意高斯报告)可先对 $H-M_iH$ 使用 (2)，无需 $b^2$ 和对数。再加 $M_i H-MH$。这两个项只差不超过 $3d/2$ 的整块平移，共同均值相消。对 $F$ 把平移移到探针，按[有权二阶差分 (6)、(7)](compare.md#带若干正源的单色测量)用 $C^1$ 界即可。对 $\Theta$ 用切向谱锥，把位移估计在一半间隙下乘 (6) 的反射范数。证得 (2)。

## 去掉最后的正源

在两份独立场上取
$$
      V=H_0^{(1)}\prod_{j=1}^n(A_j^{(1)}-A_j^{(2)}),\qquad
      W=E_2 V .
$$
$E_2$ 只平均第二份。在第一份上有恒等式
$$
        W=\sum_{I\subseteq[n]}(-1)^{n-|I|}
                        (E A_{[n]\setminus I}) H_0 A_I .            \tag{3}
$$
[少量标签切换 (3)](switch.md#隔开正源后的差)及其反射版给
$$
       |E[W F]|+N_\Theta(W)
           \lesssim_{n,L} g^{4n}
                    \big(g^2(s/d)^q+g s^\Delta\big)^n .              \tag{4}
$$
对反射版，先取 $N_\Theta(W)\le N_\Theta^{\otimes 2}(V)$。这可直接在有限个张量积上由第二份的反射空间投影到真空得到，(3) 的展开正是有限和。然后对 $V\Theta V$ 用[双侧的切换](switch.md#隔开正源后的差)，取平方根。将 $F$ 换为 $MF$ 也有 (4)，且 $M$ 与 $\Theta$ 对易。由参数选择
$$
       \kappa q-6\lambda>\kappa/2,\qquad \Delta-5\lambda>\kappa/2,
$$
故 (4) 至多 $C_{n,L}s^4$。

在 (3) 施 $1-M$，隔出 $I=\varnothing$ 的项，其系数绝对值至少为一。其余至多 $2^n-1$ 项由 (2) 一起上盖。因为 $\kappa+2\lambda+2\rho<\epsilon$，得
$$
     |E[(H_0-MH_0)F]|+N_\Theta(H_0-MH_0)
                        \lesssim_{\epsilon,L} s^{q+1-\epsilon}
                          \qquad (b\le s^{-\rho}).                  \tag{5}
$$
取 $B=(q+1)/\rho$，在 $b>s^{-\rho}$ 及剩余有界比例上直接用 $|H_0|\le1$。这证明第一式和切向反射范数估计。

对法向反射，用[两次反射](../mirror/fixed.md#法向和半空间)的连续版本。若 $T_j(R)$ 为 $H_0-MH_0$ 关于 $x_j=\pm R/2$ 的两个反射平方的较大值，则 $R\ge16s$ 时
$$
             T_1(R)\le \sqrt{T_1(R/2)T_2(R/2)} .
$$
由伸缩不变，切向结论适用于 $s/R$，$b$ 不变。归纳即得法向同阶，因为只需放大固定的前置常数，小距离可用平凡上界。再对半空间边界作反射 Cauchy 得 (1) 第二式。

## 分区单色矩形

取[真实报告矩形](../concentration/rectangle.md)中的表，格宽 $r=1/N$，本节用 $m$ 表矩形宽度的格数，$s=C_\psi mr$。每格固定数目的窗，重叠有界。在不穿配色界面的矩形内即可取 $b=C m^{3-\Delta}$。对单色矩形的真实得分 $S_J$，以及任意满足相同整体反号偶、空间镜奇和 $\|S_J\|_p\le C_p r m^{7/2}$ 的读数，取 $\epsilon=(q-1)/4$，先在高度 $r m^{7/2}s^{-\epsilon}$ 截断，再积掉本端高斯噪声。截断保留对称性。取 $p$ 充分大，尾项在一阶范数至多 $C r m^{7/2}s^3$。由 (1)，对固定 $C^1$ 上盖的大端磁余弦有
$$
     |E[S_J F]|\lesssim r m^{7/2}\, m^{(3-\Delta) B}
                                         s^{2+(q-1)/2}.             \tag{6}
$$
探针只要有统一 $C^1$ 上盖即可，故可用再生仿射采样后的真实测试。若探针与小端共用噪声，先作[原来的独立替换](../concentration/rectangle.md#局部得分)，误差仍为 $O_f(r m^{7/2}m^{3/2}r^{3-\Delta})$。穿过配色界面的矩形只用普通二阶差分。

因此在该文的两个前提中，可删除第一条折叠余量条件，**仍须第二条的真实矩形梯度估计**。确实不穿界面的和按 $O((N/m)^3)$ 倍的 (6) 计费，取 $m$ 为 $N^\delta$ 附近的二幂、$\delta>0$ 充分小即趋零。其它项仍用原文的普通估计及余梯度。此推论没有证明任意未经平滑的真场函数满足 (1)，也没有将单一半空间换成整个真外域。
