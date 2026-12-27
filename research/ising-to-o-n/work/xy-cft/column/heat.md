# 逐块条件概率与热方程的坏路径上盖

**概率推导，待复核。** 在[强报告重抽](../aperture/resample.md)的坏路径问题中，给出一种无需条件乘积的同阶估计。坏标记只读最终报告及私有计划时，任意有限矩阶均有指数尾。主要条件是每个局部标记在给定本块以外资料后概率很小，允许各块有不同的条件资料。全程只需每个块单独的 Poincaré 界。本页末尾在单色原格报告上验证条件；没有对任意双色报告验证。

## 一条路径上的权

用有限图，最大度数 $d\ge2$，指定至多 $N_0$ 个起点。顶点有坏指示 $b_i\in\{0,1\}$。先只看一种颜色的顶点，记其集合为 $I$，别的顶点不带权。路径族 $\mathcal P_l$ 由恰含 $l$ 个不同顶点的简单路组成，起点在指定集内，可事先任取子族。关注存在一路至少有 $\gamma l$ 枚本色坏点，$0<\gamma\le1$ 固定。置
$$
 k_\pi=\sum_{i\in I\cap\pi} b_i,\qquad
 Z=\sum_{\pi\in\mathcal P_l} e^{\lambda k_\pi},\qquad
 w=Z^\sigma,\qquad
 q_i=\frac{1}{Z}\sum_{\pi\ni i} e^{\lambda k_\pi}.
$$
空路径族略去。$\lambda$ 取充分大，只依赖 $d,\gamma$；稍后另取 $0<\sigma\le1$。则
$$
 \sum_{i\in I} q_i\le l,\qquad
 \log Z\le\log N_0+l\log d+\lambda\sum_{i\in I} b_i q_i. \tag{1}
$$
第二式来自以 $e^{\lambda k_\pi}/Z$ 加权的路径熵。置 $w_i^-,q_i^-$ 为将 $b_i$ 改为零后的权。逐个实现有
$$
 wq_i\le e^\lambda w_i^- q_i^-,\quad
               w_i^- q_i^-\le wq_i .                              \tag{2}
$$
确实 $wq_i=Z^{\sigma-1}\sum_{\pi\ni i} e^{\lambda k_\pi}$，分子改变至多 $e^\lambda$，且分母 $Z^{1-\sigma}$ 改变的比例至多同一分子比例。

## 条件与结论

令 $S$ 为任意有限维随机信号，用独立标准 Brownian 运动取
$$
           X_t=S+B_{u+t},\qquad 0\le t\le T,\quad u,T>0 .
$$
最终报告 $Y$ 由 $X_T$ 经固定私有通道生成，可以带独立计划。先允许固定共同设计，或给定共同资料后作下述论证；要求高斯噪声独立于共同资料及信号。函数 $g_0(X_0)$ 可读共同资料。坏标记是 $Y$ 的函数。对每个 $i\in I$ 取一组报告原坐标 $A_i$，组间不交。允许条件资料 $\mathcal F_{i,t}$ 随 $i,t$ 改变，要求

* 它包含共同资料和 $X_{t,A_i^c}$，并使所有本色 $b_j,\ j\ne i$ 可测。
* $E[b_i\mid\mathcal F_{i,t}]\le\eta$。对每个固定的 $X_t$ 光滑函数 $f$，几乎处处有
$$
    \operatorname{Var}(f\mid\mathcal F_{i,t})\le
          C_P E[|\nabla_{A_i} f|^2\mid\mathcal F_{i,t}].             \tag{3}
$$
只需以上条件对几乎处处 $t$ 成立，且 $C_P$ 为任意统一有限常数。各块之间不要求独立。令 $H$ 表有一路含至少 $m$ 枚顶点、且本色坏点比例至少 $\gamma$ 的事件。则存在仅依赖 $d,\gamma$ 的 $\eta_*>0$，使 $\eta\le\eta_*$ 时，对任意 $1<p<\infty$ 有
$$
      \boxed{\qquad
      \|\mathbf1_H E[g_0(X_0)\mid Y]\|_p
                  \le C_p N_0^{1/p} e^{-c_p m}\|g_0(X_0)\|_p .
                    \qquad}                                       \tag{4}
