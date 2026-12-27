# 二荷比有下降时的真实三荷跨尺度下界

**研究推导，待复核。** 三维最近邻零场单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$。设 W，取[微观荷与远窗](pairwise.md#结论)的两端宽二荷纪录 $r\ll s$，$3/2<\rho<2$，内核 $\mathcal G$ 有向外正则半径。用该页的 $G,g_r,d_r,S,K$。与[二荷比幂的系数](../duplicate/boundary.md#结论)相比，这里将一端的三荷改为真实响应本身。

## 结论

取非零非负光滑外窗 $H$，由固定的 $s$ 级紧壳内光滑函数采样，按 $G(0,H)=1$ 归一。以 $u_r$ 为内尺度一份有界密度紧支概率的格胞权，记
$$
       \lambda_j=\lim\pi[z_H^j\bar z_{u_r}^j]/j!,\qquad
       \lambda_0=\lambda_1=1,\qquad \theta=\lambda_2=\lim d_s/d_r .
$$
沿进一步子列取上述极限。设
$$
                              \lambda_3>0 .
$$
则对[轴盒最小响应](carrier.md#结论) $m_3(r)$，
$$
      \boxed{\qquad
           \liminf\frac{\pi[z_H^3\bar z_0^3]}{6\,m_3(r)}
                            \ \ge\ c_*\,\lambda_3 .
            \qquad}                                                \tag{1}
$$
$c_*>0$ 只依赖固定的内端增长及轴盒参数。特别当 $\theta>1/2$ 时成立，因[无重复抽样](../duplicate/interpolate.md#同一对窗的无碰撞概率)给 $\lambda_3\ge\theta(2\theta-1)$，这是对倒根质量的一、二、三次和使用 Cauchy。当 $0<\theta<1$ 且[可细分](../duplicate/interpolate.md#细分条件)时有 $\lambda_3=\theta^3$。这里不需要 $m_3(r)/d_r^2$ 有正底。尚未对 $\lambda_3\to0$ 给出相对界。

若外窗置于 $2s e_1$ 附近的固定小盒，沿第一坐标在 $s/2$ 处反射，另一侧的三枚普通腿用零场同号上界，即得
$$
              \pi[z_0^3\bar z_{se_1}^{\,3}]\gtrsim
                                  g_s^3\lambda_3^2 m_3(r)^2 .
$$

## 两根标签及已知表

写
$$
     W=g_r H,\quad X=-\mathrm i S(W),\quad Y=-\mathrm i\bar S_0,\quad
       a_i=K(i,W),\quad e_i=K(i,0),\quad
                 A(f)=\pi[\bar S_0^3 S(f)^3]/6 .
$$
有 $e(W)=1,\ \pi[XY]=-1$。在任意固定内盒 $a_i=1+o(1)$ 一致。普通磁列先取
$(-\mathrm i S_i,-\mathrm i\bar S_i)/\sqrt n,\ n=r^3$，报告位置都在与原点有正间隙的同一侧。对 $0\le j\le3$，$X^jY^2/d$ 在该列上的初始强逼近正是[相反均值 (1)](invert.md#设定)，取 $d=d_r/\sqrt2$。

说明固定原点的理由。[共同回归 (2)](pairwise.md#结论)先只给典型内点，平移该点到原点时外窗在 $O(r)$ 的平移下逐点差值受 $o(1)$ 乘稍大固定紧壳上有界密度的根势一窗支配。把测量区域略微扩大，选到同侧有正距的一份典型平移，原测量域的平移包含在扩大区域即可。外窗误差在各固定阶平方和仍是 $o(1)$。确实将差值拆正负部并提取这个 $o(1)$，由[低阶方向界 (4)](pairwise.md#带微观根的低阶输入)在合并外窗上作非负展开，余下的每个混合标签表仍有相同单位的低阶界，再用[共同实位移](../duplicate/translate.md#结论)。若需避免差窗本身趋零，可先将它加到正包络窗再作有限次插值。参考行和 $\lambda_j$ 也仅差 $o(1)$，由普通行和同号标签比较。这一步仅为已知的**二荷**所用。

## 报告及两列对偶测试

取 $m$ 份[互离内壳](finefan.md#共同的扣除窗) $B_l$，参数如该处 (3)。这里首行改为 $|a_i-1|\le m^{-4}$，对每份固定配置由 $r\ll s$ 满足。可以把所有 $\tau_l$ 选在任意给定大数以上。事实上用向外正则列中的 $\tau_l$，由近到远选取；小壳上 $\mathcal G$ 的值比后选大壳大任意倍，大壳上的对数导数上界为 $C/\tau_l$。故同一 (3) 的后两行都成立，同壳行和只须增长指数小于三。$X_{\tau_l r}/[(\tau_l r)^3g_{\tau_l r}]$ 也有与 $m,l$ 无关的上界，由同一积分估计。所选半径及壳边长可以取整。

取[辅助权](adaptive.md#在有限个壳上选同一组辅助权)的熵极小，改用
$h_0=W+P$，$P=\sum P_l$。这时只用乘子方程的三项结论
$$
      e(P_l)=1,\qquad e_iP_i\le 2/|B_l|,\qquad
           n P_i\frac{A(\delta_i,h_0,h_0)}{A(h_0)}\le C_m .
                                                                    \tag{2}
$$
它们不需要 $W$ 有界二阶密度。令 $u_i=e_iP_i/\|eP_l\|_2$ 于各壳，$\gamma=\log(m)/(2m)$，置
$$
    c_i^+=\sqrt{n\gamma}\,u_i,\qquad
             c_i^-=\sqrt{n\gamma}\,u_i a_i/e_i,\qquad
       (BU)_i=\mathrm i(c_i^+\bar S_i-c_i^-S_i)/\sqrt{2n}.
$$
报告在各壳外为零。实际使用的磁列 $U$ 在上述普通列各位置先乘 $nP_i$，$B$ 在列上相应除以该数。因此 $B$ 算子范数有界于每个固定 $m$。这使[相反均值 (2)](invert.md#设定)中的 $h_i=\sqrt{\gamma/2}\,a_i u_i$，两根行对报告的协方差精确反号。

如[共同扣除 (4)](finefan.md#共同的扣除窗)，$\Gamma\succeq I/2,\ D=h^\top\Gamma^{-1}h\to1$，次序总是先格距后 $m$。该处核只需把 $1/e_i$ 改成 $a_i/e_i$，总误差在以 $u_i$ 为单位的行和中仍是 $O(\gamma)$。用
$$
     \omega_i=\frac{h_i(\Gamma^{-1}h)_i}{D},\qquad
       F_i=\omega_i/e_i,\qquad J_i=\omega_i/a_i
$$
可得
$$
          \omega_i=(1+o_m(1))u_i^2/m>0,\qquad
                     \sum_i\omega_i=1 .
                                                                    \tag{3}
$$
令 $w_x^\top U=\mathrm i\bar S(J),\ w_y^\top U=\mathrm i S(F)$。则 $q=w_x-w_y$ 正是[相反均值 (2)](invert.md#设定)的列，$v w_x=b w_y=1,\ v w_y=b w_x=0$。$F,J\le C_m P$，且
$$
                           K(J,F)\lesssim1                           \tag{4}
$$
常数对 $m$ 一致。确实 $K(i,j)/e_j$ 在不同壳有界，同壳用行和及 (3)，另有 $a_i\to1$。

## 先得到逐份配置中的相对界

先取 $M=A(h_0)$ 作[相反均值](invert.md)中的单位。验证未知表 $X^jY^3/M$ 的低阶方向界。在 $U$ 中取非负单位列，去相位后每份新磁窗皆形如 $f_i=\sqrt n P_i b_i$，$\sum b_i^2\le1$。所有新负腿与真空作[共同交换](../../xy-cft/endpoint/groups.md#共同交换)，匹配到普通正腿或 $W$。移出的普通配对有界，由 $K/n$ 算子界、$nP_i\lesssim_m1$ 和 $K(i,W)\lesssim1$。余下三枚正腿接根，所需上界为 $C_m A(h_0)$，用[边缘积上界](adaptive.md#两种窗列)及 (2) 即得。Wick 扣除只用有界算子。每份前段插入可用壳上的一种反号磁源补齐，初始系数严格正，故满足所引引理的非恒零条件。

我们先证
$$
                      A(W+P)\lesssim_m A(W+F).
                                                                    \tag{5}
$$
反设右边除左边趋零。此时必有 $A(P)=o(M)$。否则对 $A(P)$ 本身，由 (2) 及原表非负知 $nP_i A(\delta_i,P,P)/A(P)\lesssim_m1$。在[两种窗列 (1)](adaptive.md#两种窗列)中将荷号共轭，取基准窗 $P$，测试 $F$，在全部壳上用 $c^+=\sqrt\epsilon nP,\ c^-=\sqrt\epsilon$。有 $K(i,F)\asymp_m1$，因为所有壳固定，$F$ 为有界密度正窗且根势为一。由该页末段的小剂量比较，$A(F)\gtrsim_m A(P)$，矛盾。

为排除混合项，再加入普通测试 $w_z^\top U=\mathrm i S(P-m F)$，两根参考行在它上面都为零。取 $w=xw_x+yw_y+zw_z$，其中 $x,y,z$ 实。按[确定算子 (3)–(4)](invert.md#确定的算子)记
$$
        R(s_0,w)=\sum_{j=0}^3\binom3j s_0^{3-j}\widetilde R_j(w),
            \qquad
        \widetilde R_j=
                e^{-D(\partial_x-\partial_y)^2/2} R_j .
$$
$s_0$ 是多项式变量，$R_j$ 先取格距极限。$R_0=0$，因为只读三枚普通正窗，受 $C_m A(P)/M$ 支配。$R_1$ 只能有两种项，一种为 $x$ 乘 $y,z$ 的三次式，另一种为 $y,z$ 的二次式，由总荷即知。令 $s_0=\mathrm i t,\ t\to+\infty$，(4) 所引的虚部不等式给
$$
                    (y^2-D)\widetilde R_1\le0 .
$$
故 $\widetilde R_1$ 的 $x$ 一次项为零，反演即知 $R_1$ 不含 $x$。在 $y=\pm\sqrt D$ 过两次零，$\widetilde R_1$ 必为 $y^2-D$ 的常数倍。$z=0$ 的 $y^2$ 项来自 $A(W,F,F)/M$，故该常数为零。现在 $R/Q$ 在 $s_0$ 的上半平面有非负虚部且在无穷远为 $O(|s_0|^{-2})$，只能为零；若不为零，首个非零实系数沿大半圆使虚部变号。这里先固定一般的 $x,y,z$，$Q$ 的次数为三，再用多项式恒等式。反演即得所有 $R_j$ 为零。它们中 $x=0$ 的齐次项给出每个 $A(W^j,P^{3-j})/M\to0$，与 $M=A(W+P)$ 矛盾。这证明 (5)，幂次作极化的重复标签读。

## 一条余下的正留数

现在改用 $M=A(W+F)$。按 (5) 仍可用相反均值引理。只取 $w=xw_x+yw_y$，由总荷及次数，
$$
          R_j(x,y)=\sum_{l=0}^j c_{jl} x^{j-l}y^{3-l},\qquad
       c_{jj}=\frac{(-1)^j 6 A(W^j,F^{3-j})}{(3-j)!\,M}.
                                                                    \tag{6}
$$
这里及以下右边含格点量时取相应子列极限。所有系数现在对 $m$ 一致有界。确实普通负腿仍与真空交换移出，每条普通边只须 (4) 或 $K(J,W)=1$，余下三枚正腿用 $M$ 上控。

送 $m\to\infty$ 并取系数聚点，$D=1$。写 $H_j(x)$ 为标准概率 Hermite 多项式，$P(y)=y^2-1$。于是
$$
 \begin{gathered}
     Q=P(y)\Phi,\qquad
       \Phi=\sum_{j=0}^3\binom3j s_0^{3-j}\lambda_j H_j(x),\\
      \widetilde R_j=\sum_{l=0}^j b_{jl} H_{j-l}(x)H_{3-l}(y),\\
       \sum_l b_{jl} x^{j-l} y^{3-l}
                            =e^{\partial_x\partial_y} R_j(x,y).
 \end{gathered}                                                     \tag{7}
$$
最后两行是将确定算子分成两份单变量的负热算子与一份交叉导数指数。取 $C=c_{00}\ge0$，$\widetilde R_0=C H_3(y)$。

过 $y=\pm1$ 时，$\operatorname{Im}(R\bar\Phi)$ 必为零。固定实 $x$ 后 $R/\Phi$ 在这些 $y$ 上是实常数，由 $s_0$ 的最高项为 $C H_3(y)$。所以
$$
              R=C H_3(y)\Phi\qquad(y=\pm1).
$$
比较每个 $s_0$ 次数及各个 $x$ 的 Hermite 次数。因 $H_3(1),H_1(1),H_0(1)$ 都非零，得到
$$
       b_{j0}=C\lambda_j,\qquad b_{jl}=0\ (l\ge2).
$$
写 $q_j=-b_{j1}$，则
$$
     R=C H_3(y)\Phi-P(y)
                       \sum_{j=1}^3\binom3j s_0^{3-j}q_j H_{j-1}(x).
$$
由[相反均值 (4)](invert.md#确定的算子)，将 $s_0=x t$，取 $x\to+\infty$，商乘以 $x$ 后得到
$$
       \operatorname{Im}
          \frac{3 q_1 t^2+3 q_2 t+q_3}
               {t^3+3t^2+3\theta t+\lambda_3}\le0
                                    \quad(\operatorname{Im}t>0).
                                                                    \tag{8}
$$
分母全为实负根。事实上由[同一对窗的倒根](../duplicate/interpolate.md#同一对窗的无碰撞概率)，各 $\lambda_j$ 是非负倒根的 $j!$ 倍初等对称式的极限。对 $t^3$ 逐个作用 $1+\gamma\partial_t$，$\gamma$ 取各倒根，得到所需实根逼近。$\lambda_3>0$ 排除零根。故 (8) 的商是非负留数除以 $t+\rho_i$ 的和，$\rho_i>0$，重极点由虚部符号排除。特别 $q_j\ge0$，且若 $q_3=0$ 则三个均为零。

在 (7) 用 $e^{-\partial_x\partial_y}$ 反演，于是
$$
              (-1)^j c_{jj}
                  =\frac{6\lambda_j}{(3-j)!}C
                               +\frac{2q_j}{(3-j)!}\quad(j\ge1).
                                                                    \tag{9}
$$
若 $C=q_3=0$，则 (6) 中归一化的所有混合项均趋零，与其二项展开之和为一矛盾。故每个聚点中
$$
                 \lim A(W)/M=\lambda_3 C+q_3/3>0,\qquad
                          \lim A(F)/M=C .
$$
这给出
$$
         \liminf_{m\to\infty}\liminf_r \frac{A(W)}{A(F)}
                                         \ge\lambda_3 .             \tag{10}
$$

## 还原内壳最低响应

按 (3)，$F$ 是各壳上 $u_i^2/e_i$ 的等权平均乘逐点 $1+o_m(1)$。由[内壳凹性](finefan.md#逐层读数)，$A(F)^{1/3}$ 至少为各壳实际响应立方根的平均乘 $1-o_m(1)$。每壳窗除以 $g_r$ 后符合物理根势、高度及支撑条件。将各 $\tau_l$ 选在[全分量固定倍率下界](unbalanced.md#结论)所需门槛以上，因每个固定壳表的最大半径倍率有限，且同壳普通增长比较常数一致，便有
$$
             \liminf_m\liminf_r A(F)/(g_r^{3/2}m_3(r))\ge c_*>0 .
$$
$A(W)=g_r^{3/2}\pi[z_H^3\bar z_0^3]/6$。与 (10) 合并得 (1)。
