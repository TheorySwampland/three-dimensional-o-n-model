# 面对角时间中的半步与角流谱

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。在前两坐标中取
$$
       e=(e_1+e_2)/\sqrt2,\qquad f=(-e_1+e_2)/\sqrt2 .
$$
用 $e$ 为时间，$f,e_3$ 为横轴，按实际格步长度取 $E,p,p'$，即整步正转移与两条横轴的平移分别为
$T=e^{-\sqrt2 E},\ U=e^{i\sqrt2 p},\ U'=e^{ip'}$。以下结论也包括坐标对称像。

## 整格平移的低能乘子

在面对角的整层反射空间中，存在固定 $b>0$，使在 $E\le b$ 上对任意 $v\in\mathbb Z^3,\ v\cdot e\ge0$ 有
$$
 \boxed{\begin{aligned}
      \tau_v&=\exp[-E(v\cdot e)+ip(v\cdot f)+ip' v_3],\\
      p^2+c(p')^2&\le E^2+C E^4 ,
 \end{aligned}}                                                      \tag{1}
$$
某个 $c>0$ 即可。两式也适用于三维最近邻平移混合的 Ising 自由态。

先看第二式。在 $|p'|\ge k$ 上，两根面对角正时间都有按整步计的能隙至少 $m=c_1 k$，取 $k$ 小。用[面对角的低能锥](../modular/diagonal.md#第三轴的频率)即得，也可对 $e_3$ 直接作[粗差分](../modular/tilt.md#两类反射空间)。把这两根轴当作等长的单位轴，[切口圆柱](cylinder.md#先转到面对角，再转回格轴)的两次转角原样给出
$$
       \cosh(\sqrt2 E)+\cos(\sqrt2 p)
                          \ge 4\cosh(m/2)-2 .
$$
这里要转回的第二张格是两根面对角之和与之差生成的格，沿两格轴各跨两步，仍为正转移。第一次拼接与转回时只用前一张格的偶、奇分拆。令 $k\uparrow |p'|$，$p'=0$ 的空间仅有真空，仍由沿 $e_3$ 的混合性。用粗锥先有 $|p|+|p'|\lesssim E$，展开余弦即得 (1)。

写 $B=\tau_{e_1}$，它把非负半空间向前送半层并沿 $f$ 负移半步。反射给 $B^*=\tau_{e_2}$，两算子相乘得 $T$，故均可延拓为收缩。具体地，在局部向量上 $\|Bv\|^2=\langle v,Tv\rangle$。有 $B^2=T U^{-1}$。因此联合谱中 $B=\pm e^{-(E+ip)/\sqrt2}$。说明负号远离零能。

对每个有界局部向量 $F$、$n$ 充分大、$1\le m\le c_2 n$，
$$
     \left\|T^n\left(\frac{1-B}{2}\right)^m F\right\|^2
        \le C_F\big[(C_2 m/n)^{2m}+e^{-c_3n}\big].
$$
左侧即两份相距 $2\sqrt2 n$ 的镜像读数的平移函数，作 $m$ 阶 $e_1$ 与 $m$ 阶 $e_2$ 混合差分，再除以 $4^m$。由[有界局部插入的解析图](../../ward/flux/chart.md#结论)直接得到右侧，$c_2,C_2,c_3$ 与 $F$ 无关。先取 $m=\lfloor c_4n\rfloor$、$c_4>0$ 充分小。右侧就小于 $C_F e^{-3c_4 n}$。在负号且 $E\le b$ 处，缩小 $b$ 使 $|1-B|/2\ge 3/4,\ 2\sqrt2 b<c_4$，则左侧至少为该谱质量乘 $e^{-2c_4n}$。由局部向量稠密性排除该支。平移由这些步生成，故证 (1) 首行。实际走负的某个格轴时，可先走相同层高的若干个正半步，再作整步横移。

## 角流与自旋

从 $J_i(e_i/2)$ 的最后一层起对未来作配对。对跨层键先把最后一点移至原点，再把起算点还原至键心。即以右乘谱乘子的记号，若起算格点为 $v$，还原因子为
$$
   \exp\big[E(v-e_i/2)\cdot e-ip(v-e_i/2)\cdot f
                                      -ip'(v-e_i/2)_3\big].
$$
对第三格轴的同层键可取 $v=0$。记这样得到的三个低能泛函为 $L_i$，组成向量 $L$。单点自旋的任一实分量对应泛函记为 $S$。对任意 $\gamma>0$，取
$$
     W=\mathbf1_{\{E\le b_y\}}
         \exp[-\gamma R(E\cosh y+p\sinh y)],
               \qquad b_y\le c_* e^{-|y|}.
$$
则对 $R\ge1$、某个充分小的 $0<\eta<1$，
$$
 \boxed{\begin{aligned}
   \|L_i W\|^2
     &\lesssim R^{-3-\eta}e^{(2+\eta)|y|},\\
   \|(L\cdot e+iL\cdot f)W\|^2
     &\lesssim R^{-3-\eta} e^{\eta |y|}\qquad(y\ge0),\\
   \|S W\|^2
     &\lesssim R^{-1-\eta}e^{\eta |y|}.
 \end{aligned}}                                                      \tag{2}
$$
$y\le0$ 时第二式用负号。三式同时适用于正格轴时间，并允许以等模的谱乘子代替 $W$。

在 $E\le s$，$L_i$ 的正谱向 $(p,p')$ 的投影至多 $C s^{1+\eta} dp\,dp'$。证明如[格轴正谱](transverse.md#正谱在高虚角下的费用)，取 $n=\lceil 1/s\rceil$ 整步。镜像配对可变为两种不同键方向的配对，仍用[角流二点上界](../../infrared/plane.md#从自旋异常指数到电流增益)。把两横坐标的平移求绝对和，得 $C n^{-1-\eta}$，还原因子有界。对 $S$ 改为只向 $p'$ 投影，用[磁二点上幂](../../large-charge/magneticpower.md)只加一根第三轴的平移，得
$$
                  \int_{E\le s}d\nu_S(E,p,p')\ \le C s^\eta dp'.
                                                                    \tag{3}
$$
于是用 (1) 的第二式，在 $s/2<E\le s$，有
$$
      |W|^2\le C\exp[-cR(s e^{-|y|}+e^{|y|}(p')^2/s)] .
$$
对 $S$ 用 (3) 每档给 $C s^\eta(s e^{-|y|}/R)^{1/2} e^{-c R s e^{-|y|}}$，对 $L_i$ 另有 $C s$ 的 $p$ 积分和更小的谱密度。求和即得第一、三行。

本方向的[守恒式](helicity.md#同一坐标的三个泛函)是
$$
      \sum_{j=1}^2 L_j
       \sinh\!\left(\frac{E(e_j\cdot e)-ip(e_j\cdot f)}2\right)
                              -i L_3\sin(p'/2)=0 .
$$
由 (1) 首行，任一层高的平移可按真正投影代入，故同样由原点的角分部积分得到。取 $y\ge1$，$u=1+p/E+C_0 E^2$ 如[一侧圆偏振](helicity.md#一侧圆偏振)，其中 $C_0$ 足够大。用 $\sinh$ 的一次展开，除以 $E/2$ 后，
$L\cdot e+iL\cdot f$ 是各 $L_i$ 的谱乘子和，每个系数模至多 $C\sqrt u$。再用同文的 $u|W|^2$ 估计即得 (2) 第二行。
