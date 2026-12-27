# 用真三荷控制普通桥上当前磁响应的三次积分

**研究推导，待复核。** 先取任意有限零场铁磁球面图和固定整数 $N\ge3$，实际自旋含所在图的半径。记 $V_q(i,f)=\langle z_i\bar z_f\rangle_q$，$z=s^1+\mathrm i s^2$。在[普通桥](../traceaxis/active.md#普通链的绝对时间) $\mu_{wf}$ 上，$w,f$ 非负，先按自身质量归一。$q_t$ 为扣去此前真实时间的平方半径，$q_*$ 为末图。以 $\mathcal F_t$ 表只读当前实际位置 $I_t$、步列和已用时间的报告，不预读终点或当前余时。记
$$
    M_t=V_{q_t}(I_t,f),\quad b_t=q_{t,I_t},\quad
           \eta_t=V_{q_*}(I_t,f),\quad U_t=V_{q_t}(f,f).
$$
终止以后含时间指标的积分项均置零。本节 $b_t$ 只表剩余平方半径。

## 有限图

取非负可预报或逐时适应的可测权 $a_t$，$\ell>1$，有
$$
 \boxed{\qquad
      \left\|\int a_t\,\frac{M_t^3}{b_t}\,dt\right\|_{\ell}
         \ \lesssim_{\ell,N}\ \|V_{q_*}(f,f)\|_{2\ell}
                     \left\|\int a_t\eta_t\,dt\right\|_{2\ell}.
           \qquad}                                                 \tag{1}
$$
时间始终用原单位。结论也可在共同放大或缩小时间后使用。

事实上给定真前缀，余下一根 $I_t\to f$ 桥的质量为 $M_t$。在末图另添一根同端桥，由弦的实际切口表示，
$$
       \mathbb E[\eta_t\mid\mathcal F_t]
               =\frac{\langle z_{I_t}^2\bar z_f^2\rangle_{q_t}}{2 M_t}.
$$
相同点的两枚正腿有两种终窗配法。在停留内部只须将已付时长从半径表中扣去。由[双角不等式 (1)](../slow/angle.md#有限图)及 $V_{q_t}(I_t,I_t)=2b_t/N$，
$$
            M_t^3/b_t\ \lesssim\
                            U_t\,\mathbb E[\eta_t\mid\mathcal F_t] .
$$
又有 $U_t\lesssim_N\mathbb E[V_{q_*}(f,f)\mid\mathcal F_t]$，见[末图方差的下界 (7)](../slow/return.md#当前图的结论)。故由 Doob 不等式，$\|\sup_t U_t\|_{2\ell}\lesssim_{\ell,N}\|V_{q_*}(f,f)\|_{2\ell}$。

对任意 $p>1$ 还有
$$
     \left\|\int a_t\mathbb E[\eta_t\mid\mathcal F_t]\,dt\right\|_p
                      \le p\left\|\int a_t\eta_t\,dt\right\|_p .
$$
将左边积分与任一非负 $L^{p/(p-1)}$ 单位读数 $Z$ 配对，逐时把条件期望移到 $Z$，右边只多 $\sup_t\mathbb E[Z\mid\mathcal F_t]$，再用 Doob 即得。可先取有界截断和有限时间。合用 Hölder 得 (1)。这里并没有逐点用末图响应上控当前响应。

## 三维纪录

现在取三维最近邻零场球面在偶周期磁化率端点的原温度周期热力学极限。沿[近远桥](../rise/transit.md#结论)所选的半径 $R=L^j$，要求该文 (2) 在此半径能取 $K_j\lesssim k_R$，指数 $\sigma<6,\nu>6$。另要 $R$ 为 $3/2<\rho<3$ 的二荷纪录。$k_R$ 指原图轴向三荷二点。无须 W。令 $w=f$ 为一枚非负非零光滑体窗，含格点权 $1/(R^3\sqrt{g_R})$，$A$ 为和它以坐标面留出固定正间隙的有界宏观盒。令 $I_t/R\in A$ 时 $a_t=1$，其它为零。则对每个固定 $\ell\ge1$，
$$
   \boxed{\qquad
       \limsup_{\rm vol}
      \left\|\frac1{R^3\sqrt{k_R}}\int a_t
           \left(\eta_t+\frac{M_t^3}{q_{t,I_t}}\right)dt\right\|_\ell
                                                     \lesssim_\ell1 .
             \qquad}                                               \tag{2}
$$
确实末图项由[一切口的真实高矩 (5)](../rise/transit.md#先让桥的一端留在远处)及[任意阶共用内档](../rise/range.md#任意固定阶数共用一张表)，在末图先开一根实轴的簇再取条件期望。普通窗可在固定间隙的任意一侧，分格只看同侧的普通磁矩。总质量 $V(f,f)$ 有统一上下界。末图 $V_{q_*}(f,f)$ 的各固定阶矩由 Jensen 后添入实轴普通腿，接回所读桥，放开配对，用原图同窗高斯矩界即可。应用 (1) 完成 (2)。
