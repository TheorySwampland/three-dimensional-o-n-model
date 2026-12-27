# 对称内洞旁的镜面可以漏掉一带

**研究推导，待复核。** 用[两只半壳](half.md)的记号。对 $x=0$ 的反射记为 $\rho$，令 $q$ 为只在 $Q_{\lfloor n/4\rfloor}$ 内作关于 $\rho$ 对称删弱后的零场自由律。取 $0<u<1/4,\ L\ge20$，整数 $6n\le j\le7n$。读
$$
       J_j=\Gamma\cap Q_{\lfloor Ln\rfloor}\cap\{|t-j|>un\},
       \qquad Z_j=s_{J_j}.
$$
写 $E_j$ 表 $j$ 在上述整数间均匀平均。$q$ 和要预测的整组角 $Y_-$ 不随 $j$ 改变。则
$$
 \boxed{\qquad
    \lim_{\substack{u\downarrow0\\L\to\infty}}\limsup_{n\to\infty}
          E_j E_q\big\|q(Y_-\in\cdot\mid s_\Gamma)
                       -q(Y_-\in\cdot\mid Z_j)\big\|_{\rm TV}=0 .
         \qquad}                                                   \tag{1}
$$
取上极限后左端的平均误差还至多为 $C(u+L^{-1})^{a}$，某个固定 $a>0$。总变差取模至多一的测试。位置平均避免在有洞的图上平移普通桥。

## 给出余面后的跨侧信息

先在大对称自由盒上做。给 $Z=Z_j$，取[半壳 (1)](half.md)的 $B_+,B_-$，可以依赖 $j$。给余下的 $V$ 后，镜面已给全，两开侧连同各自的报告条件独立。两次信息链式给
$$
 \begin{aligned}
  I_q(Y_+:Y_-\mid Z)
   &\le I_q(B_+:B_-\mid Z)
       + I_q(Y_+:V\mid Z,B_+)+I_q(Y_-:V\mid Z,B_-)\\
   &\le I_q(B_+:B_-\mid Z)+\epsilon .
 \end{aligned}                                                     \tag{2}
$$
实际只须把 $B_+$ 加到第一端，再在 $I(B_+:Y_-\mid Z)$ 中把 $B_-$ 加到第二端。

固定一对在两半壳中的报告根 $i,k$。其距离至少 $n/2$，即使都紧贴镜面。令 $\mu_{ik}$ 是 $q$ 原图普通桥，总质量为本图点积二点。对 $S=\partial Q_{\lfloor Ln\rfloor}$，有
$$
 \begin{aligned}
       \mu_{ik}(\pi\cap S\ne\varnothing)
             &\le E_q[m_i\cdot m_k]\le C g_{\lfloor Ln\rfloor},
             & m_i&=E_q[s_i\mid s_S],\\
 E_j\,\mu_{ik}(\pi\cap J_j=\varnothing)
             &\le C g_n (u+n^{-1}+L^{-1}).
 \end{aligned}                                                     \tag{3}
