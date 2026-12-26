# Poisson 角切面的移位密度

**研究推导，待复核。** 采用[有序双侧的刚度单位](compare.md#三种次序)，这里取固定格距 GG 的有序普通质量或[先去格距再送长波](pass.md#结论)的 GG。记 $\sigma=c w$，连续情形 $w$ 表连续留数 $w_t$。长度给定后先在每个格距取偶正方周期热力学极限。所有条件期望均在有限环面定义。下述范数结论可读为按所述次序的上极限，允许为内层选达到任意聚点的周期或格距。

## 完整切面

在过对偶站的时间零平面及对跖面切开[Poisson 角权](../lattice/maxwell.md#定理一有涡线代价的-villain-权)。除切面上的 $\theta$ 和切向整数键 $k$，还需要保留下列辅助整数。对面内每个对偶小方格，$j=(dk)_p$ 已固定。垂直穿面的一对原格模长 $r_-,r_+$ 的因子为
$$
             I_{|j|}(r_-r_+)
              =\sum_{n\ge0}
                 \frac{(r_-/\sqrt2)^{2n+|j|}
                       (r_+/\sqrt2)^{2n+|j|}}{n!(n+|j|)!}.
$$
保留每份 $n$，以此正展开取联合概率。记全部所留资料的代数为 $\mathcal B$，条件投影为 $\mathsf P$。此前的符号 $r$ 用于观测尺度，$r_-,r_+$ 只在本式指半径。由逐因子分配，给定 $\mathcal B$ 后两开侧独立且为镜像，同侧含面数据也可直接读。因此对严格一侧或其闭包内的两读数 $F,G$，
$$
                   E[(\mathsf P F)(\mathsf P G)]
                                = E[F\,\vartheta G],
                                                                    \tag{1}
$$
$\vartheta$ 是几何反射，这里写实读数。平面角发生 $2\pi$ 跳跃时，同时把整数链表按对应整数梯度重编号。$j,n$ 都不变。

## 方向导数

取实光滑紧支函数 $b$ 在时间方向偶，写 $b_0=b(0,\cdot)$，令
$$
        \xi_x=(\sigma r)^{-1/2} b(x/r),\qquad
        H_r(b)=\sum_{e\ {\rm 左闭侧}}^*(D\xi)_e Y_e,\qquad
        K_r(b)=c\sum_{e\ {\rm 左闭侧}}^* |(D\xi)_e|^2 .
$$
星表示面内切向边只算一半。源支撑离对跖面足够远。将角移为 $\theta+s\xi$，最细作用的指数左侧改变恰为
$$
            L_r(s;b)=-sH_r(b)-s^2 K_r(b)/2 .
$$
右侧是反射像，径向权不变。记
$$
    q_r(s;b)=\mathsf P e^{L_r(s;b)},\qquad
    P_r(b)=\mathsf P H_r(b).
$$
$q_r^2$ 是切面边缘在该移位下的密度比。确实把全改变条件投影到切面，(1) 的条件独立性给此平方。用角换元读左侧边缘，切面在 $\theta\mapsto\theta+s\xi$ 及整数重编号下是可逆变换，记为 $\tau_{sb}$。它在各角坐标和整数计数测度上保体积。于是
$$
 \begin{aligned}
     E[q_r(s;b)^2 F(\tau_{sb}\mathcal B)] &= E F(\mathcal B),\\
     q_r(t;b)(\tau_{sb}\mathcal B)
                   &= q_r(t+s;b)/q_r(s;b).
 \end{aligned}                                                       \tag{2}
$$
后者按每个固定 $s$ 的几乎处处等式，先取可数稠密 $t$ 后用连续性。正平方根只依赖 $b_0$，不读选定的延拓。特别 $P_r(b)$ 是切面负对数密度沿 $\tau_{sb}$ 的导数的一半。

在平面上定义
$$
    (u,v)_\partial=\int_{\mathbb R^2}\frac{|p|}{2}
                     \overline{\widehat u(p)}\widehat v(p)
                             \frac{d^2p}{(2\pi)^2},\quad
                 K=(b_0,b_0)_\partial .
$$
有如下联合结论。$P_r(b)$ 在任意有限个 $b$ 上趋于协方差 $(b_0,b'_0)_\partial$ 的中心高斯。对每个固定 $m\ge0$、$S<\infty$、$1\le p<\infty$，
$$
     \left\|\,q_r(s;b)-\exp(-sP_r(b)-s^2 K)\,
                        \right\|_{L^p(C^m([-S,S]))}\to0 .          \tag{3}
$$
若 $B_b$ 为上述切面角变化的微分，亦有
$$
                    B_b P_r(d)\longrightarrow 2(b_0,d_0)_\partial
                           \qquad\text{在各有限阶均值下}.           \tag{4}
$$

## 利用正密度的刚性

按[有序角流极限](compare.md#两个角概率中的计算)，$H_r(b)$ 的极限为 $J(\mathbf1_{\{x_1<0\}}\nabla b)$。可先在半空间用光滑窗逼近，次高斯界给出切片网格和半权的二阶误差趋零。由 $\gamma=1/w$ 和 $\mathcal K=\gamma I-\operatorname{Cov}J=P_T$，
$$
       \lim E q_r(s;b)=\exp(-s^2 K/2),\qquad
               \lim E P_r(b)^2=K .                                \tag{5}
$$
第一式直接取左侧改变的期望，第二式由 (1) 取跨面二点。所用平面算式为
$$
  \|P_T(\mathbf1_{\{x_1<0\}}\nabla b)\|_2^2
               =(b_0,b_0)_\partial .
$$
可直接用[切向 Fourier 的式 (4)–(5)](../../../ising-to-o-n/work/continuity/orbit-score.md#二平面预测的内积)；整空间的偶延拓梯度被 $P_T$ 消去，跨面结果相同。

在每个紧区间，$q_r$ 各有限阶导和 $1/q_r$ 的上确界有一致任意阶矩。因为 $H_r$ 有共同次高斯界，$K_r$ 一致有界，对条件积分先取参数上确界，用 Jensen；倒数用 $1/q_r\le\mathsf P e^{-L_r}$。故可在光滑函数的局部拓扑取极限。若 $K>0$，(2) 和 (5) 给出[平面轨道引理 (2)](../../../ising-to-o-n/work/continuity/orbit-score.md#一一个轨道引理)的全部假设。于是任一极限满足
$$
                 q(s)=\exp(-sP-s^2 K),\qquad P=-q'(0).
$$
期望式使 $P$ 的矩母函数为 $\exp(s^2 K/2)$。若 $K=0$，由 $b_0=0$ 得平面恒等移位，所有结论仍成立。在有限个方向上用 $P_r$ 的线性关系得到联合高斯。对所需导数阶次使用一致可积性，得 (3)。将 (2) 用于两参数平移，对两个方向微分或将二阶对角导数极化，得 (4)。

这里轨道引理使用了正函数的自相关及其正 Fourier 测度。若只根据 $H_r$ 的高斯弱收敛，不能把高斯性直接传给切面条件均值。证明在每个周期先作精确投影，未要求任一层的无限格角律先具有关于整张平面的条件独立性。
