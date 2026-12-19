# 按镜面通量加权的倍荷定向数

三维最近邻零场铁磁 XY，固定 $\beta_\chi\le\beta\le\beta_m$，无限体积自由态。记
$$
 G_j(x)=\langle z_0^j\bar z_x^j\rangle,\qquad g_j(t)=G_j(t e_0),
 \qquad X_R=\sum_{|x|_\infty\le R}G_1(x).
$$
关于过键面 $x_0=-1/2$ 反射，星号记镜像。对 $t\ge2$，取 $x=(t,0)$，$y=(0,z)$，$z\in\mathbb Z^2$。使用[同缝的两角分解](sector.md)，$h_x=0,h_y=\beta$。本页给出不同于[四端有号比较](../os/plane.md)的充分条件。它只涉及两个非负观察量在同一无源重图上的乘积。以下是研究推导，尚待复核。

## 有限图的两个量

固定正整数 $m$，先取容纳各点的反射对称自由盒。用[跨荷比较式 (7)](sector.md#跨电荷的逐项排序)的无源重数律。在水平重数 $M$ 上，以 $N_h$ 记净出量为 $h$ 的定向数，定义
$$
 R_{2m}(x,y)=\frac{N_{2m(x-y)}(M)}{N_0(M)}.
$$
在另一个角层 $\phi$ 上，以 $M$ 和竖向重数固定时插入 $\sin(2m\phi_x)\sin(2\phi_y)$ 的角积分除以无源积分，记为 $\Gamma_m(x,y)$。两量均在 $[0,1]$ 内。第二量的非负性见[三端配对 (4)](sector.md#三端配对)，上界由把辅助点也包括在内的全偶图上零净荷定向数最多即得。具体地，两个相同净荷定向按同向边分拆后可用对边数归纳的[定向数极值](../os/cable.md#一个定向数极值)。

这两个量在无限体积仅以下列两种期望出现。固定 $x,y$ 先送各个有限图的半空间盒穷竭，右边的自旋表达保证了极限。以 $\mathbb E$ 表示这些极限，有
$$
 \begin{aligned}
 \mathbb E\Gamma_m(x,y)
   &=\langle\sin m(\theta_x-\theta_{x^*})\sin(\theta_y-\theta_{y^*})\rangle,\\
 \mathbb E[\Gamma_m(x,y)R_{2m}(x,y)]
   &\asymp_{m,\beta} G_{2m}(t,z)-G_{2m}(t+1,z).
 \end{aligned}                                                               \tag{1}
$$
事实上第二项正是 $T_{2m}(2m,2)$。它与 $T_{2m}(2m,2m)$ 的比较只需在 $y$ 处加权，故不要求 $h_x>0$。具体地，保持 $x$ 的高谐波不动，在[三端配对](sector.md#三端配对)中先完成 $x$ 的积分。为避免对带符号的 $x$ 局部单项式直接用实坐标上界，下一节给出单端的二项式证明。

## 单端改变谐波

更一般地，固定 $p,q,q'>0$，均与 $k$ 同奇偶。只要 $h_y$ 有正下界和有限上界，则 $T_k(p,q)\asymp T_k(p,q')$，无需 $h_x>0$。在三端配对中，记
$$
 W_q(L,A,B)=\sum_{t>0}p_L(t)d_A(p,t)d_B(q,t)
$$
如[该文式 (4)](sector.md#三端配对)。在奇偶相容且 $|q-t|\le B$ 时，固定 $q$ 有
$$
 d_B(q,t)\asymp_q p_B(q-t)\min(1,t/(B+1)).
                                                                            \tag{2}
$$
事实上用对称性从 $|q-t|$ 到 $q+t$ 比较，二项比是至多 $q$ 个相邻比 $(B-s)/(B+s+2)$ 的乘积，超过边界就为零。首因子的差给下界，因为 $|q-t|+1\ge c_q t$。各因子与一的差之和给上界。若终点越界，则 $q+t>B$，仍有这一上界，只须改变常数。

先设 $B$ 大于只依赖 $p,q,q'$ 的充分大常数。当 $t\le B/2$ 时，两个二项质量因下标只移动有界格且远离边缘而可比，故由 (2) 直接比较。若 $t>B/2$ 有任一正项，则 $L\ge t$，且 $A$ 奇偶适配。取 $t_0=p$ 或 $p+1$ 使其与 $L$ 同奇偶。当取 $p+1$ 时 $A$ 为奇数，故 $|t_0-p|\le A$。于是
$$
 p_L(t)\le p_L(t_0),\qquad
 d_A(p,t)\le C_p(1+t)d_A(p,t_0).
$$
第二条由 (2) 及 $p_A(p-t_0)$ 为中央质量可得。另一方面 $d_B(q',t_0)\ge c(B+1)^{-2}$，因为距中央有界格的二项质量至少是 $c/(B+1)$。当 $t>B/2$，$d_B(q,t)\le C e^{-c B}$，由对称符号和的指数 Markov 界即得，且 $t>B+q$ 时为零。故整段尾部被 $q'$ 的一个 $t_0$ 项控制。以上给出 $W_q\le C W_{q'}$。

当 $B$ 有界时，添 $a=|q-q'|$ 条从 $y$ 至 $o$ 的直边。此时 $l_y\le B/2$，故新增级数系数比有固定正下界。对每个原正项都有 $|q'-t|\le B+a$，且奇偶相容，故 $d_{B+a}(q',t)>0$。涉及的 $B,t$ 都属于固定有限集，原项与新项之比有界。保留所有 $A,L$ 和其余配对，添边为单射。两类合并再交换 $q,q'$ 即证所称比较。这也补上了 (1) 对 $m>1$ 的单端步骤。

## 半面上的精确和

在 (1) 中先逐点取极限，再对 $z$ 求和。第一式给出
$$
 \boxed{\quad\beta\sum_{z\in\mathbb Z^2}\mathbb E\Gamma_m(x,(0,z))
      =m\,g_m(2t+1).\quad}                                                  \tag{3}
$$
具体地，把半盒 $\{u_0\ge0\}\cap[-L,L]^3$ 内所有角同时旋转，对 $\sin m(\theta_x-\theta_{x^*})$ 作 Gibbs 分部积分。$L>2t+2$ 时右边正是 (3) 的右端。边界上除过键面外的各条边 $e$ 满足
$$
 |\langle j_e \sin m(\theta_x-\theta_{x^*})\rangle|
       \le C_{m,t,\beta} L^{-5/2}.
$$
事实上沿最大分离方向作反射 Cauchy–Schwarz，流的镜像二点是 $O(L^{-3})$，见[角流衰减](decay.md)。另一侧的镜像二点为 $O(L^{-2})$。为证后者，将正弦的两磁点词按两个实分量展开。每项的总次数为 $2m$，第一、第二分量的次数各为奇数。故[逐分量 Wick 界](../os/cluster.md)要求至少一对第一分量和一对第二分量跨越距离 $cL$，各付 $O(L^{-1})$，由[自由红外界](sharpness/extension.md)得到。辅助常数允许依赖固定的 $m,t$。非镜面边共有 $O(L^2)$ 条，故误差趋零。镜面项由 (1) 非负，这就证明了无逃逸及 (3)。

## 倍荷的面差

对 $k\ge1$ 写
$$
 S_k(t)=\sum_z (G_k(t,z)-G_k(t+1,z)).
$$
在所有 $t\ge2$ 上有
$$
 \boxed{\quad c t g_k(2t)\le S_k(t)\le C t g_k(\lfloor c_0 t\rfloor).\quad}    \tag{4}
$$
小半径出现零时取 $g_k(0)=1$。所有差由[同侧反射](reflection.md)非负。

在 $|z|_\infty\le 4t$ 处，沿时间用正转移，乘子 $(1-e^{-E})e^{-tE}$ 至多为 $(C/t)e^{-\lfloor t/2\rfloor E}$，故每项至多 $C g_k(\lfloor t/2\rfloor)/t$。在 $s\le |z|_\infty<2s$ 且 $s\ge4t$ 的二进环带上，取最大切向轴作转移，原时间轴成了切向。对应乘子为
$$
 |\cos(tp)-\cos((t+1)p)|\le C t |p|^2 .
$$
由时间反射偶性可取余弦。[联合谱锥](../ward/flux/cone.md#联合谱的下界)给 $|p|\le C E$，留下半段正转移后每项至多 $C t s^{-2}g_k(\lfloor s/2\rfloor)$。乘环带面积并用[预测比较](../continuity/prediction.md#逐点的尺度比较)求和即可。

另一方向先说明 $S_k(t)$ 不增。用边长 $L$ 的平面方窗，二点层和除以方窗面积。该读数是正转移的矩，故逐步差递减。差的平移权为两个方窗重叠比例，送 $L\to\infty$，由刚证的绝对可和性可逐项取极限。再取充分大的固定整数 $B$ 使 $g_k(Bt)\le g_k(2t)/2$。于是
$$
 (B-1)t S_k(t)\ge\sum_{s=t}^{Bt-1}S_k(s)
 \ge \sum_{|z|_1\le t} \big(G_k(t,z)-G_k(Bt,z)\big)\ge c t^2 g_k(2t),
$$
最后一步用同侧反射的坐标比较。这里没有要求 $G_k(t,z)$ 自身在整个面上可和。

## 磁二点下界的充分条件

定义
$$
 P_m(t)=
 \frac{\sum_z \mathbb E[\Gamma_m(x,(0,z)) R_{2m}(x,(0,z))]}
      {\sum_z \mathbb E\Gamma_m(x,(0,z))}.
$$
它是以通量为权读出的定向数比，属于 $[0,1]$。由 (1)、(3)、(4)，
$$
 \boxed{\quad c_m\,t g_{2m}(2t)\le P_m(t)\,g_m(2t+1)
                \le C_m\,t g_{2m}(\lfloor c_0 t\rfloor).\quad}              \tag{5}
$$
特别，若 $g_m(t)=t^{-p_m+o(1)}$ 和 $g_{2m}(t)=t^{-p_{2m}+o(1)}$，则 $P_m(t)=t^{1+p_m-p_{2m}+o(1)}$。

若对某个 $\lambda\ge0$ 及一切充分大的 $t$ 有 $P_m(t)\ge c t^{-\lambda}$，则
$$
             g_m(t)\ge c' t^{-1-\lambda}
              \qquad\text{对一切 }t\ge1 .                                  \tag{6}
$$
事实上二端的[绕数对数凹性](../os/terminal.md#两个方向的比较)给 $g_{2m}\le g_m^2$，故 (5) 给
$$
 g_m(2t+1)\le C t^{1+\lambda}g_m(\lfloor c_0 t\rfloor)^2 .
$$
取足够大的固定正整数 $d$，在 $t=2^{j+d-2}$ 应用此式，使 $\lfloor c_0 t\rfloor\ge 2^j$。由距离单调性，$b_j=2^{(1+\lambda)j}g_m(2^j)$ 满足 $b_{j+d}\le C' b_j^2$。若有充分大指标使 $C' b_j<1$，沿该等差子列即会超指数下降，与 $g_m(2^j)\ge c_m 2^{-2m^2j}$ 矛盾。这里用[整数荷基本下界](multiple.md#导数与角向窗口)。再由单调性即得 (6)。

在 $m=1$ 时，若能证明 $P_1(t)\gtrsim t^{-1/2}$，即有全尺度 $g_1(t)\gtrsim t^{-3/2}$ 和 $X_R\gtrsim R^{3/2}$。若 $\lambda<1/2$，则指数还可严格改进。这里没有完成这条通量加权的下界。与[同缝判据](sector.md#中性流与二荷的条件比较)相比，(5) 是从深处的两个镜像磁点出发，并且使用整面求和；不能把固定缝上两键的估计直接代入。

## 不用倍增的反向约束

在同一温区，固定 $m$ 有
$$
 P_m(t)\le C_m t^{1-m}\bigl(\log(2t)\bigr)^{m+1}.                            \tag{7}
$$
对 $m\ge2$ 它给出幂次消失。为证，先把 (4) 的上界改进到同一半径，付一次对数，
$$
 S_j(t)\le C_j t\log(2t)\,g_j(t).
$$
在 $|z|_\infty\le4t$ 上，利用转移的正谱，差至多为 $g_j(t)-g_j(t+1)$。按[奇插入的谱截断](sector.md#临界奇插入的两个尺度幂)，在 $E\le A_j\log(2t)/t$ 时保留 $e^{-tE}$，只将 $1-e^{-E}$ 以上界替换。余部由 $g_j(t)\gtrsim_j t^{-2j^2}$ 吸收。远部在 (4) 的证明里已只需 $g_j(t)$。故
$$
 P_m(t)\le C_m t\log(2t)\,\frac{g_m(t)^2}{g_m(2t+1)} .
$$

令 $d\nu$ 为 $z_0^m$ 的轴向转移概率谱，$g_m(t)=\int e^{-t E}d\nu$。取 $b=A_m\log(2t)/t$，由 $g_m(s)\le g_1(s)^m\le C_m s^{-m}$ 可知
$\nu([0,b])\le e\,g_m(\lfloor1/b\rfloor)\le C_m b^m$ 对充分大 $t$ 成立。于是
$$
 g_m(t)^2\le
    2 e^b \nu([0,b])g_m(2t+1)+2e^{-2tb}.
$$
取 $A_m$ 足够大，用 $g_m(2t+1)\gtrsim_m t^{-2m^2}$ 即得 (7)。在 $g_m(t)\lesssim g_m(2t+1)$ 的尺度上，(4) 中的近部可用 $g_{2m}(t)-g_{2m}(t+1)$。若 $g_{2m}(\lfloor t/2\rfloor)\lesssim g_{2m}(t)$ 也成立，则可直接用 (4) 且近部转移只保留半段，即可去掉 (7) 的对数。

临界点 $\beta_\chi$ 的另一方向，由[荷二的近四次下界](sector.md#全部荷的逐点下界)和 (5)，有
$$
 P_1(t)\ge c\,t^{-2}
          \exp\{-C\sqrt{\log t\,\log\log t}\}.
$$
这里用了 $g_1(2t+1)\lesssim1/t$。它尚未达到 (6) 所需的二分之一次幂。
