# 近恒定磁场的粗标量行列式

**研究推导，待复核。** 用[整环面标量积分](lift.md)的软钉、块树和复行列式。以下只用一份确定的细圆周联络，无须选全域小实代表。

## 结论

固定 $s=5^j$，$j\ge1$，粗周期格步边长 $n$，细周期格步边长 $sn$。记 $\theta\in\mathbb R^3$ 为每粗面的平均磁通，按一单位 $2\pi$。细面主角 $F$ 满足
$$
     dF=0,\qquad F=\frac{2\pi}{s^2}\ast^{-1}\theta+dw,
        \qquad s^2\|dw\|_\infty\le\delta,\qquad
                       2\pi|\theta|+\delta\le\rho\ll1.              \tag{1}
$$
$w$ 是周期实键表，允许任意大。$\theta n^2$ 必为整数向量。用[实树](../diagonal/tree.md#在各级块树上置零)给出每个 $s$ 块内的相位。任意块常相位不改行列式。以 $A$ 表此联络，$K_A$ 为[软钉消元核](lift.md#结论)。

对无限格近邻简单随机游走 $S$ 定义
$$
   d_*(v)=\sum_{l\ge1}\frac1l
       E_0\left[\mathbf1_{\{S_l=0\}}
        (1-\cos(2\pi v\cdot\mathcal A_l))\right],\qquad
   \mathcal A_l=\tfrac12\sum_{r=0}^{l-1}S_r\times S_{r+1}.
$$
给定 $0<\tau\le1$，有
$$
 \boxed{\begin{aligned}
   \frac1{n^3}\log
       \frac{\det(K_A+\tau I)}{\det(K_0+\tau I)}
       &=s^3 d_*(\theta/s^2)
          +O\!\left(\tau+\delta^{3/2}
                       +\rho^2(1+|\log\rho|)^C\right)+o_n(1),\\
   \lim_{s\to\infty}s^3d_*(\theta/s^2)
       &=\lambda|\theta|^{3/2},\qquad
          \lambda=\sqrt{4\pi}\,\alpha
                   =\frac{\eta(3/2)}{\sqrt{4\pi}} .
 \end{aligned}}                                                     \tag{2}
$$
$\eta$ 为 Dirichlet eta 函数。第一式余项常数与 $s,n,\theta,\rho,\delta,\tau$ 无关，$o_n(1)$ 在固定 $s,\tau,\rho$ 后随边长消失，对所述联络一致。第二式可令 $\theta$ 同时趋于给定有限向量。两式按复标量计，不再除二。

## 两份软钉

在[合并高斯消元](../convex/magnetic.md#跨层极小化)中比较两种消元次序。记
$$
   L(u)=\log\frac{\det(s^2\mathcal L_A+u P_s)}
                          {\det(s^2\mathcal L_0+u P_s)},\qquad
   \nu=\alpha_s\tau/(\alpha_s+\tau) .
$$
则
$$
          \log\frac{\det(K_A+\tau I)}{\det(K_0+\tau I)}
                                =L(\nu)-L(\alpha_s).                \tag{3}
$$
分子对应的联合型是 $(u,\mathcal L_Au)+\alpha_s\|Z-\sqrt{s}\,p_su\|^2+\tau\|Z\|^2$。先消粗变量给 $\nu$，先消细变量给 $\alpha_s$ 和 $K_A+\tau I$。平坦分母消去公共常数。

**弱软钉。** 对任一给定 $0<\zeta\le1$，在 $L(\nu)$ 两份算子同加 $\zeta I$，再将 $\nu P_s$ 减到零。后一步的每粗站对数代价至多 $C\nu$。事实上，对 $0\le u\le\nu$，
$$
  \operatorname{Tr}\left[(s^2\mathcal L_A+\zeta I+u P_s)^{-1}P_s\right]
          \le \operatorname{Tr}\left[(s^2\mathcal L_A+\zeta I)^{-1}P_s\right]
          \le C n^3 .
$$
每块只读一枚归一常向量，用[有质量逆的逐路径支配及块均值](lift.md#小正质量及圆盘截断)即可。充分大边长的门槛可依赖 $s,\zeta$，常数独立。第一步加 $\zeta$ 在每粗站的误差至多 $C s^3\zeta/\nu$，用 $s^2\mathcal L_A+\nu P_s\ge c\nu I$。故可先送 $n$，再让 $\zeta\downarrow0$。

对细环面每个根 $x$，由 $S$ 的平移在无限覆盖格上读闭路，联络以周期延拓。写
$$
  b_l(A)=\frac1{(sn)^3}\sum_x E_0\left[
       \mathbf1_{\{S_l=0\}}\left(1-\cos\oint_{x+S} A\right)\right].
$$
只读真正回到原点的步列。实际正质量对数行列式差的级数另含绕圈，但长度至少 $sn$，对固定 $s,\zeta$ 其每粗站绝对值至多 $2s^3\sum_{l\ge sn}p_\zeta^l/l=o_n(1)$，其中 $p_\zeta=6/(6+\zeta/s^2)$。由[有质量行列式级数](../convex/pinned.md#有质量回路界)和 $b_l(A)\le C l^{-3/2}$，在非绕圈部分可去掉 $p_\zeta^l$，每粗站误差对固定 $s$ 在 $\zeta\downarrow0$ 一致消失。综上
$$
           n^{-3}L(\nu)=s^3\sum_{l\ge1}b_l(A)/l
                                  +O(\tau)+o_n(1).                 \tag{4}
$$
此处是两边差的上极限估计，不需要给每个 $n$ 选同一正则质量。

## 对根求和消去扰动的一次项

可收缩闭路在恒面部分的相位模 $2\pi$ 为 $u=2\pi \theta\cdot\mathcal A_l/s^2$，与根点无关。其余相位取实数 $v_x=\oint_{x+S}w$，由覆盖格上闭路可填面即得相位分解。固定闭步列，平移平均给
$$
                     \sum_x v_x=0 ,
$$
因为每一正向步和反向步在所有根上的和只差符号，各方向步数配平。故在 $\cos(u+v_x)-\cos u$ 中一次项严格消失。其余项绝对值按根平均至多为 $v_x^2/2$ 的平均，也可用两倍回返概率。由[闭桥面积估计](../gauge/coulomb.md#闭游走的充分条件)，
$$
 \left|b_l(A)-E_0\big[\mathbf1_{\{S_l=0\}}(1-\cos u)\big]\right|
     \le C\min\{l^{-3/2},\sqrt{l}\,\delta^2/s^4\}.                 \tag{5}
$$
所引估计直接用有限周期根点的 Fourier 和。步列仍在无限格闭合，故零频恰消失，逐个非零频率的两半鞅界不变。特别无须将 $w$ 自身按小势限制。按 $l=s^2/\delta$ 分段，乘 $s^3/l$ 后求和给 $C\delta^{3/2}$，$\delta=0$ 时误差为零。另一方面，恒面本身的损失用两半桥面积的二阶矩，同样有
$$
            b_l(A)\le C\min\{l^{-3/2},\sqrt{l}\,\rho^2/s^4\}.
                                                                    \tag{6}
$$
确实在未限制的半程，面积增量 $S_r\times(S_{r+1}-S_r)/2$ 为鞅差，二阶矩总和至多 $C l^2$，另一半只付 $C l^{-3/2}$ 的转移概率。逆行的后半作同样计算。

## 原软钉只留二次量

对 $L(\alpha_s)$ 用[带钉积分的一次和二次项](../gauge/finite.md#带钉积分的一次和二次项)，从 $s^2\mathcal L_A+I$ 插到 $s^2\mathcal L_A+\alpha_sP_s$。记
$$
       p=\frac6{6+s^{-2}},\qquad
       U_s=\alpha_sP_s-I,\qquad
       Q_r^A=(s^2\mathcal L_A+I+r U_s)^{-1},\quad 0\le r\le1.
$$
齐次质量对数行列式及一阶恒等迹合计，每粗站为
$$
        s^3\sum_{l\ge1}(1+(1-p)l)p^l\,b_l(A)/l+o_n(1).
$$
绕圈的尾仍对固定 $s$ 一致趋零。用 (6) 第二个界及 $(1+(1-p)l)p^l\le C e^{-cl/s^2}$，其上界为 $C\rho^2+o_n(1)$。

剩余项逐个 $s$ 块 $E$ 取迹，正是[软钉局部修正 (8)](../determinant/pin.md#软钉修正的局部极限)的
$$
 \begin{aligned}
     &\alpha_s\operatorname{Tr}_{E}[(Q_0^A-Q_0^0)P_s]\\
     &\quad-\int_0^1(1-r)\operatorname{Tr}_{E}
           [Q_r^A U_s Q_r^A U_s-Q_r^0 U_s Q_r^0 U_s]\,dr .
 \end{aligned}
$$
此处用该文[远区密度 (10)](../determinant/pin.md#远区的软钉密度)的局部证明。为说明适用范围，逐块以 $R=\lceil C_0\log(1/\rho)\rceil$ 个块截成 Dirichlet 盒，截断代价至多 $C e^{-cR}$。确实每块都满足 $s^2\sup|F|\le \rho$，所以沿插值的分母有统一隙、每块列的 Hilbert–Schmidt 范数有共同上界，所引文 (9) 适用。该截断只要求距离而不要求外部回到平坦联络。

盒内沿坐标树取实势 $a'$，有 $s\|a'\|_\infty\le C R\rho$。在 $u a'$，$|u|\le1$ 下把树相位移到 $P_s$ 上，块投影及分母在自身型范数下的一二阶导数分别由 $C R\rho$ 和 $C(R\rho)^2$ 控制。前者用树路总长 $O(s)$，后者用插值中的统一隙及磁梯度控制。每个有限盒逆的 Hilbert–Schmidt 范数至多 $C R^{3/2}$，由该页磁 Dirichlet 热迹计数。预解式给其一、二阶导数的同一范数至多 $C R^{3/2}(R\rho)^j$，$j=1,2$。故所示每块修正的二阶导数至多 $C R^3(R\rho)^2$，投影的一阶迹项还用了单块有限秩。局部迹在 $u=0$ 为零，且为偶函数。事实上所有投影和磁算子在 $u\mapsto-u$ 下作复共轭，单块迹为实数，因为 $P_s,U_s$ 不混合各块，二次迹可先取 $Q_r^A U_s Q_r^A$ 的 Hermitian 压缩再乘该块 $U_s$。Taylor 式及足够大的 $C_0$ 得
$$
             n^{-3}|L(\alpha_s)|
                       \le C\rho^2(1+|\log\rho|)^5+o_n(1).         \tag{7}
$$
未使用软钉矩阵本身有正的游走展开。(3)–(5) 与 (7) 证明 (2) 第一行。

## 常场的系数

取 $t_l=l/(3s^2)$。由[固定时长桥与面积](../determinant/field.md#固定时长只见局部常场)在常场上的证明，当偶数 $l$ 满足 $t_l\to t>0$，有
$$
 \frac{s^3}2 E_0\!\left[\mathbf1_{\{S_l=0\}}
                   (1-\cos(2\pi\theta\cdot\mathcal A_l/s^2))\right]
       \longrightarrow W_t(\theta)
       =(2\pi t)^{-3/2}
               E_0^{\rm br}[1-\cos(2\pi t\,\theta\cdot\mathfrak a)] .
$$
右端 $\mathfrak a$ 是时长一的标准布朗桥面积向量。这里没有根点的空间积分。偶长度权 $2/l$ 正是时间格宽除以 $t_l$。由 (6) 的常场版本，以上左端至多 $C\min(t_l^{-3/2},|\theta|^2 t_l^{1/2})$，对 $dt/t$ 可积。故
$$
          \lim_{s\to\infty}s^3 d_*(\theta/s^2)
              =\int_0^\infty W_t(\theta)\,\frac{dt}{t}
              =\sqrt{4\pi}\,\alpha |\theta|^{3/2}.
$$
最后一式用[面积积分与单荷系数的换算](../determinant/field.md#时长减除换成空间减除)。支配界在 $\theta$ 紧集上一致，固定时长的证明也允许 $\theta$ 收敛，得到 (2)。
