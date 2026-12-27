# 在真实磁标量上读圆周转动的误差

**研究推导，待复核。** 在[任一磁聚点](cluster.md)中，用[物理自旋的记号](spin.md)。本页使 Pauli–Lubanski 的两端项直接消失，保留两份有定义的交叉项。取 $\mathcal X$ 为如下向量的复线性张成，
$$
         \eta=V(G)\int \omega(a) U(a)\phi(\psi)\Omega\,da .
$$
其中 $V$ 为右楔推进，$G$ 是[频率高斯](gaussian.md#试验空间)，$\psi$ 为右楔内紧支实 Gevrey 磁窗，$a$ 是庞加莱群参数，$\omega$ 为小支撑光滑群平均，移动后的支撑仍在右楔内紧集。该空间在磁一次空间稠密，由楔内磁窗的正谱循环性及近似恒等即得。

## 交叉项

设 $f$ 实光滑紧支。若 $\xi,\eta\in\mathcal X$，则
$$
 \boxed{\begin{split}
     &\langle \mathcal W P_f\xi,Q\eta\rangle
                     +\langle Q\xi,\mathcal W P_f\eta\rangle \\
     &\qquad=\langle\xi,
        (pP_{y^2 f'-2y f}+Q P_{f'}+2B P_f-2B P_{y f'})\eta\rangle .
 \end{split}}                                                       \tag{1}
$$
这里 $B=P_{\rm id}=pY$。左侧采用负阶图与正阶图的配对，右端是[圆周能量形状的角导数](spin.md#二次剖面和圆周)。同理有[双交换 (2)](spin.md#双交换)的一般紧支 $g$ 版本，仍只保留两交叉项。没有把 $\mathcal W\eta=0$ 用于 $P_f\eta$，后者可能含有非零物理自旋。

## 一枚无界磁窗的代价

取[磁点带上幂](../modular/local.md#两端留白) $d_+<1$。只要
$$
                       \frac14+\frac{d_+}2<t<\frac34 ,
$$
则对某个固定 $m$ 有
$$
             |\langle Nw,P_f\eta\rangle|
                      \lesssim_{\eta,t,f}\|(1+H)^t (1+p)^m w\|.    \tag{2}
$$
下面给出在逼近中一致的估计。

以步长 $\epsilon$、预定高阶精度 $J$ 的指数差分代替 $\phi(\psi)$，群平均及推进高斯不变，所得 $\eta_\epsilon$ 属于[有界制备空间](gaussian.md#试验空间)。先不作推进高斯，以 $A_\epsilon$ 表群平均后的有界制备。对任意很小的 $\delta>0$，
$$
    \|A_\epsilon w\|+\|A_\epsilon^*w\|
                      \lesssim\|(1+p)^2(1+H)^{d_+/2+\delta}w\| .
                                                                    \tag{3}
$$
事实上差分在自变量 $\lambda$ 上的模至多 $C_J|\lambda|$，由零次矩消去和 $|e^{ix}-1|\le |x|$ 即得。故只需对固定紧集内平移转动后的单个磁窗证明同一界。在 $H\le M,p\le L,\ M,L\ge1$ 上，推进平衡给磁点的双带界 $C(ML)^{d_+/2}$。输入在此带内，输出超出 $H\le 4M,p\le 4L$ 时按二幂分带，在超过的方向由涂抹窗积分分部得到任意负幂。具体可在该方向以谱转移截止卷积原窗，截止取在相应输出带的固定倍数上，在实际转移范围内恒一。缩放后核的 $L^1$ 范数一致有界，先对原窗微分任意固定次，再除去该方向相应的转移幂即可。故输入带到任意输出的范数仍至多 $C(ML)^{d_+/2}$。将输入的 $M,L$ 二幂段以略大的幂作 Cauchy 得 (3)。固定小群参数的窗族有统一的各阶导数界。

$A_\epsilon$ 与 $H$ 的任意固定次交换子同样满足 (3)，因导数只落到群平均核上。于是对 $s\ge0$，
$$
   \|(1+H)^s A_\epsilon w\|+
           \|(1+H)^s A_\epsilon^* w\|
               \lesssim \|(1+p)^2(1+H)^{s+d_+/2+\delta}w\| .
                                                                    \tag{4}
$$
可先用整数阶的乘法法则，再在幂图范数间插值。上述常数依赖于差分精度，不依赖于步长。

## 两端收敛的图

按[高阶差分和高矩](quadratic.md#磁多项式)，对任意固定的群导数和任意固定的 $p,Q$ 幂图范数，$\eta_\epsilon-\eta$ 是 $O_J(\epsilon^J)$，此处群平均核固定不变。若先取差分后微分，把微分移到固定核上即可。对于真实 $g=y^2$ 或光滑有界、$g'$ 紧支的剖面，取 $t<s<3/4$，则对任意给定固定 $m$，
$$
     \|(1+p)^m(1+H)^s P_g\eta_\epsilon\|\lesssim\epsilon^{-1},
     \qquad
     \|(1+p)^m(1+H)^s P_g\eta\|<\infty .
$$
第一式因为群平均的算子导数代价为 $C_J\epsilon^{-1}$，对 $\epsilon A_\epsilon$ 用[抛物线正则性](quadratic.md)及其证明即可；第二式即该文磁多项式结论。故 $J$ 充分大时插值有
$$
        (1+p)^m(1+H)^t P_g\eta_\epsilon
                     \longrightarrow (1+p)^m(1+H)^t P_g\eta .     \tag{5}
$$
同样适用于对 $\eta$ 或 $\eta_\epsilon$ 先取任意指定的群导数；对 $B$ 的作用只须将导数移到群平均核，并使推进高斯多乘实指数。

[一阶 $v$ 矩的证明](bandwidth.md#一阶-v-矩)中，$D_{f'}$ 的真空估计需另一槽付 $s_0>1/4$ 阶的 $H$。对 $A_\epsilon$ 用 (4)，取 $s_0+d_+/2+\delta<t$，于是消去 Tomita 权后此项由 (2) 的右侧一致上盖。式中的 $i[H,P_k]$ 项，$k'=f-yf'$，用 (5) 及 $1-t<3/4$，将 $J$ 取得充分大使 (5) 也在 $1-t$ 阶成立即可。其余项只用制备向量的固定阶群导数。这证明 (2) 在 $\eta_\epsilon$ 上一致成立。对物理光滑 $w$，由 $P_f\eta_\epsilon\to P_f\eta$ 取得原向量的 (2)。再按[交图稠密性](gaussian.md#一槽图界)延拓，故对偶读数在所给负阶图上弱收敛。

按[去掉轨道项](spin.md#双交换)，用 (5) 控制 $HBP_f$ 一项，另两项用 $N$ 和群导数界。遂有 $\mathcal W P_f\eta_\epsilon$ 在这一负阶图上弱收敛到 $\mathcal W P_f\eta$，可多取固定 $p$ 权。另一槽按 (5) 强收敛，故两交叉项可各自取极限。$\mathcal W$ 消去磁一次向量，因磁场为标量，其真空向量的轨道上 $N=-i(k\partial_p+2H\partial_k)$，不要求质量谱齐次。于是[四项式 (3)](spin.md#双交换)的两端项在极限为零，余下即 (1)。