$$
条件期望含共同资料；$c_p,C_p$ 另可依赖 $C_P,T$。特别允许先令坏概率很小，随后确定试验的大小及 $C_P$，不必令坏概率再小于 $C_P$ 的倒数。若有固定 $k$ 种颜色，各自允许不同条件资料及分块，对每种取门槛 $\gamma/k$ 再求和即可。

## 限制到高权部分

给定 $t$，对 $X_t$ 的光滑函数 $f$，以 $a_i=E[f\mid\mathcal F_{i,t}]$ 写 $f^2\le2(f-a_i)^2+2a_i^2$。用 (2) 先降至 $w_i^- q_i^-$，这一因子在给定资料下已知。第一项丢掉 $b_i$，第二项用坏概率。因此
$$
   E[w q_i b_i f^2]
       \le 2e^\lambda E\big[w q_i
                              (C_P|\nabla_{A_i} f|^2+\eta f^2)\big].
                                                                    \tag{5}
$$
在 $\log Z>\log N_0+\lambda\gamma l/2$ 上，按 (1) 有
$\sum b_i q_i\ge\gamma l/4$，只须 $\lambda\gamma\ge4\log d$。于是按 (5) 求和，再取 $8e^\lambda\eta/\gamma\le1/2$ 吸收，得
$$
 E[w f^2]\le 2N_0^\sigma e^{\sigma\lambda\gamma l/2} E f^2
                     +\frac C l E[w|\nabla f|^2],                  \tag{6}
$$
其中 $C$ 与 $\sigma,l$ 无关，依赖 $d,\gamma,C_P$。没有按整条路径依次将不同的条件资料相交。

## 用反向热核传递权

取 $g_t=E[g_0\mid X_t]$，$p_t$ 为 $X_t$ 的密度，$w_t(x)=E[w(Y)\mid X_t=x]$。给定共同资料后 $p_t$ 和 $p_t g_t$ 均解 $\partial_t=\Delta/2$，$w_t$ 解 $\partial_t=-\Delta/2$。所以
$$
 \begin{aligned}
 F(t)&=\int p_t w_t |g_t|^p=E[w(Y)|g_t(X_t)|^p],\\
 F'(t)&=-\frac{p(p-1)}2\int w_t p_t |g_t|^{p-2}|\nabla g_t|^2 .
 \end{aligned}                                                       \tag{7}
$$
等式按时间积分理解即可。具体可先取有界 $g_0$ 及 $p\ge2$，在 $0<t<T$ 用乘积法则
$$
 (\partial_t-\Delta/2)(p_t|g_t|^p)
                      =-\tfrac12 p(p-1)p_t |g_t|^{p-2}|\nabla g_t|^2.
$$
乘 $w_t$ 后积分，反向热核抵消含 $\Delta$ 的项。可等价地将时段内的 $p_t|g_t|^p$ 与普通热半群作变分常数公式，再对末端乘有界权。空间截断只需 $p_t$ 与 $p_tg_t$ 的一阶导数可积，在离初时刻正距离时这是高斯卷积的直接结果。$\nabla g_t$ 在 $p_t$ 下有有限二阶矩，由同一卷积求导、$g_0$ 有界及条件 Cauchy 即得。末端用有界可测权的热核逼近及连续时的有界条件平均；初端只需 $F(t)\le\|w\|_\infty E|g_0|^p$。$1<p<2$ 可对 $(|g_t|^2+\varepsilon)^{p/2}$ 使用相同推导，或直接在二阶结论与一阶收缩间插值。以下先作 $p\ge2$。

将 (6) 用于 $f=|g_t|^{p/2}$，其弱梯度可由光滑逼近取得。结合 (7)，有
$$
 F'(t)\le -c l F(t)+2 c l N_0^\sigma
                        e^{\sigma\lambda\gamma l/2} E|g_0|^p,
          \qquad c=2(p-1)/(p C).
$$
初始权至多 $N_0^\sigma e^{\sigma(\log d+\lambda)l}$。故
$$
 F(T)\le N_0^\sigma E|g_0|^p
        \big(e^{\sigma(\log d+\lambda)l-cTl}
                            + 2e^{\sigma\lambda\gamma l/2}\big).
