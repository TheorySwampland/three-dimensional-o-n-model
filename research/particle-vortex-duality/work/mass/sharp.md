# 临界磁流投影取等时，有限标度磁化率已足以开质量

**条件定理，研究推导待复核。** 采用[临界投影取等传给升温](../radial/purity.md)的全部条件及同一条真实热列。特别包括标准柱曲率一致有界、[单标热尺度](../thermal/block.md)的 $d_0<2$、磁尺度上界 $\Delta_*<1$，临界磁共形场有 $1/2<\Delta<1$，原流的临界互离单次配对由磁初级实现且一处真空投影取等。这里没有证明这些临界条件。沿 $b_R(t)=\beta_\chi-t/T_R$ 取 $0\le t\le t_0<\infty$ 的共同极限，$T_R=R^3p_R$，记
$$
      y=3-d_0>1,\qquad \mu=\mathfrak m(t)=\lim_R R m_{\rm ax}(b_R(t)),
      \qquad G_t(L)=\langle\Phi_t(0)\cdot\Phi_t(L e_0)\rangle .
$$
$G_t$ 用临界磁单位，$\Psi_t(H)$ 是该单位下[真实齐次磁增压](../thermal/equation.md)，齐次原格纵场为 $H/(R^3v_R)$，$v_R^2=X_R/R^3$，$X_R$ 为临界点积盒和。

## 结论

任选
$$
        1<\theta<2y-1,\qquad
                    a=2+\frac{2-2\Delta}{\theta}<3 .
$$
则有
$$
     \boxed{\qquad
        G_t(L)\ge c L^{-a}
                   \qquad (L\ge1,\ \mu L\le1).
            \qquad}                                                 \tag{1}
$$
常数可以在剂量紧段共用。特别地
$$
  \boxed{\begin{aligned}
       \mu>0
       &\quad\Longleftrightarrow\quad
            \int_{\mathbb R^3}G_t(|x|)\,d^3x<\infty \\
       &\quad\Longleftrightarrow\quad
          \liminf_{H\downarrow0} H^{-6/(6-a)}\Psi_t(H)=0\\
       &\quad\Longleftrightarrow\quad
              \liminf_{L\to\infty}L^a G_t(L)=0 .
   \end{aligned}}                                                   \tag{2}
$$
也等价于极限磁增压在零点的有限二阶响应，或显式的某列 $H\downarrow0$ 上 $\Psi_t(H)=O(H^2)$。无需另给正磁场的横向屏蔽，亦无需先证明原格磁化率收敛。[不用临界投影时的判据](probe.md)则还用一份正场质量输入和更高阶压强。

证明改进[远尾的原有幂次](tail.md)。原论证直接在流和磁包的反射平方中换温，误差只略好于一次。下文用[单镜到整壳的任意幂 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)使**任一端**回到临界就能压低整个配对。剩下的是两处互离小盒同时改温的双差，费用是两个局部剂量的乘积。

## 单端在临界时的整壳预测

