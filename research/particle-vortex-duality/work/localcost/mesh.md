# 格距与磁密度同时变化的常磁费用

**研究推导，待复核。** 在每层先取热力学极限，随后格距与大磁密度任意联动。这里加强[先取连续极限的三半次项](magnet.md)，同时保留有限格距的周期效应。关键是[回路误差的 Maxwell 平均](average.md)，使误差严格低于三半次幂。

## 结论

沿用原 GG 处方，质量平方平移 $t$ 在固定实紧段。记 $\epsilon=a_N=d5^{-N}$，$C=e^2/(4\pi^2)$，
$$
  J_{N,t}(B)=A_N(t,B)-|B|^2/(2C),\qquad
  d_\epsilon(B)=\epsilon^{-3}d_*(\epsilon^2 B),
  \qquad b_\epsilon=\operatorname{dist}(B,\epsilon^{-2}\mathbb Z^3),
$$
其中 $d_*$ 是[格步常磁场的回路级数](gaussian.md#结论)。存在 $K,m<\infty$，使在一切充分细的固定层及所有 $B$ 同时有
$$
 \boxed{\qquad
     |J_{N,t}(B)-d_\epsilon(B)|
       \le K\min\left\{
       \epsilon^{-2},\quad 1+b_\epsilon^{4/3}\log^m(2+b_\epsilon)\right\}.
       \qquad}                                                     \tag{1}
$$
从而，$\lambda=\sqrt{4\pi}\alpha$ 如[常磁系数](magnet.md#结论)，则
$$
 \begin{aligned}
   J_t(B)&=\lambda |B|^{3/2}
                       +O\big(|B|^{4/3}\log^m(2+|B|)\big)
                                                   &&(|B|\to\infty),\\
   \frac{J_{N,t}(B)}{b_\epsilon^{3/2}}
       &\longrightarrow \lambda
                  &&(b_\epsilon\to\infty,\ \epsilon^2 b_\epsilon\to0),\\
   \sup_B |\epsilon^3 J_{N,t}(B)-d_*(\epsilon^2B)|
       &\le K\epsilon .
 \end{aligned}                                                     \tag{2}
$$
这里 $J_t=A(t,\cdot)-Q$。第二式包括在任何整数平移附近观察的同一过渡。第三式在整个密度空间一致，但不足以直接推出第二式。

## 给定周期后的实面测度

在格步边长 $n$ 的周期格上，令 $F$ 为实际弧度面，按星号读分量，固定 $k\in\mathbb Z^3$。按[整数周期展开 Haar](../diagonal/variation.md#正整数流表示)，所有 $F=db+2\pi m$、$dm=0$、$K=k$ 的角 Haar 与整数计数，推到实面仿射空间
$$
                   F=2\pi k/n^2+\operatorname{im}d
$$
上为 Lebesgue 测度的固定倍数，倍数与 $k$ 无关。也可只读取满足 $|F|<1$ 的部分，此时给定圆周键的整数提升恰有一份，故结论直接用于终点主角窗内的角积分。以下控制的非绕圈项只读面，无须识别平坦纤维的具体条件律。误差对纤维逐点成立。

在粗层写 $F=2\pi k/n^2+gW$。把纯 Maxwell 因子除去常面代价后，剩下 $W$ 的归一律正是[高斯平均引理](average.md#结论)的律，若有面窗则条件于相应的凸集。给定 $k$ 与 $0$ 时都对 $W$ 作同一限制，使限制本身的体积因子完全相消。

## 最细格直接比较

先证明 (1) 的 $\epsilon^{-2}$ 项。此段取 $n$ 为最细边长，$g=e\sqrt\epsilon$、$s=1$。全部周期丢去同一常数，恢复原复标量。给定任意最细圆周键 $A$，标量作用为
$$
         \tfrac12(z,\mathcal L_A z)
              +g^2\sum_x(\kappa |z_x|^4+\beta|z_x|^2),
                       \qquad |\beta|\le C_0 ,
$$
由[原格模型](../gauge/source.md#参数和测试)及[共同反项](../diagonal/counterterm.md#由局部相互作用限制二次系数)。以 $\mathcal L_A+g^2 I$ 的高斯作比较，两者对数积分相差至多 $C_1 g^2 n^3$。上界用 $\kappa u^2+(\beta-1/2)u$ 的统一下界。下界用 Jensen，因为比较高斯每个复坐标有一致有界的四阶矩。后者由带磁 Green 核逐路径取模，先在每个固定 $g$ 取充分大体积，用三维无限格无质量对角上界。

该高斯相对恒一的负对数除以 $n^3$，即复行列式差。按[正质量游走级数](../convex/pinned.md#有质量回路界)等于
$$
      \mathcal D_p(A)+o_n(1),\qquad p_l=(6/(6+g^2))^l ,
$$
这里 $\mathcal D_p$ 如[高斯平均引理](average.md)，绕圈长度至少 $n$，误差对 $A$ 一致。又用 $\sum_{l\ge1}\min(1,g^2l)l^{-5/2}\le C_2g^2$，可将 $p_l$ 全换为一。对每个 $k$，恒面取 $\theta=k/n^2$，实际角面可任意大，$W$ 不截断，极小提升是恒等。由[高斯指数矩 (1)](average.md#结论)，将 $\mathcal D_1(A)$ 换成 $d_*(k/n^2)$，每站对数误差为 $O(g^2)$。具体地，上界用正指数矩，下界用 Jensen 和同一指数矩给出的绝对一阶矩。零周期一端同样适用。于是
$$
       -n^{-3}\log\frac{\mathbb P(K=k)}{\mathbb P(K=0)}
       =\frac{2\pi^2}{g^2}|k/n^2|^2
                              +d_*(k/n^2)+O(g^2)+o_n(1).
                                                                    \tag{3}
$$
取 $k/(n\epsilon)^2\to B$，乘 $\epsilon^{-3}$，由[固定层指定密度极限](../diagonal/magnet.md#结论)即得所需。有限体积反项或逐层冻结都可。

## 先在较粗一层积分标量

固定大 $h<N$，取 $a=a_h$，$g=e\sqrt a$，$\ell=-\log g$，$s=a/\epsilon$，记 $n$ 为终点格步边长。设
$$
                   (2\pi/e)a^{3/2}|B|\le 1 .                     \tag{4}
$$
取 $k/(na)^2\to B$，终点角积分的两端分别限制到[指定周期后的窗口](atom.md#结论)和对应零周期窗口，按该页原指数 $11/2$ 即可。即 $\|W\|_\infty\le C_*\ell^{11/2}$、$\|Z\|_\infty\le\ell^2$。由[共同积分 (4)](magnet.md#只收窄中心化曲率)的同一比较，截断及密度替代代价为每物理体积 $O(a)$。两端实际 $X$ 均在 $D\ell^6$ 内。

给定终点键，使用[整环面标量积分 (1)](lift.md#结论)。除去纯 Maxwell 项与共同常数，所得每粗站负对数是
$$
            \mathcal D_1(A)+O(g^2\ell^m)+o_n(1),
                                                                    \tag{5}
$$
其中 $A$ 是该键的细角极小提升，$\mathcal D_1$ 取当前 $s$。为核对 (5)，在[两份软钉 (3)–(4)](gaussian.md#两份软钉)用 $\tau=g^2$，保留弱钉处的全部零绕圈。原软钉按[该页 (7)](gaussian.md#原软钉只留二次量)用 $\rho=C' g\ell^6$，代价至多 $C''g^2\ell^{m}$。这里尚未逐配置用 $\delta^{3/2}$ 控制余面。$o_n(1)$ 对给定 $s,g$ 在所有窗口内的键表上一致。

按本页的实面测度，$W$ 现在服从限制在中心对称凸集内的 Maxwell 高斯，细面恰为
$$
               2\pi\ast^{-1}(k/n^2)/s^2+g'\Pi W .
$$
故再用[高斯指数矩 (1)](average.md#结论)，允许将 (5) 的 $\mathcal D_1(A)$ 换成 $s^3d_*(k/(ns)^2)$，每粗站对数损失至多 $C_3g^2$。对零周期作相同计算。两边的面高斯配分相消，常面给 $Q$。除以物理体积并先送 $n$，得到
$$
         |J_{N,t}(B)-d_\epsilon(B)|\le C_4 a^{-2}\ell^m
                                       \qquad\text{在 (4) 内}.      \tag{6}
$$
常数不依赖 $N-h$。

## 选择格距

$J_{N,t}$ 按[整数常面平移](../diagonal/quantum.md#平移面整数)逐坐标以 $\epsilon^{-2}$ 为周期。$d_\epsilon$ 有相同周期，因为格闭路的三个有向投影面积均为整数。因此可先将 $B$ 换成长度 $b_\epsilon$ 的代表。

取满足 (4) 的最小充分高 $h$，则 $a_h^{-1}\asymp 1+b_\epsilon^{2/3}$。若 $N>h$，用 (6)。若 $N\le h$，用 (3) 的物理单位估计 $O(\epsilon^{-2})=O(a_h^{-2})$。两者结合另一条全域的 (3) 即为 (1)。

最后 $d_*(v)\sim\lambda |v|^{3/2}$ 于 $v\to0$，由[常面桥极限](gaussian.md#常场的系数)令 $s$ 取五的幂使 $s^2 |v|\in[1,25]$，再在该紧环取收敛子列即可。于是 (1) 在固定 $B$ 送 $N$、或在所列两种联动下直接给出 (2)。

## 全层斜率与强磁响应

对所有充分细的 $N$ 还有同一组界，
$$
 \begin{aligned}
  0\le J_{N,t}(B)&\le K(b_\epsilon+b_\epsilon^{3/2}),\\
  |H-B/C|&\le K(1+\sqrt{b_\epsilon})
                           \qquad (H\in\partial_B A_N(t,B)),\\
  |J_{N,t}(B+z)-J_{N,t}(B)|
        &\le K|z|(1+\sqrt{b_\epsilon}+\sqrt{|z|}) .
 \end{aligned}                                                     \tag{7}
$$
而 $b_\epsilon$ 足够大时 $J_{N,t}(B)\ge c b_\epsilon^{3/2}$。确实，$d_*(v)$ 是连续逐坐标周期一函数，只有 $v\in\mathbb Z^3$ 时为零，因长度四的各方向单位方圈均有正权。由原点三半次渐近及紧性，$d_*(v)\asymp\operatorname{dist}(v,\mathbb Z^3)^{3/2}$。第一行及大密度下界随即由 (1) 和[紧密度界](../insertion/burden.md#结论)得出。第二、三行用[二分论证](growth.md#余项的斜率)逐层应用，双副本二差在每层都有。可直接在 $2^j u$ 各步用第一行，因为 $b_\epsilon(B+z)\le b_\epsilon(B)+|z|$。

对连续代价还可在[支撑恒源的计算](magnet.md#支撑恒源与大源压强)中取 $p\asymp b^{8/9}$，$b=|B|$。由 (2) 得
$$
  H-\frac B C=\frac{3\lambda}{2}\sqrt b\,\widehat B
                             +O\!\left(b^{4/9}\log^m b\right).
$$
取 $r=|H|$，相应 $B\in\partial_H G(t,H)$ 满足
$$
 \begin{aligned}
     B&=CH-\frac{3\lambda}{2} C^{3/2}\sqrt r\,\widehat H
                            +O(r^{4/9}\log^m r),\\
     G(t,H)&=\frac C2 r^2-\lambda C^{3/2}r^{3/2}
                            +O(r^{4/3}\log^m r).
 \end{aligned}
$$
这些精度不要求一般非零源处的可微性。
