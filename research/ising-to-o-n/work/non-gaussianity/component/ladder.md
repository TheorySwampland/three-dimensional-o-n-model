# 连续中心化的点窗表

**研究推导，待复核。** 取[临界磁窗](window.md)的端点、态、平滑实窗与测试 $F$。以下只需
$$
       N^{1/2}\le R\le N^\alpha,\qquad 1/2<\alpha<2/3,\qquad
       A=R\log(2N).
$$
所有指数用 $A$ 计，$\lesssim_*$ 和 $[s]$ 见[位置界](profile.md#在另一个中心读出)。许可窗均为任意 $\sigma(u)\le1,\ \|u\|_1\le\sqrt A$ 的有限实窗。特别
$$
             \epsilon=N^{-1/2}\le A^{-3/4},\qquad
       \rho=N^{-3/4}\log(2N)\lesssim_* A^{-9/8},\qquad R^{-1}\lesssim_* A^{-1}.
$$
下面有限小数均表示精确的有理数。

从 $T_0=F^\circ$ 起，逐次把当前测试乘一份点窗再减去均值，
$$
       T_{j+1}=(D(x_{j+1},u_{j+1})T_j)^\circ,\qquad 0\le j<4 .
$$
在[行方程 (4)](contraction.md#两层估计)中以 $T_j$ 作测试，对 $A^{T_j},\theta^{T_j},z^{T_j}$ 分别简写为 $V_j,\theta_j,z_j$，$z_j$ 是**所有**微分主项之和。单枚点窗的 $z^{xu}$ 仍如[原文 (2)](contraction.md#读数及主项)。定义
$$
 M_j=\sup_{i,v,T_j}|V_j(i,v)|,\qquad
 D_j=\sup_{i\sim i',v,T_j}|V_j(i,v)-V_j(i',v)| .
$$
上确界取许可窗及全部可取位置。要用的界是
$$
  \boxed{\quad
     M_0\lesssim_* A^{-3/8},\quad D_0\lesssim_* A^{-9/8},
       \qquad M_1\lesssim_* A^{-0.275},\quad D_1\lesssim_*A^{-0.75},
       \qquad M_2\lesssim_* A^{-0.33}.
         \quad}                                                     \tag{1}
$$
本页先得到前四项和估计 $M_2$ 所需的递推。

## 通用行方程

$(x,u)$ 总指最新一份点窗。每次行方程中的非线性项，其列取 $v$ 后恰为 $-\epsilon\theta_{j+1}(i)$，试验是在 $T_j$ 以后增加 $(i,v)$。因此更完整地写，置 $U_j=V_j-(b_0/b)L^{T_j}$，
$$
 \begin{aligned}
      L_i U_j(i,k)&=(b_0/b)\{
                    -\theta_j(i) g_{ik}+z_j(i)K_{ik}+E_j(i,k)\},\\
      E_j(i,v)&=\tfrac{1-\delta}{N} V_j(i,v)
          -\epsilon\theta_{j+1}^{(i,v)}(i)+B_j(i,v).                 \tag{2}
 \end{aligned}
$$
$B_j$ 为微分误差。上标 $(i,v)$ 明示最新的一步，$j=4$ 时对三项乘积直接取矩。由[单行任意阶矩及双行二次矩](radial.md#单行的任意固定次矩)，每个 $M_j\lesssim1$，每份 $U_j$ 在两份 $\sigma$ 上的双线性界都是 $O_*(1)$。确实[读数的截断证明](contraction.md#读数及主项)对固定四份点窗不变，乘积里至多一个线性 $F$，它在所用尺度上绝对值至多 $CN^2$。

只微分平滑窗时，主项在 $z_j$ 中为 $O_*(A^{-2})$，行误差可以用
$$
             e_i\lesssim_* \epsilon A^{-5/2},\qquad
             h_i\lesssim_* \rho A^{-2}                              \tag{3}
$$
这是[梯度误差 (5)](contraction.md#两层估计)，把截断对数幂次放进常数。令 $W$ 为对一份点窗 $(x,u)$ 微分后的导数，所有支撑位置的平均均在原图取。记
$$
       m=|\mathbb EW|,\qquad
       m'=\sup_{y,v}|\mathbb E D(y,v) W|.
$$
该项在 $z_j$ 中为 $(\mathbb EW) z^{xu}$。微分误差可用下列两种计法，$\omega=\omega^{xu}$。
$$
 \begin{array}{c|cc}
          &e_i&h_i\\ \hline
  \text{直接用矩}&O_*(\epsilon)\omega_i&
                              O(\rho\sqrt A\,m)\omega_i\\
  \text{保留一次项}&O(\epsilon^2)\omega_i&
               O(\rho\sqrt A\,m+\epsilon m')\omega_i
 \end{array}                                                         \tag{4}
$$
第二行把 $C=g+\epsilon D$ 的一次项按 $v$ 逐点展开。二次项只有两根点腿，乘 $W$ 后仍有一致的一阶界。若可用 $m''=\sup|\mathbb E D(i,v) D(i,d) W|$，其中 $v,d$ 许可，则第二行的 $\epsilon^2$ 还可乘 $m''$。最新点窗的 $m$ 为零。

以下可随时把 (2) 的 $\theta_j(g-K)$ 误差交给[位置界 (3)–(4)](profile.md#原二点的误差)。用单行积分估 $V_j$ 时还可直接写成
$$
       b\mathcal L_i V_j(i,v)
          =-\theta_j(i)g(i,v)+E_j(i,v)+\mathcal G_j(i,v)
$$
其中 $\mathcal G_j$ 为确定梯度主项，平滑部分至多 $O_*(A^{-5/2})$，点窗各付 $O(m\omega_i)$。在热核单行积分中，$|g(i,v)|\lesssim1$，其空间平均至多 $C l^{-1/2}$，因 $g\lesssim K$。这一步直接用原 $g$，没有增添 $\rho\sqrt A$ 项。

## 起步

对全部 $j\le4$ 有 $\|\theta_j-z_j\|_\infty\lesssim_* A^{-0.6}$，对 $j\le3$ 还可改为 $O_*(A^{-0.625})$。第一步用半径 $H=A^{0.3}$，(4) 取第一行，非线性按 $\epsilon$ 计。终值、非线性各付 $O_*(A^{-0.6})$，$\rho\sqrt A\,\omega$ 只付 $O_*(A^{-0.625})$。第二步用半径 $A^{0.32}$，非线性改按 $\epsilon(A^{-0.6}+[5/2])$ 计，因为多添的窗系数为零，其余为原有点窗或平滑窗。按[局部平均 (2)](profile.md#在另一个中心读出)，这项至多 $O_*(A^{-0.75})$。两步将 $z_j$ 放入 (3) 所引位置界时，其空间上界均为 $O_*(A^{-2}+[5/2])$，故乘 $\rho$ 再作卷积只付 $O_*(\rho)$。

对 $T_1$，$z_1$ 只有平滑项，而 $\theta_2$ 的点窗主项只有第一枚，系数为 $V_0(i,v)$。因此按 (4) 第二行，$E_1$ 可用
$$
      e\lesssim_* A^{-1.375}+\epsilon M_0[5/2],
              \qquad h\lesssim_*\rho A^{-2}+\epsilon M_0[5/2].
$$
这里 $[5/2]$ 只用第一枚点窗。取 $H=A^{0.55}$，得
$$
           \|\theta_1\|_\infty\lesssim_* A^{-1.10}+\epsilon M_0 .
$$
代回 $T_0$，其 $E_0$ 取
$$
           e\lesssim_* A^{-1.85}+A^{-1.5}M_0,\qquad
           h\lesssim_*\rho A^{-2}.
$$
取半径 $H=A^{0.74}$，先对角再单行，
$$
 \begin{aligned}
    \|\theta_0\|_\infty &\lesssim_* H^{-2}+e\sqrt H,\\
    M_0 &\lesssim_* H^{-1/2}+H^2 e .
 \end{aligned}
$$
$A^{-1.5}H^2=A^{-0.02}$ 可吸收固定对数幂，故 $M_0\lesssim_* A^{-0.37}$，
$\|\theta_1\|_\infty\lesssim_* A^{-1.10}$。对 $T_1$ 用原半径 $A^{0.55}$ 单行积分，得
$$
               M_1\lesssim_* A^{-0.275},\qquad D_1\lesssim_* A^{-0.75}.
$$
终值及一致源的差分至多 $O_*(A^{-0.825})$。局部源在行积分中用 $\epsilon M_0\sqrt A [5/2]$，而在差分中对微分项改取 (4) 第一行，因 $m=0$ 只花费 $O_*(\epsilon)$。这里及下文，双线性界给单行终值 $O_*(H^{-1/2})$ 和差分终值 $O_*(H^{-3/2})$。

## 三份点窗

写 $T_3$ 的三个点窗为 $(x,u),(y,v),(z,w)$。在最新点 $z$ 计算，下面的上界中 $[3/2]_{x,y}$ 只用前两枚，**不依赖** $z,w$。有
$$
          |\theta_3(z)-z_3(z)|\lesssim_*
             A^{-1.08}+\epsilon M_2+A^{-0.9}[3/2]_{x,y}(z).         \tag{5}
$$
此处 $\epsilon M_2$ 也允许暂加 $\epsilon M_0$，后者已在第一项内。确实按次序对三枚点窗求导分别得到
$$
           D(z,w)D(y,v) F^\circ,\qquad D(z,w)T_1,\qquad T_2 .
$$
所以 (4) 中 $m$ 分别至多 $M_1,M_1,0$，$m'$ 均至多 $M_2+C M_0$。第一项的 $m'$ 用
$D(y,v) F^\circ=T_1+\mathbb E[D(y,v) F^\circ]$
后展开，余下两根点腿取二次矩。故 (4) 中的 $\rho\sqrt A\,m$ 只乘旧点窗，费用至多 $O_*(A^{-0.9})$。按起步的四份点窗估计，非线性在 $e$ 表至多
$$
         O_*(\epsilon)\{A^{-0.6}+(M_2+M_0)[5/2]\} ,
$$
后一项允许用全部三枚点窗。取 $H=A^{0.54}$，$H^{-2}=A^{-1.08}$，$\epsilon A^{-0.6}\sqrt H\le A^{-1.08}$。剩余 $z_3$ 的局部项只有旧点窗，乘 $\rho$ 的费用更小。由 (2) 所引局部卷积得 (5)。

## 恢复第一个磁窗的幂次

先用 $M_2\lesssim1$。$\theta_3$ 的主项至多
$O_*(A^{-2}+M_1[5/2]_{x,y})$。
在 $T_2$ 的方程中使用 (5)、(4)，$m$ 至多 $M_0$，$m'\le M_1$。用半径 $H=A^{0.4}$，得到
$$
           \|\theta_2-z_2\|_\infty\lesssim_* A^{-0.8}.
$$
事实上非线性的一致源至多 $O_*(A^{-1.5})$，局部源的最大费用为 $\rho\sqrt A M_0\lesssim_* A^{-0.995}$。于是对 $T_1$ 将原 $e$ 表中 $A^{-1.375}$ 改为 $A^{-1.5}$，此时 $V_1/N$ 也已计入。用 $H=A^{0.6}$ 得
$$
            \|\theta_1\|_\infty\lesssim_* A^{-1.2}+\epsilon M_0.
$$
对 $T_0$ 的 $E_0$ 则可取 $e\lesssim_* A^{-1.95}+A^{-1.5}M_0$。用半径 $H=A^{0.75}/\log^k(2A)$，$k$ 取固定充分大，像[单行吸收](response.md#一行及其一阶差分)一样吸收 $H^2 A^{-1.5}$ 乘对数幂的系数，得 $M_0\lesssim_* A^{-0.375}$。此时 $\|\theta_0\|_\infty\lesssim_* A^{-1.5}$，对单行取差分付
$$
   D_0\lesssim_* H^{-3/2}+A^{-1.5}\sqrt H+
                                       H A^{-1.875}
                              \lesssim_* A^{-1.125}.
$$
由此得到 (1) 中前四项。

## 第二份点窗的行界

现在 $E_2$ 的两张表由 (5) 及 (4) 给出
$$
 \begin{aligned}
        e &\lesssim_* A^{-1.83}+A^{-1.5}M_2
                     +A^{-1.65}[3/2]+A^{-1.025}[5/2],\\
        h &\lesssim_*\rho A^{-2}+A^{-1}[5/2].
 \end{aligned}                                                       \tag{6}
$$
其中 $[3/2]$ 和 $[5/2]$ 用前两枚点窗。$(1-\delta)V_2/N$ 计入含 $M_2$ 的项。$z_2$ 是平滑窗主项加上 $V_0(y,v)z^{xu}$，故其幅度至多 $O_*(A^{-2}+A^{-0.375}[5/2])$。取半径 $H=A^{0.66}$，按[位置界 (1)–(4)](profile.md#在另一个中心读出)可用
$$
     |\theta_2|\lesssim_* A^{-1.32}+A^{-1.17}M_2
            +A^{-0.375}[5/2]+A^{-1}[3/2]+A^{-1.65}[1].
$$
在单行积分中，一致源及 $K$ 系数的一致部分付
$$
        O_*\big(H^{-1/2}+ H^2(A^{-1.83}+A^{-1.5}M_2)\big).
$$
位置项的费用至多
$$
   O_*\big(A^{-0.375}+A^{-1} H^{1/2}
             +A^{-1.65}H+A^{-1}\sqrt A\big).
$$
确实 $[5/2]$ 只付常数，$[3/2]$ 付 $O_*(H^{1/2})$，$[1]$ 付 $O_*(H)$，列的一次范数至多 $\sqrt A$。$H^2 A^{-1.5}=A^{-0.18}$ 可吸收，得 $M_2\lesssim_*A^{-0.33}$，证完 (1)。
