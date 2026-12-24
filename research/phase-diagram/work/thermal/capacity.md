# 沿无限轨迹看到的二维时间尺度与容量

采用[有序两点](clock.md)的零场图、$m,\rho,A,D$。这里 $D=2\rho/m$，布朗热核的生成元取 $D\Delta$。对每条无限轨迹定义占用测度
$$
                \pi_{\gamma,R}=R^{-2}\int_{\mathbb R}
                                  \delta_{X_s^\gamma/R}\,ds .
$$
以下为研究推导，待复核。

## 带杀死的容量

取 $f\ge0$ 连续紧支。则
$$
 \boxed{\quad
    \frac1R\sum_\gamma(1-e^{-\pi_{\gamma,R}(f)})
       \longrightarrow m\inf_{u\in\dot H^1(\mathbb R^3)}
                  \left(D\int |\nabla u|^2+\int f(1-u)^2\right)
                  \qquad\text{于 }L^1.
        \quad}                                                     \tag{1}
$$
$\dot H^1$ 取紧支光滑函数的梯度范数完备化。左侧等于给定图和时间、以局部强度 $R^{-2}f(x/R)$ 独立打点后，至少被命中一次的无限轨迹的条件均数除以 $R$。实际命中数也有同一极限，因给定图后方差至多条件均数。

事实上任一非负可积 $a$ 满足
$$
    1-e^{-\int a}=\int a-
                  \int_{s<t}a(s)a(t)e^{-\int_s^t a}\,ds\,dt .
$$
按单条轨迹代入 $a(s)=R^{-2}f(X_s/R)$。所有第一项求和除以 $R$，由[开迹一次和 (4)](clock.md#只看改场后的开迹)的零场情形趋于 $m\int f$。第二项由[有序两点 (1)](clock.md#结论)取 $v=f/2$ 趋于 $m\langle f,(-D\Delta+f)^{-1}f\rangle$。相减及配方即得 (1)。

例如取开球 $B$，记 $J_R(B)$ 为实际穿过 $RB$ 的不同无限轨迹数。由 (1)，对每个 $\epsilon>0$，
$$
        \Pr\left( J_R(B)/R
                    <8\pi\rho\,\operatorname{rad}(B)-\epsilon\right)
                                                           \to0 .
$$
取一个恰在 $B$ 内严格正的连续函数，乘大常数。右端变分极限为 $mD$ 乘球的 Newton 容量，因为极小元的梯度有界，任一弱极限在球内等于一，球外最小者为边界值一而无穷远值零的径向调和函数。这里只得下界，(1) 本身不能排除停留时间远小于 $R^2$ 的过路轨迹。

## 从随机时刻看整个轨迹

令 $Q$ 为在原点用无限轨迹经过的**时间**选根的概率律，
$$
     Q(F)=\frac1m\mathbb E\sum_{\gamma}
              \int_{X_s^\gamma=0} F((X_{s+t}^\gamma)_{t\in\mathbb R})\,ds .
$$
由[无限时间密度 (1)](trajectory.md#从定向纯态得到的图)确是概率。记该根轨迹为 $X$。有以下局部有限测度的分布极限，
$$
           R^{-2}\int_{\mathbb R}\delta_{X_s/R}\,ds
               \ \Longrightarrow\
              \int_{\mathbb R}\delta_{B_s}\,ds .                   \tag{2}
$$
$B$ 是从原点出发、正负两半独立的双向布朗运动。拓扑由连续紧支测试给出。此处只读整条路径的占用测度。

对 (1) 中的 $f$ 加非负连续紧支扰动 $ug$，先取 $u>0$。沿 $u$ 导数存在，差商误差至多
$$
        \frac u{2R}\sum_\gamma \pi_{\gamma,R}(g)^2 ,
$$
其期望由[平方和 (5)](clock.md#只看改场后的开迹)有界乘 $u$。故 (1) 可在零点从右求导，极限仍在 $L^1$。右边的导数为
$$
         m\int g(x)h_f(x)^2\,dx,\qquad
 h_f=1-(-D\Delta+f)^{-1}f
         =\mathbb E_x\exp\left(-\int_0^\infty f(B_t)dt\right).
$$
第一步可在配方后的 Green 式中用预解式恒等式，第二步用布朗热半群的 Feynman–Kac 公式，对有限终止时间先积分再取极限。$h_f$ 连续，亦由 $1-h_f=(-D\Delta)^{-1}(f h_f)$ 可知。

左边导数取期望并用平移不变性，得到
$$
     m R^{-3}\sum_{x}g(x/R)\,
       Q\exp\left(-R^{-2}\int_{\mathbb R}f(x/R+X_s/R)\,ds\right).
$$
为将根固定在原点，需要平移连续性。对任一紧集 $K$，由[同迹横向式 (3)](return.md#结论)及有序横向二点上界，
$$
      Q\int_{\mathbb R}\mathbf1_{X_s/R\in K}\,ds
             \le\frac1m\sum_{x\in RK}\nu(Y_0Y_x)
                                               \le C_{K,\beta} R^2 .
$$
最后一步用 $\nu(Y_0Y_x)\le C_\beta/(1+|x|)$，见[周期界转点态](../../../ising-to-o-n/work/continuity/maximal.md#从大盒方差到两块)。因此上式中 $Q$ 的指数平均作为 $x/R$ 的函数在各紧集等度连续，模由 $f$ 的连续模控制。取支在零附近且积分为一的 $g$，再缩小其支撑，就得 $Q$ 下 (2) 左边的 Laplace 泛函趋于 $h_f(0)^2$。这正是右边的 Laplace 泛函。局部一阶矩界保证紧性，故得 (2)。
