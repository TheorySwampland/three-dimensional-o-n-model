# 给定一枚二访真空圈的磁场强集中

**研究推导，待复核。** 沿用[多桥平均](average.md)的 W、三维周期端点 $\beta_*$、固定有限 $N\ge3$、可积二荷纪录和牛顿平台。另要求**同图接触比 $\vartheta>0$**，因而 $b_R/g_R\to\zeta>0$。若接触比为零，下文用于消去余图磁矩的权会消失。

## 结论

任取非零非负光滑紧支窗 $v$。以 $x_\lambda(v)^2 d\Omega_0(\lambda)$ 抽取一枚指定的真空圈，给定这枚圈的全部格点步列及实际时间，剩余平方半径为 $q_\lambda=1-T^\lambda$。对任意固定磁多项式 $J$、实向量磁窗 $F$、$1\le p_0<\infty$，

$$
 \boxed{\quad
     \int x_\lambda(v)^2
        \left|\left\langle J(X)e^{X(F)}\right\rangle_{q_\lambda}
                             -\mathcal G_0(J(X)e^{X(F)})\right|^{p_0}
                         d\Omega_0\longrightarrow0 .
       \quad}                                                       \tag{1}
$$

$\mathcal G_0$ 是 $N$ 根独立磁轴的高斯律。绝对值在余图平均外，故允许任意依赖格距的整圈筛选。在相同的圈表上，用另一非零非负光滑窗 $f$，$G(f,f)=1$，$p=Gf$，再开一条普通桥，亦有

$$
 \boxed{\quad
     \int x_\lambda(v)^2
       \left| \int C_1(w)\,d\Pi_1^{q_\lambda}
                          -\vartheta\alpha x_\lambda(w p^2)
        \right|^{p_0}\,d\Omega_0\longrightarrow0
               \quad}                                               \tag{2}
$$

