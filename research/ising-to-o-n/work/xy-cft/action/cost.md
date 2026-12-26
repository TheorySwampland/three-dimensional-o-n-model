# 光面的一次平移和横向能量的运输

**研究推导，待复核。** 在[外楔交的正测度](moment.md)上工作。$u=t+x,\ v=t-x$，$P_u,P_v$ 是相应平移的非负生成元，$P_f$ 是剖面 $f$ 的模平移生成元。它们的共同谱记号只用于各 $P_f$ 以及其中包含的 $P_v$。通常 $P_u$ 与 $P_f$ 不交换。

## 一个二次代价

对有界实 Lipschitz 函数 $f:\mathbb R\to\mathbb R$，$a>0$，定
$$
         f_a(y)=\inf_z\left\{f(z)+\frac{(z-y)^2}{a}\right\}.
$$
则
$$
 \boxed{\begin{aligned}
    T_u(a)\mathcal A_f T_u(-a)&\subset\mathcal A_{f_a},\\
    \|e^{P_{f_a}} e^{-aP_u} e^{-P_f}\|&\le1 .
 \end{aligned}}                                                     \tag{1}
$$
在每个 $P_v$ 有界谱带上取第二式的乘积即可。还可对凸的至多二次增长函数使用第一式。

先设 $f$ 凸。仿射 $l(y)=c+b y\le f(y)$ 的楔形在 $u$ 正向平移后，包含在 $W_{l-a b^2/4}$ 中，因
$$
  u>a,\qquad v<-l(y)-b^2(u-a)/4 .
