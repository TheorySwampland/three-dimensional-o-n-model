# 质量尺度上的单位荷和临界二点的下界

**条件推导，待复核。** 沿一列齐次 GG 取真实整数单极的同一荷 $b\ne0$，设[穿越的条件](graph.md#结论)逐个成立，$m=m_b\to0$，观察长度 $R=1/m$。$D_m$ 是流的 $2m$ 以下的有限正质量集。以下不归一化任何单极点场，也不要求其真空留数在质量单位下有正下界。对每份理论的流记
$$
     d\tau_m=c_e^2d\rho,\qquad
     A_m(Q)=\int\frac{Q^2}{Q^2+\lambda^2}\,d\tau_m(\lambda),\qquad
     b_{*,m}=|b|\prod_{\lambda\in D_m}z_\lambda ,
$$
其中 $z_\lambda$ 见[割面到圆盘](dispersion.md#单一通道的条件)。取
$$
                \inf_m b_{*,m}=\beta_*>0 .
\tag{1}
$$
无阈下质量时 $\beta_*=|b|$。有阈下质量时，(1) 同时给 $\lambda/m$ 的正下界以及 $\sum_{\lambda\in D_m}(1-z_\lambda)$ 的上界，不要求原子个数一致有界。

## 趋近临界真空

固定一份共同耦合质量族。设上端真空的乘子 $A_*(Q)$ 支配全部 $A_m(Q)$，例如沿[同族的质量序](../gauge/spectrum.md#两个随质量单调的量)从较小的齐次质量平方增量逼近一份指定上端真空。则
$$
    \boxed{\quad
        \limsup_{Q\downarrow0}\frac{A_*(Q)}Q
                              \ \ge\ \frac{\sqrt3}{288}\,\beta_*^2 .
            \quad}
\tag{2}
$$
若 $m_j\downarrow0$ 且 $m_{j+1}/m_j\to1$，可将上极限换成下极限。若只要求相邻比值有正下界，仍有严格正的下极限，常数可依赖该下界。实际上[谱下界 (3)](dispersion.md#结论)在 $Q=2mu$ 时给
$$
       \frac{A_*(Q)}{Q}\ge
          \frac{\beta_*^2}{32}
                        \frac{u}{(1+\sqrt{1+u^2})^2}.
$$
取 $u=\sqrt3$ 即达右端最大。相邻比值有下界时可把每个小 $Q$ 的 $u$ 放在一个固定正紧段。因而若上端确有[临界流二点渐近 (7)](../gauge/spectrum.md#与临界流的二阶比较)，其单位磁通系数 $C$ 至少为 (2) 右端。没有假设离散的 $m_j$ 能由温度参数连续覆盖。

若另有 $A_*(Q)\le C Q$ 于小 $Q$，且相邻比值有正下界，则
$$
        \tau_*([0,Q])\asymp Q,\qquad
        \chi_m=\int\lambda^{-2}d\tau_m(\lambda)\asymp m^{-1}.
\tag{3}
$$
确实 $\tau_*([0,Q])\le2A_*(Q)$。对 $A_*(Q)$ 的 $\lambda>KQ$ 部分逐二进段求和，代价至多 $C'Q/K+O(Q^2)$，远尾用总质量界。先取 $K$ 大，即得 $\tau_*([0,KQ])\ge cQ$。第二式下界由穿越，上界用 (1) 给 $\lambda\ge c m$，故 $\chi_m\le C m^{-2}A_m(m)$。此第二式无需相邻比值。特别在质量单位下的流谱 $m^{-1}(\lambda\mapsto\lambda/m)_*\tau_m$，每个聚点在 $(2,\infty)$ 的绝对连续部分有几乎处处正的密度，见[质量尺度的极限](dispersion.md#质量尺度的极限)。双向线性界 (3) 自身不推出渐近系数存在。

## 单粒子波包

本节只要 (1) 和 $\sup_m A_m(2m)/m<\infty$，不要求有上端真空。设 $\mathscr K=L^2(d\Pi_1)$。按单腿相位取等距嵌入 $U_m:\mathscr K\to\mathcal H_b$，把 $\psi(p)$ 送到质量 $m$ 的单极壳波函数 $m^{-1/2}\psi(p'/m)$。它交织质量单位的平移。$j_m$ 表真实实时间流按 $R$ 放大后的值，即时空测试 $h$ 对应 $R^{-1}h(\,\cdot\,/R)$。在此记号下有
$$
 \begin{split}
     (U_m\phi,j_m(h)U_m\psi)
         =\int &d\Pi_1(p)d\Pi_1(q)\,
              \overline{\phi(q)}\psi(p)\,(p+q)^\mu\\
         &\cdot\widehat h_\mu(q-p)\,
                    F_m(m^2(p-q)^2).
 \end{split}
\tag{4}
$$
测试分量按上下标收缩，波包先取光滑紧支。由[壳间矩阵元](crossing.md#类空动量和荷)及 $d\Pi_m(mp)=m\,d\Pi_1(p)$ 即得。反射余项的排除用 GG 的一个空间轴反射再合上荷反号。此对称保持带荷点标量，磁通转成通常极向量，故垂直于两动量的赝向量系数为零。在一般无此对称性的理论只对沿 $p+q$ 的分量使用本式。

取 $z$ 使 $s/m^2=16z/(1+z)^2$。[圆盘估计 (5)](dispersion.md#结论)对 $t=1$ 给
$$
       \|W_1 B_m F_m(s)\|_{H^2}\le C,
                 \qquad |B_m(0)|\ge\beta_*/|b|.
$$
$B_m$ 的零点全在 $[\beta_*/|b|,1)$，$|B_m|\le1$。取子列使 $B_m$ 和上述 Hardy 函数在盘内紧集一致收敛。极限 $B$ 在 $(-1,0]$ 无零，由零点区间和解析零点稳定性即可。因此
$$
                  F_m(m^2 x)\longrightarrow F_\infty(x),
                    \qquad F_\infty(0)=b
\tag{5}
$$
在整个负实半轴连同零点的各紧段在一复邻域内局部一致成立。对每个紧段所有固定阶导数有原列的一致上界，可由相同的正常族论证反推。特别 (4) 在任意两份紧动量带之间按光滑核收敛，亦在迹范数收敛。最后一步先乘稍大平顶窗，将核按四个空间动量变量作绝对可和的 Fourier 展开，再压回所需能带。这里读到的是压缩后的流矩阵元，未断言它们的连乘与真实多流相等。

## 一份扩大的实时间荷

取实光滑紧支 $g,h$，$\int g=1$，$h=1$ 于空间原点一邻域。令 $0<\theta<1$，
$$
  Q_{m,l}=j_m^0\left(l^{-\theta}g(t/l^\theta) h(\mathbf x/l)\right),
                         \qquad l\ge1 .
$$
设 $P^\circ_{m,L}$ 投影到所选单腿壳在放大能量 $\le L$ 的部分。若 $L$ 大于波包 $\psi$ 的能量上限，则
$$
          \sup_m\|(P^\circ_{m,L}Q_{m,l}-b)U_m\psi\|
                                    \longrightarrow0 .
\tag{6}
$$
事实上用 (4)，在输出 $\mathbf q$ 固定时把输入变量换成 $\mathbf q+\mathbf a/l$。空间 Fourier 核变为 $\widehat h(\mathbf a)$ 或其反向，时间核的自变量至多 $l^{\theta-1}|\mathbf a|$。连续系数在紧段有共同一阶界，含 $1/(2p^0)$ 后在对角正是 $b$。按 $\widehat h$ 的快速下降即可先对光滑波包得到 $O_\psi(l^{\theta-1})$，再由卷积二阶界传给固定紧动量片内任意波包。这里 (6) 的输出确实压回单腿；去掉该压缩需另一个谱或矩阵元输入，见[质量尺度的局域表示](representation.md)。