对非负光滑紧支 $w$ 成立。这里 $C_1(w)$ 是新桥与旧圈的同点时间乘积按 $Y_R=R^3 b_R^2$ 定标的和。若只读 $x_\lambda(v)\ge d$ 的圈，可直接去掉上述两式的二访权，代价是 $d^{-2}$。与[指定真空圈的平均结论](../saturation/loop/palm.md#磁条件均值)相比，关键新增的是保留每张格点圈时间表。

## 不同次数的普通磁矩渐近相同

令

$$
       d\nu_R=x_\lambda(v)^2d\Omega_0,\qquad
       m_{k,R}=\frac{\langle X(f)^{2k}\rangle_{q_\lambda}}{(2k-1)!!},
                        \qquad m_{0,R}=1 ,
$$

$X(f)$ 在此节为任意一根单实色。$\nu_R$ 的质量趋于有限正数，以下可归一成概率。由[指定真空表 (1)](../saturation/loop/palm.md#指定真空表)，对每个固定 $k$，

$$
         \mathbb E_{\nu_R}m_{k,R}\to1,\qquad
                \sup_R\mathbb E_{\nu_R}m_{k,R}^s<\infty              \tag{3}
$$

对每个固定有限 $s\ge1$，第二项直接用条件 Jensen 及更高磁矩。取 $w=v/(\vartheta\alpha p^2)$，因 $p$ 在紧区严格正，$w$ 是允许的非负光滑窗。在[多桥平均 (2)](average.md#结论)中恰有 $V(w)=x_\lambda(v)$。因此两个充分大的固定整数 $k,l$ 的 $m_{k,R},m_{l,R}$ 在 $E_\epsilon=\{x_\lambda(u)>\epsilon\}$ 内按 $\nu_R$ 的一次范数之差受该文两项误差控制。

在补集，对每个固定 $k$ 先在 $\nu_R$ 下算 $m_{k,R}\mathbf1_{E_\epsilon^c}$ 的均值。用在 $[0,\epsilon]$ 取一、在 $[2\epsilon,\infty)$ 取零的连续截断上控。由指定圈的同一公式，格距上极限至多是参考圈二访律下 $x_\lambda(u)\le2\epsilon$ 的概率，**不依赖固定的 $k$**。这是因为 $k$ 条未用普通桥在极限的总质量为一。$u$ 取在 $v$ 的支撑上至少为一，故该概率趋零。由此

$$
            \lim_{k,l\to\infty}\limsup_R
                  \mathbb E_{\nu_R}|m_{k,R}-m_{l,R}|=0.             \tag{4}
$$

并未在格点上将高次数与格距极限交换。

## 单轴实根式在大次数的选择

任取所有 $m_{k,R}$ 的共同分布聚点 $(m_k)_{k\ge0}$，由 (3) 有 $\mathbb E m_k=1$。用 (4) 得 $m_k$ 在一次范数中有极限。现在逐样本看这个序列。几乎处处有

$$
        \sum_{k\ge0}m_k\frac{t^k}{k!}
            = e^{a t}\prod_j(1+\lambda_j t),
       \qquad a,\lambda_j\ge0,\qquad a+\sum_j\lambda_j=m_1 .
                                                                    \tag{5}
$$

确实每张格点余图是零场铁磁球面图，边强用实际半径缩放，非负 $f$ 也带实际半径。左边在该图就是 $\langle e^{\sqrt{2t} X(f)}\rangle_{q_\lambda}$。由[球面 Lee–Yang 定理](../../continuity/cone-source.md#实铁磁图)及有限图有界性在 $t$ 变量上是负实根乘积。可沿共同分布收敛的几乎处处实现取限，或直接对系数序列的闭包使用。具体每份乘积各阶 $m_{k,R}\le m_{1,R}^k$，故逐项收敛时在复紧集上一致收敛。把线性因子系数降序排列并逐个抽取极限，尾部的平方和至多为最大尾系数乘一次总和，剩下的一次和形成 $a$，即得 (5)。

若 $a<1$，将尾部的 $\lambda$ 之和取得小于 $(1-a)/2$，(5) 逐项由一个固定多项式乘 $e^{a't}$ 支配，其中 $a'<1$。故 $m_k\to0$。若 $a>1$ 或 $a=1$ 但有非零线性因子，则由 $a^k$ 或 $1+k\lambda_j$ 的下界有 $m_k\to\infty$。最后 $a=1$ 且无非零因子时全部 $m_k=1$。由于 $m_k$ 在一次范数收敛，发散情形为零概率，且极限均值为一。于是几乎必然全部 $m_k=1$。聚点任意再用 (3)，每个固定 $k$ 的 $m_{k,R}$ 便在各固定有限次范数趋一。

## 从非负单轴到全部磁窗

对每批有限个非负光滑窗作上述论证，用非负线性组合极化。取固定向量窗的各坐标为这些实窗的线性组合。由无场旋转不变性及二阶结论，任意这类线性磁源的条件二次矩都集中到原高斯值。

进一步取 $H=X_1(f_1)+\mathrm i\sum_{a=2}^N X_a(f_a)$，$f_1$ 非负且逐点盖住其它坐标向量的模。对余图的 $\langle e^{tH}\rangle_{q_\lambda}$，[实锥管](../../continuity/cone-source.md#实铁磁图)给偶函数、零点全在虚轴。这里 $\operatorname{Im}(\mathrm i t f_a)=\operatorname{Re}(t) f_a$，逐点等号和窗外零值可先加严格纵源再取极限。故

$$
             3\langle H^2\rangle_{q_\lambda}^2
                         -\langle H^4\rangle_{q_\lambda}\ge0 .
$$

其 $\nu_R$ 均值趋零，因为二次矩已在二阶范数集中，而退火的四次矩由指定真空表公式已经高斯。再用单参数实根式，全部固定次数都在概率上趋于相应的高斯矩。确实四次亏损正比于线性因子系数的平方和，二次量有界时可在任意固定阶舍去对数中的二次及以上项。

在有限窗表中补一枚盖住各窗的大窗，上述参数包含一个实开集。按多项式系数唯一性或有限插值，故全部联合磁矩都在概率上集中。条件 Jensen 和指定真空表的高矩给所有固定次范数收敛，固定实指数可再用更大的实磁指数截尾。至此得 (1)。

## 旧圈上的接触预测

对 (2) 中的一次范数，仍用[多桥平均 (2)](average.md#结论)，保留当前 $w$，取 $u$ 同时覆盖 $v,w$。其中的外权 $x_\lambda(v)$ 可换成 $x_\lambda(v)^2$。确实在该页最后的 Cauchy 中只用四访重的真空表上限，未用桥的质量仍在格距极限为一。对固定 $k$，(1) 已允许在 $\nu_R$ 下将 $m_{k,R}$ 换成一，另乘 $V(w)$ 也可用高阶截尾。故在 $E_\epsilon$ 上得到所需一次误差的小量。补集上含 $W_R=\int C_1(w)d\Pi_1^{q_\lambda}$ 的部分，用

$$
     \int_{E_\epsilon^c} x_\lambda(v)^2 W_R\,d\Omega_0
         \le\left(\int x_\lambda(u)C_1(w)^2d\Omega_1\right)^{1/2}
             \left(\int_{E_\epsilon^c}
                   \frac{x_\lambda(v)^4}{x_\lambda(u)}d\Omega_0\right)^{1/2}
          \lesssim\sqrt\epsilon .
$$

零分母处取零。首项由[多次接触矩](average.md#一条桥与同一枚圈的两次接触)，次项用 $x_\lambda(v)\lesssim x_\lambda(u)$ 和二访质量界。$V(w)$ 的尾项同样趋零。最后 $W_R^s\le m_{1,R}^{s-1}\int C_1(w)^s d\Pi_1^{q_\lambda}$，用上述多次接触矩、(3) 与 Hölder 得 $\nu_R$ 下所有固定阶一致界，插值即得 (2)。