$$
首项即[同号预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md)对两个实轴相加，普通配对的归一一致性见[触面 (2)](../../../ising-to-o-n/work/xy-cft/drift/image.md#不损失的方向)。不需要 $q$ 关于 $S$ 的各个面有反射。给出 $S$ 后，由[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)、补边与[全正一臂](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#两阶接线)，$|m_i|,|m_k|\le C a_{\lfloor Ln\rfloor}$。对未碰 $S$ 的桥，其首次碰 $\Gamma$ 的点已经确定，在漏带内的 $j$ 比例至多 $C(u+n^{-1})$。总质量至多 $C g_n$，又 $g_{\lfloor Ln\rfloor}/g_n\le C/L$，即得第二行。

把两份精度各乘一个 $[0,1]$ 参数，记 $C_{ik}$ 为给了 $Z$ 和这两份当前报告后两根自旋的条件协方差阵。用[标记路的白表比较](../../../ising-to-o-n/work/xy-cft/separated/aperture.md#条件比较中的桥)和[完整带的预测矩](../../../ising-to-o-n/work/xy-cft/twoleg/ramp.md#两个不含指数极限的局部界)，任意固定 $p<\infty$ 有
$$
 E_q\|C_{ik}\|\le C\mu_{ik}(\pi\cap J_j=\varnothing),\qquad
 \|C_{ik}\|_p\le C_{p,\epsilon}g_n(W_iW_k)^\nu ,
 \quad W_i=\max(1,n/|x_i|),\quad \nu<3/4.
$$
具体地，分别在两个开盒中留空，半径取不超过 $|x_i|/4,n/100$ 及 $c_\epsilon n$ 的最大整数，格步不足用一的自旋上界。给出两盒外全部真角后，盒内互相独立，报告点精度乘本盒 $X$ 有界。用各中心的预测高矩、条件 Jensen 及 $a_r/a_n\lesssim(n/r)^\nu$，即得第二式。这项只要求报告根附近图完整。对可能随 $j$ 变化的根表，先固定两道允许的半壳，在全壳列根，未用精度置零。第一式右侧始终是同一张未报告图。

取 $\beta<1$ 充分接近一使 $\nu(2-\beta)<1$。在二阶矩中抽一阶的 $\beta$ 次幂，余下用 $p=(2-\beta)/(1-\beta)$ 阶。令 $v_i,v_k$ 为原点精度，按[两表高斯微分 (5)](../../../ising-to-o-n/work/xy-cft/twoleg/raw.md#给出两张不同位置的报告)，
$$
 \begin{aligned}
 E_j I_q(B_+:B_-\mid Z_j)
  &=\tfrac12\int_0^1\!\!\int_0^1
           \sum_{i,k} E_j[v_i v_k E_q\|C_{ik}\|_{\rm HS}^2]\,dt_+\,dt_-\\
  &\le C_\epsilon (u+n^{-1}+L^{-1})^\beta
               n^{-6}\sum_{i,k}(W_iW_k)^{\nu(2-\beta)}
   \le C'_\epsilon (u+n^{-1}+L^{-1})^\beta .
 \end{aligned}                                                     \tag{4}
$$
积分按两精度参数，使用了 $v_i,v_k\le C_\epsilon/X_n$。先令漏带与远尾小，再令 $\epsilon$ 小，由 (2) 得平均跨侧信息趋零。该结论只剩有限真角，按固定格距取自由极限。全格给定 $\Gamma$ 的分隔及对称性也可从[整层 Markov 性](../../../ising-to-o-n/work/ising-ii/plane.md)乘上分属两侧的有限删边权得到。

## 从镜像到整组条件律

对任意实 $|F(Y_-,Z)|\le1$，两个镜像在给出整面后条件独立同分布，故
$$
 \begin{aligned}
 E_q|E_q[F\mid s_\Gamma]-E_q[F\mid Z]|^2
     &= E_q\operatorname{Cov}_q(F,\rho F\mid Z)\\
     &\le\sqrt{2 I_q(Y_+:Y_-\mid Z)} .
 \end{aligned}                                                     \tag{5}
$$
这允许先按 $Z$ 选测试，要取得 (1) 还要容许按 $V$ 选测试。用[有预读时的条件秩 (1)](../../../ising-to-o-n/work/xy-cft/surplus/row.md#条件联合律)，给定 $Z$ 后 $Y_-,V$ 的联合律在平均总变差下有秩至多 $k$、误差 $C/k$ 的逼近。取内半径 $n$，外半径 $4n$，中间格壳完整，$Z$ 在单一平面。对无穷的 $V$ 可先在大盒内读，原分段证明只在中间完整格壳上乘权。

为说明用法，先在 $Y_-$ 的任意有限分箱上以 $V$ 为行，把逼近的行取成对真实条件 $V$ 边缘的密度并减去真实 $Y_-$ 条件边缘，所得行空间维数至多 $k+1$。按[行空间单位基](../../../ising-to-o-n/work/xy-cft/twoleg/segment.md#允许按已有报告选择测试)取每个 $Z$ 上的 Auerbach 基，坐标泛函延拓为模至多一的 $Y_-$ 分箱测试。真实条件差行在每个坐标上的平均绝对值由 (5) 给 $C I_q(Y_+:Y_-\mid Z)^{1/4}$。计入 $k+1$ 次坐标误差时，上面秩界直接取 $C/k^3$，仍为所引 (1)。故真实差行的平均范数至多
$$
       C k\, I_q(Y_+:Y_-\mid Z)^{1/4}+ C k^{-2}.
$$
可逐 $Z$ 用所有分箱测试的条件方差上确界，其均值仍有 (5)，由可数稠密测试按 $Z$ 选择。因而不要求基的可测选择。递增分箱并放开 $V$，取 $j$ 平均，最后令 $k$ 趋无穷，证明 (1)。要取正幂，(4) 中的 $C_\epsilon$ 可以取成 $C\epsilon^{-C}$，因为精度是这个量级，高矩中可用的本地盒半径按 $\epsilon$ 缩小固定幂就够。依次取 $\epsilon$ 是 $u+L^{-1}$ 的足够小正幂，$k$ 是其充分小负幂，即得所述加强。