取[磁包 (2)–(3)](../radial/purity.md#固定磁腿数的任意精度制备)，最高腿数 $q$ 固定。任意预定 $A>0$ 都可重新选择有限个光滑核，腿数上界不变。在半径 $h$、中心 $x$ 记
$$
                  R_{h,i}(x)=j_i(x)-J_{h,i}(x).
$$
临界中它在距反射面 $u\ge2h$ 处的平面反射范数至多 $C_A u^{-2}(h/u)^A$。这是该页 (3) 在半径 $u$ 的球上用嵌入收缩。允许任一分量及法向镜，法向分量的反号随读数一同反射。

固定小的物理尺度 $s$ 和 $0<\delta<\delta_0$，$h=\delta s$。取 $N=\lfloor sR\rfloor$，$l=\lfloor N/100\rfloor$，$r=\lceil 3hR\rceil$。先固定 $s,\delta$ 送 $R$，下列上极限的常数不依赖 $s,\delta$。在一枚格点 $x$ 附近，记 $Z_x^b$ 为
$$
           s^2\left[ R^2 j_{b,i}(x)-J_{h,i;R}(x/R)\right] .
$$
这里 $j_{b,i}(x)=b\sin\nabla_i\theta_x$，$J_{h,i;R}$ 将同一光滑磁核代入原格磁场 $\Phi_R$，每个积分按网格体元，中心可统一取键中点。中心作半步调整及相应反射不影响下列分离极限。$Z_x^b$ 支在 $x+Q_r$。记 $m^b_u(Z)$ 为在该中心 $Q_{4u}$ 真实齐次自由盒内，给定 $\partial Q_u$ 后条件均值的一阶范数。对 $b=\beta_\chi$ 或 $b=b_R(t)$ 有
$$
               \limsup_R m_r^b(Z_x^b)\le C_A\delta^{-2}.            \tag{3}
$$
流项用[单键整壳预测](../shell/edge.md)乘 $s^2R^2$。该预测也可由[单镜到整壳 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)和[真实单流逐距离上界](../thermal/rate.md)在所有 $b\le\beta_\chi$ 作出。具体地对单键，起始小径用有界性，镜范数为 $O(u^{-2})$，在 (11) 取大于二的幂。该证明只用有限图的临界柱上盖和小接线幂，由补边至临界仍有这些界，原格谱锥在所用温区一致，故也适用于移动齐次温度。磁包用逐色 Wick 及临界二点上盖，固定核内部腿互离，每腿 $h^\Delta$ 正好补偿该尺度的磁单位。具体由临界分离核收敛，在固定 $h$ 先送格距，任一此类腿对上盖 $\le C_A h^{-2\Delta}$。这给 (3)。也可直接对 $m_l^b$ 作相同粗估计。

记 $c=\beta_\chi$。只对临界端有更强的
$$
               \limsup_R m_l^c(Z_x^c)\le C_A\delta^{A}.             \tag{4}
$$
在 (11) 用幂 $A+2$，从 $r$ 走到 $l$。首项由 (3) 不超过 $C_A\delta^A$。对 $2r\le k\le l$，令 $t_k$ 为 $Z_x^c$ 在距中心 $k$ 的整格镜处的全格反射范数。沿任意 $k/R\to u$ 的子列，由固定 $s,h$ 下的互离核收敛和上述临界平面范数，
$$
               \limsup_R t_k\le C_A (s/u)^2(h/u)^A .
$$
磁包核内部各点互离且两包之间有空隙。取最大项的子列再取 $u$，故 $\limsup_R\max_{2r\le k\le l}(k/l)^{A+2}t_k\le C_A\delta^A$。这证明 (4)。没有在格距极限后将任意壳函数直接当作外部磁词。

## 两个盒的真实温变

用法向分量 $i=0$，取非负积分一的光滑时间窗和空间窗的积 $g_s=s^{-3}g(\cdot/s)$，支在 $2s<t'<3s,\ |\mathbf x|\le s$，另取其时间镜像。记 $Z_+,Z_-$ 为上述 $Z_x$ 按这两张窗作格胞平均，负端含反射反号。取两个互离区域 $D_+,D_-$，各包含本窗中心的所有 $Q_{8l+2}$，支在大小固定倍数 $N$ 的盒内。两端皆取到所有相关键。在全格实际背景 $b=b_R(t)$ 上，分别于两区加入 $u/T_N,w/T_N$ 的耦合。记
$$
      F_R(u,w)=\mathbb E_{u,w}[Z_- Z_+],
                   \qquad \lambda=(c-b)T_N\le C_{t_0}s^y .
$$
两端的 $j$ 均用该处改动后的实际耦合，相位导数在互离两端正好读出该乘积。

在四个角 $u,w\in\{0,\lambda\}$ 中，只要一端参数等于 $\lambda$，该端所有 $Q_{4l}$ 有完整临界规格。对各中心对先取内核预测，按[分盒 (3)](../thermal/pair.md#用自由盒一阶范数预测多个标签)切出两只 $Q_{4l}$ 的自由盒。切口曲率只用逐边 $\le c$，两盒内部可用不同齐次耦合。由 (3)、(4) 和粗估计 $m_l^b\lesssim_A\delta^{-2}$，
$$
      \limsup_R\big(
         |F_R(0,\lambda)|+|F_R(\lambda,0)|+|F_R(\lambda,\lambda)|
                    \big)\le C_A\delta^{A-2}.                       \tag{5}
$$
各中心求和只付两张窗的一阶范数。这里对有符号的 $Z_x$ 始终先预测再取绝对值。

在整个矩形 $0\le u,w\le\lambda$ 内还有
$$
                  |\partial_u\partial_w F_R(u,w)|
                                \le C_{A,t_0}\delta^{-K},
                            \qquad K=4+6q .                         \tag{6}
$$
事实上以 $N$ 作格距分母，原齐次温变的参数 $-(c-b)T_N$ 有界，两份表及其支撑也固定有界。用[真实背景上的紧支热表 (1)](../thermal/repeat.md#结论)对分子和分母统一减除、再取商，实轴分母有正下界。流项中心加权后正是一份固定光滑流窗，互离的两个相位导数无同边项。磁包在该单位下有外因子 $O(\delta^{-2})$，每个磁腿窗上确界费用至多 $C_A\delta^{-3}$，因为 $h^\Delta v_N/v_R$ 在先送格距时为 $O(\delta^\Delta)$。对多腿核按固定内部变量的可绝对求和 Fourier 展开即可，中心平均不增加费用。两端合计给 (6)，也可按[同一包的尺度费用 (4)](../radial/purity.md#以宽度更小的磁包测一枚流)处理。$K$ 不依赖差分精度 $A$。上式只需在每个固定 $s,\delta$ 上对充分大 $R$ 有效。

由 (5) 和对 (6) 的两重积分，回到原来的两个热端。固定 $s,\delta$ 作共同格距极限，得
$$
        \boxed{\qquad
          s^4\|[R_{h,0}(g_s)]\|_t^2
               \le C_A\left(\delta^{A-2}+s^{2y}\delta^{-K}\right).
             \qquad}                                                \tag{7}
$$
反射平方的符号由时间分量的反射规定。整个论证只在两个小盒互离的几何中做局部热导数，没有要求远处温变可逐阶微分。

## 远处磁核

给定 $1<\theta<2y-1$，先选 $\epsilon>0$ 足够小，再选 $A$ 足够大，使
$$
       b_*=\min((A-2)\epsilon,\,2y-K\epsilon)
                              >1+(1+\epsilon)\theta .
$$
取 $\delta=s^\epsilon$，$h=s^{1+\epsilon}$。按[反射差的正质量谱 (7)–(8)](../radial/purity.md#为什么允许用-lorentz-谱分解)，(7) 将两份差谱在 $[0,1/s]$ 的总质量压至 $C s^{b_*-1}$。因此[远处读磁包的估计 (2)](tail.md#在远处读磁包的误差)给
$$
           \|[R_{h,0}(L,\mathbf0)]\|_t^2
                                      \le C h^\theta L^{-3}
                    \qquad(L\ge1).
$$
同一证明的高能尾只用 $e^{-L/s}$ 和磁包固定反幂。由[实际流逐距离下界](../thermal/rate.md)，当 $\mu L\le1$，$j_0$ 的反射范数平方至少为 $c L^{-4}$。选 $h=c_1 L^{-1/\theta}$，$c_1$ 充分小，磁包反射平方也至少是此阶。按[两条跨组磁边](tail.md#在远处读磁包的误差)，
$$
              c L^{-4}\le\|[J_{h,0}(L,\mathbf0)]\|_t^2
                                    \le C h^{4\Delta-4} G_t(L)^2 .
$$
得 (1)。由于 $\theta>1$ 且 $2-2\Delta<1$，本次的 $a$ 严格小于三。

## 零场和非零场的读数

当 $\mu=0$，由 (1) 得盒和至少 $c L^{3-a}$。若 $0<\mu\le1/2$，积分至 $1/\mu$ 给
$$
            \int_{\mathbb R^3}G_t(|x|)\,d^3x
                              \ge c\,\mu^{-(3-a)} .
$$
若 $\mu>0$，由正谱及临界上盖，原点附近可积，远处指数衰减，故总量有限，且 $L^aG_t(L)\to0$。由[热磁状态方程 (1)](../thermal/equation.md#结论)，$2\Psi_t(H)/H^2$ 趋于总量的一半，包括无穷。

还可在 $\mu=0$ 时直接量化到严格低于二次。取整数 $L\ge4$，由该页 (2)，
$$
 \begin{aligned}
       \Psi_t(H)
          &\ge L^{-3}\log \mathbb E
                     e^{H\Phi_t^1(\mathbf1_{[0,L)^3})}\\
          &\ge L^{-3}\log(1+c H^2 L^{6-a}) .
 \end{aligned}
$$
第二行只取双曲余弦的二次项，磁二点积分内保留正比例的距离为 $L/4$ 到 $L/2$ 的点对。取 $L\asymp H^{-2/(6-a)}$，便有 $\Psi_t(H)\ge c H^{6/(6-a)}$。同一下界在 $0<\mu\ll1$ 且 $C\mu^{(6-a)/2}\le H\le c_0$ 时仍成立。正质量时 $\Psi_t(H)=O(H^2)$，这就证明 (2)。

若另有[全部格距上的放缩律](tail.md#一条全格距热曲线的特例)，只需在任一正剂量判断磁化率或相应的低次压强上界。零场磁窗出现严格损失本身还不保证这个上界。
