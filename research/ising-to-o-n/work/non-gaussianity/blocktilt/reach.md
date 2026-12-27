# 微观端点按真实响应归一后的横向报告

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限 $\pi$，假设 W。所需的磁输入列在下文，不假设微观高荷的反射范数可由其磁投影控制。

## 记号与结论

取内尺度 $r\to\infty$，$n=r^3$。写
$$
  z_x=s_x^1+\mathrm i s_x^2,\qquad g_r=\pi[z_0\bar z_{r e_1}],\qquad
  S_i=z_i/\sqrt{g_r},\qquad K_{ij}=\pi[S_i\bar S_j].
$$
窗 $f$ 直接作格点和，$S(f)=\sum_i f_i S_i$，$\bar S(f)$ 用 $\bar S_i$ 代替。根为零点，取整数 $p\ge1$。定义
$$
 Q_j(f)=\pi[S_0^j\bar S(f)^j],\qquad
 a_{j,i}(h)=\frac{\pi[S_0^j\bar S(h)^{j-1}\bar S_i]}{Q_j(h)}
            \qquad (1\le j\le p).
$$
同一 $Q_j$ 也表示其对称多线性形式。$h$ 为非零非负窗。$Q_j(h)>0$，可在有限图角展开时先保留从根去一处正权位置的 $j$ 条有限路径，见[固定窗正性](../reconnect/polynomial.md#同时选择两份权)。

在固定倍数小盒 $D\subset Q_{C_*r}$ 上取 $0\le c_i\le C_*$，以 $c$ 同时表示相应对角阵。在 $D$ 外补零。假设
$$
 \begin{aligned}
    K_{ij}&\le C_*\left(\frac r{1+|i-j|_\infty}\right)^\rho
                           &&(i,j\in D),\qquad 3/2<\rho<2,\\
    c_i\, a_{j,i}(h)&\le C_*,\qquad K(i,h)\le C_*
                           &&(i\in D,\ 1\le j\le p).
 \end{aligned}                                                       \tag{1}
$$
$K(i,h)=\sum_j K_{ij}h_j$。测试 $0\le f_1,f_2\le C_* h$，并假设二者支在某个大盒 $Q_{Lr}$，$n\sum_i f_a(i)^2\le C_L$。在该大盒与 $D$ 的并上只假设[固定阶磁 Wick 平方和](../fock/cumulant.md#结论)趋零，即对各固定正阶，用 $\sqrt{2/(n g_r)}\,s_i$ 和相应真实协方差作 Wick 排序后期望张量的 Hilbert–Schmidt 范数趋零。这在任一 $3/2<\rho<2$ 的宽二荷纪录上成立。$L,C_L$ 先任意固定。

定义从非负窗到可能变号的窗的线性变换
$$
       \Gamma=I+\gamma c K c/n,\qquad
           T=I-\frac{\gamma}{2n} c\Gamma^{-1}c K .                    \tag{2}
$$
只在 $D$ 上求逆。存在仅依赖 $C_*,p,\rho$ 的 $\gamma_0>0$，与 $L,C_L$ 无关，使任意 $0<\gamma\le\gamma_0$ 有
$$
 \boxed{\qquad
    \liminf_r
      \frac{Q_p((T f_1)^j,(T f_2)^{p-j})}{Q_p(h)}\ \ge\ 0
                          \qquad (0\le j\le p).
        \qquad}                                                      \tag{3}
$$
指数在极化式内表重复。此处 $Q_p(h)$ 可趋零，没有在较大上界单位中取绝对误差。

## 插入后的两点

用 $h\le h'\le C' h$，其中 $C'$ 只依赖 $C_*$。则 $Q_j(h')\asymp Q_j(h)$，$a_{j,i}(h')\lesssim a_{j,i}(h)$。以下各量先都用 $h'$，为简写仍记 $h$。置
$$
  B^{(j)}_{ik}
       =\frac{\pi[S_0^j\bar S(h)^j\bar S_i S_k]}{Q_j(h)} ,
                         \qquad B^{(0)}_{ik}=K_{ik}.
$$
在 $j-1$ 对 $+0,-h$ 的背景上取四标号 $+0,-h,-i,+k$，用[四标签三角](../../large-charge/labelexchange.md#三角不等式)得到
$$
 \big|\sqrt{B^{(j)}_{ik}}-\sqrt{B^{(j-1)}_{ik}}\big|^2
    \le a_{j,i}(h)
       \frac{\pi[S_0^{j-1}\bar S(h)^j S_k]}{Q_{j-1}(h)}
    \lesssim_p a_{j,i}(h) K(k,h).
$$
末步只须[同真空交换](../../large-charge/labelexchange.md#多标签交换)抽 $+k$ 与任一负腿。这里固定标签允许非负窗，四标号式可直接在[两荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)上按非负方向微分，对负标号将变量作负倒数并乘回分母，再取二次式的判别式；也可按点展开固定背景后，在同一稳定多项式上以窗作线性代换。多标签交换只用四标签式。于是
$$
           c_i c_k |B^{(p)}_{ik}-K_{ik}|
                                  \lesssim 1+\sqrt{K_{ik}} .         \tag{4}
$$
事实上先对平方根差求和，再乘平方根和，用 $c_i a_{j,i}\lesssim1$。

两个额外的同号标记也有界。具体地，
$$
 \begin{aligned}
   \frac{\pi[S_0^p\bar S(h)^{p+l}\prod_{\alpha=1}^l S_{i_\alpha}]}
        {Q_p(h)}
       &\lesssim_p\prod_{\alpha=1}^l K(i_\alpha,h)
                                         &&(l=1,2),\\
   \frac{\pi[S_0^p\bar S(h)^{p-2}\bar S_i\bar S_k]}{Q_p(h)}
       &\le 2a_{p,i}(h)a_{p,k}(h)         &&(p\ge2).
 \end{aligned}                                                       \tag{5}
$$
第一式重复抽取额外正腿。第二式用[固定表二次型 (4)](../reconnect/polynomial.md#带共同反端的逐项积)，其中此方向对全部分量成立。

## 只控制报告位置的高阶

取
$$
    U_i=\sqrt{2/(n g_r)}\, c_i s_i^2\quad(i\in D),\qquad A=cKc/n,
       \qquad V=-\mathrm i S_0,\qquad W_f=\mathrm i\bar S(f).
$$
$s_i^2$ 在此是第二个实分量。对 $F=V^p/Q_p(h)$ 或 $F=1$，任意固定 $l$，有
$$
   \boxed{\qquad
       \|\pi[F W_{f_1}^{l_1} W_{f_2}^{l_2}
                         {:} U^{\otimes k}{:}_A]\|_{\rm HS}^2
                       \le C_l\, k!\,C^k,\qquad l_1+l_2=l .
        \qquad}                                                      \tag{6}
$$
$C$ 只依赖 (1) 的参数和 $p$，不依赖 $l,L,C_L$。证明先取 $F=V^p/Q_p(h)$。此处 $h$ 恢复为 (1) 中的原窗。

取整数 $m\ge\max(p,l)$，$1\le b\le2$，$h'=h+t_1 f_1+t_2 f_2$，$0\le t_a\le1$。以
$$
                 F(1+b W_{h'}/m)^m
$$
插入，配分为 $\binom mp(b/m)^p Q_p(h')/Q_p(h)$，上下有正界。归一后仍有[闭锥实稳定性](boost.md#实锥)，因所有因子都是固定实一次因子或偏导。为应用[全阶界](../forecast/weight.md#结论)，在 $U$ 外同时列出纵向分量 $-\mathrm i\sqrt{2/(n g_r)}\, c_i s_i^1$，取纵向加减横向的固定稳定坐标。

在这些坐标中，两点与均值先不带 $n^{-1/2}$。总荷筛选使混合的 $\bar S_i S_k$ 插入恰给 $B^{(p)}_{ik}$，其余含一、二枚腿的式子分别用 $a_{p,i}$ 和 (5)。这些项另外只乘
$$
                    \frac{\binom m{p+d}}{\binom mp}(b/m)^d,
                        \qquad |d|\le2,
$$
越界取零，各有只依赖 $p$ 的上界。故带回 $c_i$ 后均值逐元有界，协方差与输入的逐元差为 $O(1+\sqrt{K_{ik}})$，由 (4) 及 (5)。带回 $n^{-1/2}$ 后，前者的欧氏范数及后者的 Hilbert–Schmidt 范数都有统一上界，因为 $\rho<3$。全阶界及[乘回中心差](../forecast/signal.md#允许有限枚插入)给出 (6) 的几何阶乘界，先对这份插入、只取横向腿。乘回配分的费用有界。以 $b,t_1,t_2$ 插值，先取 $b^l$ 再取 $t_1^{l_1}t_2^{l_2}$，即得所需词；有限次插值的费用只进 $C_l$。$F=1$ 时同取 $p=0$，混合二点即为 $K$，只用 (5) 第一式和单腿的 $K(i,h')$。这也说明为何把普通外窗当作固定次数的插入，不用其所在大盒的全阶常数。

## 匹配参考与条件稳定

独立标准实高斯噪声 $Z$，报告 $Y=\sqrt\gamma U+Z$，参考律为 $\mathcal N(0,\Gamma)$。令 $\zeta=\Gamma^{-1/2}Y$，实际报告密度除以参考密度为 $\Lambda$，给定报告的条件积分为 $\nu$。记
$$
     f=t_1 f_1+t_2 f_2,\quad
     d(f)=\sqrt{\gamma/(2n)}\,\Gamma^{-1/2} c K f,\qquad
     q(t)=\zeta^\top d(f)-d(f)^\top d(f)/2.
$$
双线性协方差 $\pi[U W_f]=c K f/\sqrt{2n}$，同号的 $\pi[W_f^2]=0$。所以 $q$ 是相应匹配高斯给定报告后的普通生成式对数。由 (1) 两个 $d(f_a)$ 都有界。

对 $F$ 的两种选择，$\Lambda\nu[F e^{W_f}]$ 的每个固定 Taylor 系数在参考律下二阶有界。事实上用[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)取输出张量零阶，输入用 (6)。在次数 $k$ 的 Hermite 项上每腿另乘 $\sqrt\gamma\,\Gamma^{-1/2}$，故只需 $\gamma C<1$ 便有可求和几何上界。$F=1$ 时每个系数还与 $e^{q(t)}$ 的相应系数在二阶相差趋零。只需先固定 Hermite 次数。此时输入除对应的高斯项外全趋零，因为大盒的磁 Wick 张量在固定次数趋零，测试 $W_{f_a}$ 的向量范数有界。具体把 $e^{W_f}$ 与 Wick 指数相乘，合并为大盒上的一个 Wick 指数再乘 $e^{\pi[W_f U^\top]u}$，$u$ 是 $U$ 腿的生成变量。常数项给出高斯项，其余固定阶的范数由大盒假设趋零。高斯项经过 Hermite 恒等式恰恢复 $e^q$。用 (6) 去尾即可。

特别 $\Lambda\to1$ 于二阶。乘上 $e^{-q}$ 后每个固定系数在参考律下仍一致可积，用 Hölder 及 $q$ 的系数的所有固定阶高斯矩即可。除以 $\Lambda$ 后每个系数紧，普通生成式的各系数依概率趋向 $1$ 的系数。

在几乎处处记录上，因条件权为实横向场和非正横向平方，[实锥](boost.md#实锥)给 $\nu\exp(sV-W_f)$ 的实稳定逼近。$f_1,f_2$ 若都为零则 (3) 显然。否则每个 $\nu[V^j e^{W_f}]$ 不恒零的条件在满测集成立。确实某个非零测试窗的 $j$ 次项在真报告律下的平均是严格正数，而未归一条件积分关于实记录解析。用[逐记录的最高系数 (2)](leading.md#在一批记录上积分)，$\Lambda\nu[F e^{W_f-q}]$ 在总次数 $p$ 的各系数的参考均值均有非负下极限。

## 积掉记录

把 $\Lambda$ 乘回参考律后，直接对给定原自旋的 $Z$ 积分，
$$
  \mathbb E_{\rm ref}[\Lambda\nu(F e^{W_f-q})]
    =\pi\left[F\exp\left\{
        W_f-\sqrt\gamma\,d(f)^\top \Gamma^{-1/2} U
                     +\tfrac12 d(f)^\top(I+\Gamma^{-1})d(f)
                                      \right\}\right].
$$
线性项的负荷部分正是 $W_{T f}$，因为
$U_i=c_i(-\mathrm i S_i+\mathrm i\bar S_i)/\sqrt{2n}$。取 $F=V^p/Q_p(h)$ 时，恰好总次数 $p$ 才能以 $p$ 枚负腿抵消根荷，二次常数及多出的正荷在这一阶都无贡献。因此这一次数的齐次项为 $Q_p(Tf)/(p!\,Q_p(h))$。比较各系数得 (3)。