$$
所有 $l-a b^2/4$ 的逐点上确界恰为 $f_a$。上界由直接取下确界验证，反向在 $y$ 的极小点 $z$ 取斜率 $2(y-z)/a$ 的支线即可。于是[外楔上确界](convex.md#定义)给出第一式。

设 $f$ 为有界折线，$L$ 为一份 Lipschitz 上界。写成
$$
                  f(y)=\inf_z\{ f(z)+L|y-z|\}.
$$
用有理 $z$ 充分。对任意有限组这样的帐篷，最小值的代数是它们的并，由[折线切口 (2)](horizon.md#结论)。各个帐篷经上述下确界变换后都在 $f_a$ 之上，故相应有限并经平移也包含在 $\mathcal A_{f_a}$ 内。依次加上可数多有理点，有限最小值的群按[二阶矩](moment.md#趋于抛物线的凸函数)强收敛到 $U_f$，对 $M(W)$ 的每个元素用共轭可得所需包含。一般有界 Lipschitz 函数用一致有界、同一斜率上界的折线在每个紧区间逼近。变换只在有界距离内取极小值，故变换后也局部一致收敛。两侧的酉群同时强收敛，撤去两侧共轭即可。

由第一式，
$$
                  e^{iP_{f_a}}T_u(a)e^{-iP_f}
$$
把 $M(W)$ 送进自身且保持真空。应用[楔带中点](radial.md#楔带中点)，用 $P_v$ 有界谱向量检验两端，得到第二式。实推进同时把两个剖面生成元乘 $e^{-t}$，把 $P_u$ 乘 $e^t$。取中点后所有算子仍保持 $P_v$ 的谱带，指数在其上有界。

## 能量测度的移动

对单位向量 $\xi$，记 $\nu_\xi$ 为 $\mu$ 按该向量的共同谱概率平均所得的横向测度。设
$$
     \langle P_v\rangle_\xi<\infty,\qquad
     \langle P_u\rangle_\xi<\infty .
$$
允许二阶矩无穷。则 $\nu_\xi,\nu_{T_u(-a)\xi}$ 有相同有限总质量，存在两者的耦合 $\pi$ 满足
$$
             \boxed{\qquad
                     \int |y-z|^2\,d\pi(y,z)
                                 \le a^2\langle P_u\rangle_\xi .
                     \qquad}                                      \tag{2}
$$

以 $k_0$ 表楔形推进的生成元。剖面 $f$ 的模生成元在共同光滑域为 $k_0-P_f$，由[模公式](horizon.md#结论)在零点微分。由第一式的包含，前者代数的模形式不超过后者代数，见[实图单调性](../equality/mean.md#两层正差)。前者模生成元是 $T_u(a)(k_0-P_f)T_u(-a)$，其中 $k_0$ 共轭后等于 $k_0-aP_u$。故
$$
        \int f_a\,d\nu_\xi-\int f\,d\nu_{T_u(-a)\xi}
                                \le a\langle P_u\rangle_\xi.         \tag{3}
$$
可先截 $P_v,P_u$ 的有限带，再作紧支光滑推进平均。这些向量在所需生成元的域内，因为推进把两个能量按反向伸缩，$|P_f|\le\|f\|_\infty P_v$。两种逼近依次撤除时按两个能量的平方根图范数收敛，足以传递 (3)。

为由 (3) 得 (2)，先将两个横坐标都截至 $[-K,K]$，超过区间的部分投至最近端点。对截后区间的任一 Lipschitz 函数用相同投影作常值延伸。直接代入得全轴的 $f_a$ 在区间内与区间下确界相同，区间外不小于截点的下确界。故 (3) 保留至两份截后测度。紧区间上用二次代价的 Kantorovich 对偶即得 (2) 的截后版本。也可先作有限格网，有限线性规划对偶中的两份最优势可轮流取代价下确界，因代价一致 Lipschitz 而有同一连续模，再放开格网。最后用两边缘的紧性取 $K\to\infty$ 的弱极限，非负连续代价下半连续即得 (2)。

## 乘相位的速度

对有界实 $C^2$ 函数 $f$，设一、二阶导数均有界。在 $P_v$ 任一有界谱带上，若 $\xi$ 具有有限 $P_u$ 形式能量，则
$$
 \begin{split}
     \langle P_u\rangle_{U_f(s)\xi}
        &=\langle P_u\rangle_\xi+s\,D_f[\xi]+s^2\langle C_f\rangle_\xi,\\
                 0&\le C_f\le \tfrac14 P_{(f')^2}.
 \end{split}                                                        \tag{4}
$$
各 $C_f$ 与所有 $U_g$ 对易。一次项在 $P_u$ 算子域上就是 $i[P_f,P_u]$ 的二次型。这里的期望一般按未归一向量作二次型理解。

先由 $f_a\ge f-aL^2/4$，$L=\|f'\|_\infty$，将 (1) 用于 $\lambda f$，得
$$
       \|e^{\lambda P_f}e^{-aP_u}e^{-\lambda P_f}\|
                    \le e^{a\lambda^2 L^2 b/4}
                \quad\text{在 } P_v\le b\text{ 上}.
$$
因各剖面生成元相互交换，可以直接合并左乘子。取 $P_f$ 的两个相距 $l$ 的有序谱段，优化 $\lambda$，热转移的相应范数至多
$\exp[-l^2/(a L^2 b)]$。零速度的情形 $P_f$ 为零或 $f$ 为常数，直接处理。由[热核的支撑结论和径向相位](radial.md#热核的支撑结论)，$\cos(t\sqrt{P_u})$ 在 $P_f$ 的坐标上速度至多 $L\sqrt b/2$，故能量是 (4) 的二次式，暂得 $0\le C_f\le L^2 b/4$。对 $sf+rg$ 的同一多项式论证给 $C_f$ 与 $U_g$ 交换，先取 $g$ 有界 Lipschitz，再在剖面群中取强极限。

再在 (3) 中用 $\lambda f$，令 $a\downarrow0$。因 $\lambda$ 固定，取极小值所用的位移不超过 $a|\lambda|L$，Taylor 展开得
$$
              (\lambda f)_a
                     =\lambda f-a\lambda^2(f')^2/4+O_\lambda(a^2)
$$
一致成立。对 $P_u$ 算子域上的向量，(3) 给
$$
         \lambda D_f[\xi]\le\langle P_u\rangle_\xi+
                             \lambda^2\langle P_{(f')^2}\rangle_\xi/4 .
$$
二次式的非负性还给
$|D_f[\xi]|\le L\sqrt b\,\|\xi\|\,\|P_u^{1/2}\xi\|$。因此按形式域逼近后，同一不等式仍成立。优化 $\lambda$ 得
$$
                |D_f[\xi]|^2\le
                    \langle P_u\rangle_\xi\langle P_{(f')^2}\rangle_\xi.
$$
代入 $U_f(s)\xi$ 时左侧变为
$|D_f[\xi]+2s\langle C_f\rangle_\xi|^2$，而右侧第二项不变。除以 $s^2$ 后送 $s$ 趋于无穷，即得 (4)。

对不同斜率，(4) 只给出一个正二次型的上界。尚未证明等号，也没有把 (2) 的耦合认成单条物理粒子轨道。这里使用[外楔的交](convex.md)所得光面代数，未要求它和任意曲面的局部磁词生成代数相等。
