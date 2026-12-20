# 象限角扩散的热方程极限

沿用[单点角扩散](diffusion.md)及[梯度流](bridge.md)中的零场、纯态和符号。令
$$
        a=\frac{m_r}{m}>0,\qquad A_r=a^2 A,\qquad
        \kappa=\frac{\mu(d^2)}{A_r}
               =\frac{m^2}{A m_r c_*}>0 .
$$
这里 $m_r=\mu(v_0g_0)$，$c_*=m_r/\mu(d^2)$，$d$ 是[全部起点的梯度](diffusion.md#二全部起点的梯度)的长时间极限。在 $L^2(\mu)$ 中用 $d_i=d\circ\mathsf T_i$。写 $f_s=e^{\kappa s\Delta}f$。

**结论。** 有一列 $R\to\infty$，在它上面所有实 Schwartz 测试 $f$ 和每个固定 $s>0$ 满足
$$
 \begin{aligned}
   \|P_{sR^2}F_R(f)-F_R(f_s)\|_2&\longrightarrow0,\\
   R^{-3}\sum_i \mu\left|
       R^{5/2}\partial_i P_{sR^2}F_R(f)-d_i f_s(i/R)\right|^2
                       &\longrightarrow0.                          \tag{1}
 \end{aligned}
$$
这个动力学只更新象限角，平衡律为真实自旋的象限角边缘。它不等同于更新完整圆周角或按块重抽的动力学。

## 二点函数

取[含噪观测](noise.md)的一列，同时使用正有理时间及稠密的可数个光滑紧支测试。记
$$
           C_R(s;f,g)=\mu[F_R(f) P_{sR^2}F_R(g)] .
$$
根据[单点多项式](../../embedding/polynomial.md)，$F_R(f)$ 的二阶范数在 Schwartz 空间连续，一致于 $R\ge1$。而 $R\|D F_R(f)\|_2$ 也有同样的连续性。由压缩及谱定理，$C_R$ 在 $s\ge0$ 一致 Lipschitz，在 $s>0$ 的紧区间上有一致的任意阶导数界。可再取一列，使之收敛到 $C$，且正时间的导数也收敛。这些选择可作到任意给定的子列上。

由[扩散 (2)](diffusion.md)和自伴性，正有理 $s$ 上
$$
       -c_*\,\partial_s C(s;f,g)
                =\lim_R \nu[J_R^\nabla(f)P_{sR^2}F_R(g)] .         \tag{2}
$$
取右侧联合极限。第二因子对初始磁窗可测，而 $J^\nabla(f)$ 在初始磁场上的条件期望为 $(m/A)\Phi(-\Delta f)$。这最后一点直接用[磁窗分部积分](bridge.md#先取极限再撤去短时平均)，不要求动力学联合高斯。因 $F=a\Phi$，(2) 右侧恰为 $(m/(A a)) C(s;-\Delta f,g)$。于是先按正时间连续性再按测试的稠密性，
$$
       \partial_s C(s;f,g)=\kappa C(s;\Delta f,g),\qquad
             C(0;f,g)=A_r(f,(-\Delta)^{-1}g).
$$
固定 $s$ 后令 $t$ 从零到 $s$，对 $C(t;f_{s-t},g)$ 求导即可知
$$
                   C(s;f,g)=A_r(f_s,(-\Delta)^{-1}g).
$$
故任意子列都给出同一答案。由于
$\|P_{sR^2} F_R(f)\|_2^2=C_R(2s;f,f)$，展开平方即得 (1) 第一式。对于 $f_s$ 可用 Schwartz 逼近，在该空间中格林二次型连续。

## 梯度

对任意固定的微观时间 $T>0$，
$$
    R^{-3}\sum_i\mu\left|
       R^{5/2}\partial_iP_T F_R(g)
                      -g(i/R)\,p_T\circ\mathsf T_i\right|^2\to0.   \tag{3}
$$
事实上各项导数 $\partial_iP_T r_x\ge0$ 且总和 $p_T\circ\mathsf T_i$ 二阶可积。对偏移 $k=x-i$ 用带权 Cauchy，左侧至多为
$$
       \sum_k\mu(p_T\partial_0P_T r_k)
           R^{-3}\sum_i |g((i+k)/R)-g(i/R)|^2 .
$$
内和含 $R^{-3}$ 时一致有界，固定 $k$ 时趋零，而外系数之和就是 $\mu p_T^2$。

现在
$$
 R^2\langle D P_{sR^2}F_R(f),D P_T F_R(g)\rangle
       =-\partial_s C_R(s+T/R^2;f,g)
       \longrightarrow \mu(d^2)\int f_s g .
$$
等号右侧导数指对时间槽求导。由 (3)，再令 $T\to\infty$ 并用 $p_T\to d$ 的二阶收敛，得
$$
 R^{-3}\sum_i\mu\big[
       R^{5/2}\partial_i P_{sR^2}F_R(f)\cdot d_i g(i/R)\big]
           \longrightarrow \mu(d^2)\int f_s g .
$$
取 $g=f_s$。第一因子的平方范数极限由 $-\partial_s C_R$ 在时间 $2s$ 的值给出，也是 $\mu(d^2)\int f_s^2$。第二因子同样由平移和 Riemann 和得此值。展开平方即得 (1) 第二式。

这里给出的是有统一二阶界且强收敛的梯度，尚不能直接与只在 $L^p$、$p<2$ 中有统一界的序列逐点相乘取极限。