$$
命中所求 $l$ 长事件时 $w\ge e^{\sigma\lambda\gamma l}$。取 $\sigma>0$ 足够小，使 $\sigma(\log d+\lambda)\le cT/2$。由 $X_0\to X_T\to Y$ 及条件 Jensen，可将 $g_T$ 替换成 $E[g_0\mid Y]$。相加 $l\ge m$ 得 (4)。一般 $g_0$ 按截断及条件收缩传递。插值至 $1<p<2$ 时 $N_0$ 的幂至多 $1/p$。

这里用的是 $w$ 对额外噪声的条件平均，毋须 $b_i$ 对报告连续。若 $w$ 另读未由 $X_T$ 生成的真角，反向热核及末步条件 Jensen 便不能原样使用。

## 单色报告

三维临界最近邻零场自由 XY，原格尺度 $R$。[小接线界](../smoothing/pin.md)用[全尺度柱上盖](../operator/field.md)。每枚信号只读同一固定方向的自旋投影 $X_x$，用[光滑窗的单位](../aperture/score.md#窗与得分)。物理坐标中，窗支撑直径有固定上界，每个单位格上模板上确界的平方和有界。允许任意有限表。较强层先不读私有高度，最后从 $X_T$ 中逐根稀释、加私有高斯噪声并附上私有高度；这里 $X_t$ 沿用上文的报告记号，$X_x$ 中的 $x$ 则为格点。

对于一种颜色的候选块，给每个 $i$ 取轴向立方体 $D_i$，边长固定，块间间距大于窗直径。$A_i$ 取所有支撑碰到 $D_i$ 的窗。$\mathcal F_{i,t}$ 给出 $D_i$ 外全部第一坐标、$A_i$ 外噪声及其余本色标记的私有数。假定 $b_i$ 只读自己独立的私有数和支在 $D_i$ 内部的单色报告，信号落在中心半边长盒内。若有共同设计，以下坏概率按给定设计计算。

* 给定外部第一坐标，内核单色真表的密度相对其真实边缘在 $e^{\pm C}$ 内，由[同轴两端的逐点双向界](../risk/orthogonal.md)。费用按中心盒到外部的接线，故与试验大小、$R$ 和报告数无关。相同结论适用于任意私有处理。于是只要 $E b_i\le e^{-C}\eta_*$，就有 $E[b_i\mid\mathcal F_{i,t}]\le\eta_*$。若只在固定扩大自由盒中验证了坏概率，先用[分离删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)再付固定常数。
* 在 $A_i$ 各窗中减去已知的盒外贡献。所余信号向量 $V$ 按[块内信号矩](../aperture/resample.md#原格磁窗的验证)有任意固定 $a$ 的 $E[e^{a|V|^2}\mid\mathcal F_{i,t}]\le C_a$，因该文先给全部外角的界与外角无关。此处 $C_a$ 可以依赖 $D_i$ 的固定物理边长及模板平方和。给定 $V$ 后，本块为方差 $(u+t)$ 的高斯平移。由高斯 Poincaré 先管给定 $V$ 的方差。剩余条件均值方差也至多付前者的常数倍，见[两份移位高斯的比较](../aperture/resample.md#高斯降级的统一收缩)。具体固定一份 $v'$ 在有至少一半概率的定半径球内，比较 $v,v'$ 两份均值之差平方，至多是 $v'$ 下方差乘 $e^{|v-v'|^2/(u+t)}-1$。先平均 $v$ 再平均球内 $v'$ 即得 (3)。

因此上述单色报告只须检验本地平均坏概率，随后可用 (4)。对于有固定比例额外噪声的真实得分，报告通道在所求导数下不变时，弱表得分正是较强表得分的条件平均。共同设计先逐项使用再积分即可。

[完整保护网](../pulse/rigid.md#从有限盒到全部远端)的实际标记还读真角，强表也有两色。本页没有将其改为单色报告事件；尤其给出两色外报告后，不可将上面对第一坐标的密度比较直接用于完整外真角。
