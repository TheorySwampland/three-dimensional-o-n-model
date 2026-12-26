# 固定格距的恒磁源压强在零点的精确二次项

**研究定理，推导待复核。** 在[原 GG 的齐次冻结层](../diagonal/bias.md#结论)，任取 $\epsilon,g>0$、正的四次系数及实质量平方增量 $t$。$c=g^2/(4\pi^2)$，$X=*(db+2\pi m)/(2\pi)$。用 $p_t(h)$ 表三向恒磁源 $h$ 的每格点压强增量。$U_{t+}$ 是[无偏右侧真空的零动量系数](../current/zone.md#结论)，用动能归一。固定层仅在末节带回下标 $N$。

## 结论

有
$$
 \boxed{\qquad
         p_t(h)=\tfrac12 c U_{t+}|h|^2+o_t(|h|^2)
                                      \qquad(h\to0,\ h\in\mathbb R^3).
 \qquad}                                                           \tag{1}
$$
包括热压强折点。任取 $a_h\in\partial p_t(h)$，还有
$$
                            a_h=cU_{t+}h+o_t(|h|).
$$
第一式也确定[指定磁密度代价](../diagonal/magnet.md#结论) $I_t$ 的零点行为，
$$
  \lim_{B\to0,\ B\ne0}\frac{2I_t(B)}{|B|^2}
     =
   \begin{cases}
      (cU_{t+})^{-1}&(U_{t+}>0),\\
      +\infty &(U_{t+}=0).
   \end{cases}                                                      \tag{2}
$$
这里 $p_t$ 是**先送环面体积**的极限，不将其 Hessian 自动换成各有限环面的零模。

## 证明

在[零动量留数的强凸比较](../current/modulus.md#结论)已得
$$
      G_t(h)=p_t(h)-\tfrac12 cU_{t+}|h|^2
                      \quad\text{凸},\qquad G_t\ge0.
$$
先设 $t$ 在无偏热压强可微点。给定 $\eta>0$，在[反射调制 (1)–(2)](fold.md#结论)取相应环面和表 $A_n$。对任一实数 $h_j\ne0$ 趋零的列，逐个选足够大的允许 $n_j$，使 $p_{n_j}^\square(h_j e_1)$ 与 $p_t(h_j e_1)$ 的差以及形状误差均为 $o(h_j^2)$。这是固定 $j$ 后的[热力学极限](../diagonal/bias.md#同一周期表的平移拼接)。对表随同均匀原点的局部律再抽收敛列，二点谱 $d\Lambda$ 满足 (2) 的低频和奇异部分控制。故由[调制源上界 (1)](predict.md#结论)，
$$
  \limsup_j 2p_t(h_j e_1)/h_j^2
       \le \int\operatorname{tr}(C_X\,d\Lambda_a)
                                     +c\int\operatorname{tr}d\Lambda_s
       \le c\left(\sup_{0<|q|<\eta}
                        \frac{\|C_X(q)\|}{c}+\eta\right).
$$
右端在 $\eta\downarrow0$ 时趋于 $cU_{t+}$，因为[定层磁通乘子](../current/zone.md#结论)满足
$C_X(q)=c U_{t+}\Pi_T(q)+o(1)$
于零点附近，面心和边起点的酉相位不改变范数。取上极限列即可。两次取小量的次序是先固定调制几何，压强取到二次上极限，再让调制谱向零集中。

一般质量从右侧用热压强可微点 $s\downarrow t$。有 $p_t\le p_s$，且
$$
                              U_{s}\longrightarrow U_{t+}.          \tag{3}
$$
确实 $U$ 随质量不减。在每个非零动量的紧子集上，单侧真空的局部二点收敛及[定层频率导数界 (5)](../current/zone.md#各分量在原点以外的连续性)给乘子逐点收敛。固定 $q\ne0$，用[横向单调性](../lattice/stiffness.md#格点动量的序和闭性)，$cU_s\le C_{X,s;11}(0,q)$。先送 $s\downarrow t$，再送 $q\to0$，得到上界，反向由序。由此去掉可微点限制。

所以 $G_t$ 沿三轴都是 $o(|h|^2)$。由
$$
                0\le G_t(h)\le\tfrac13\sum_{i=1}^3 G_t(3h_i e_i)
$$
得 (1)。对 $G_t$ 用步长 $|h|$ 的各坐标凸差商，得到次梯度式。若 $U_{t+}>0$，(2) 的上界由强凸性，反向在共轭式用 $h=B/(cU_{t+})$。若 $U_{t+}=0$，可用任意固定 $h=L B$，随后让 $L\to\infty$。

## 阈值和有限体积零模

对任一固定层，$t\mapsto U_{t+}$ 右连续，且
$$
 \begin{aligned}
     \inf\{t: U_{t+}>0\}
        &=\inf\{t:\liminf_{h\to0}2p_t(h)/|h|^2>0\}\\
        &=\inf\{t:\limsup_{B\to0} I_t(B)/|B|^2<\infty\}.
 \end{aligned}                                                       \tag{4}
$$
各商均排除零点。用[全频比较 (2)](../current/zone.md#结论)和[任意周期的夹逼](../current/floor.md#结论)，第一项就是 $t_{{\rm C},N}$。因而若 $t_{{\rm M},N}<t_{{\rm C},N}$，则开区间中恒源在每个非零值的增量严格正且在零为 $o(|h|^2)$，密度代价为 $o(|B|)$ 且除以 $|B|^2$ 发散。这里 $o(|B|)$ 因 $p_t(h)>0$ 于 $h\ne0$，等价于 $\partial I_t(0)=\{0\}$。若仅某个非零三向源取到零，按坐标独立反号取平均就有轴向的正宽度平台，所以开区间中确为方向一致的断言。由[大磁荷等式](../current/chemical.md#两个热端点和全部中间态)，该区间仍有 $\lim_{b\to\infty} M_{b,N}/b=0$。

在偶边长正方环面上， $K$ 为真实贯穿周期，沿任意 $t_n\to t$ 有
$$
     \limsup_n n^{-1}\mathbb E_{t_n}K_1^2\le c U_{t+}.              \tag{5}
$$
因为有限格上[实源的方差下界](../gauge/duplicate.md#扇区与源)给
$h^2 n^2\mathbb E K_1^2/2\le\log\mathbb E\exp(n h K_1)$。先固定 $h$ 送体积，质量可变由局部凸收敛或逐点单调夹逼，再用 (1)。特别 $U_{t+}=0$ 时这一零模也收敛到相同系数零，$K/\sqrt n$ 依二阶平均及全部有限矩趋零，后者用有限格 Maxwell 界。$U_{t+}>0$ 时仍未证 (5) 的反向。

## 物理单位与极限次序

若 $g=e\sqrt\epsilon$，$G_{N,t}(H)=\epsilon^{-3}p_{N,t}(\epsilon H)$，则
$$
            \lim_{H\to0} 2G_{N,t}(H)/|H|^2=c_e^2 U_{N,t+}.
$$
设 $t_N\to t$，$G_{N,t_N}$ 在物理源紧集趋于 $G$，则[强凸比较](../current/modulus.md#随格距的结论)和[定层留数上界](../current/floor.md#结论)分别给
$$
 \begin{aligned}
        \limsup_N U_{N,t_N+}
            &\le\liminf_{H\to0} 2G(H)/(c_e^2|H|^2),\\
        \limsup_N U_{N,t_N+}&\le w_{t+}.
 \end{aligned}
$$
两行分别约束两种极限，不能互相代入。上面的局部涡线比较和盒壁互信息估计未给随格距一致的余项，也未排除平台消失但压强仅为 $o(|h|^2)$ 的区域。[物理二次项](physical.md#结论)给两种极限间的进一步比较。
