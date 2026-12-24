# 净一荷三腿可换成单磁腿乘真实横向二次式

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，[周期磁化率端点](../../continuity/endpoint.md)，先送热力学极限。以下用[相对四阶](../arrival/relative.md)的单位 $M_a$，把真实轴取成 $X^j=\sqrt{2/M_a}\,s^j$，$z=(X^1+\mathrm i X^2)/\sqrt2$，$V(u,v)=\langle z_u\bar z_v\rangle$。这里公式里的 $z$ 已含磁振幅。也可把 $M_a$ 换成一，在常数中使用普通红外上界。

## 局部读数

令 $p$ 为格点概率，$d$ 为任意实窗，两者均支在 $Q_t$，$t\ge 2^a$，$\|d\|_1\le C t$。取任何一根真实横轴 $W=X^j$，$3\le j\le N$，置
$$
 \begin{aligned}
    Y&=\tfrac12 z_p^2 \bar z_d-V(p,d)z_p,\\
    U&=z_p\big(W_p W_d-V(p,d)\big),\qquad H=Y-U .
 \end{aligned}
$$
对任一实窗 $f$，有
$$
    \boxed{\qquad
       \langle U\bar z_f\rangle=\langle Y\bar z_f\rangle
       =-S_p(d,f),\qquad
       R\,\langle H\Theta_R H\rangle\lesssim(t/R)^2
            \quad(R\ge4t).
           \qquad}                                                  \tag{1}
$$
其中 $S_p$ 为[远处三腿](../arrival/hilbert.md)相同磁振幅单位下的二次型，$\Theta_R$ 为距中心 $R$ 的任一坐标整面反射加共轭。第一式在任意有限图也成立。此式中 $Y$ 与 $U$ 的期望相等还允许同时乘上任意有界的额外真实坐标读数，只须这些坐标都与 $X^1,X^2,W$ 正交。

## 收缩

用实向量空间的复化，颜色向量的点积取双线性延拓。写 $e=(e_1+\mathrm i e_2)/\sqrt2$，$u=e_j$。$H$ 的三枚位置标签依次为 $p,p,d$，颜色张量为
$$
       \tfrac12\big(e\otimes e\otimes\bar e
                    -e\otimes u\otimes u-u\otimes e\otimes u\big).
$$
任两处取迹都等于零。球面对称性下四阶实矩的三个配对均使前三枚中至少两处取迹，故 $\langle H\bar z_f\rangle=0$。有其它正交坐标读数时依然保留三维颜色子空间的正交对称性，可用这个子空间的四阶配对，或先对这些额外坐标取多项式逼近，再用实色图展开。

反射平方中只余下三条线全跨镜面的配对。每一份指定配对的无色权可按[实色配对](../tensor/cut.md#原格点恒等式)用两侧全为相反的单号标签来控制。具体地，第一侧三根取 $e$，第二侧三根取 $\bar e$，三条跨线的每一种接法颜色因子都是一，其余为零，故
$$
        \langle H\Theta_R H\rangle
            \le C_N\left\langle
              z_p^2 z_{|d|}\,\overline{z_{\theta p}^2 z_{\theta|d|}}\right\rangle .
$$
这里 $\theta$ 仅作空间镜射。由[多标签交换](../../large-charge/labelexchange.md#多标签交换)上控六点，任一允许的配对二点至多为 $C/R$，用[相对单位的二点界](../arrival/relative.md#从一段的起点改用同一份单位)。两枚 $|d|$ 的一次范数至多 $Ct$，即得 (1)。

## 用途和限制

若同一 $p$ 有多个 $d_i$，其 $t_i$ 不同，对 $R\ge4\max_i t_i$ 及任意实数 $a_i$ 有
$$
          \sqrt R\,\Big\|\sum_i a_i(Y_i-U_i)\Big\|_{\Theta_R}
                             \lesssim R^{-1}\sum_i |a_i| t_i .
$$
这使得净一荷远反射可换成真实横轴的有号读数，允许再向外作普通磁通量。对给定横向坐标，单磁腿 $z_p$ 和对侧非负反端有平面角展开的正权。不过 $W_p W_d$ 未必非负，也没有与 $S_p(d,d)^{1/2}$ 同量级的逐点振幅界。

## 空间平均后可只给一根轴

取 $3\le N\le5$，$R\ge 4t$。令 $X,Y,W$ 为三根不同的实轴（含本页的磁单位），把窗连同中心一起移到 $x$ 记为 $p_x,d_x$，$f$ 为有界紧支实函数。写
$$
        U_X^Y(f)=\frac{\sqrt R}{R^3}
               \sum_x f(x/R) X_{p_x}Y_{p_x}Y_{d_x}.
$$
设 $|d|\lesssim t^{-2}$，并且
$$
        \sum_{|y|_\infty\le 20t}
                   \langle X_0 X_y\rangle^2\lesssim t .             \tag{2}
$$
例如 $t$ 是共同指数 $1<\rho<3/2$ 的可积二荷纪录且 $t g_t\lesssim M_a$ 时，由[向内普通二点比较](../twoplane/regular.md#二荷纪录处的普通轴值)成立。设 $\mathcal X$ 是全部格点的真实 $X$ 轴。则
$$
    \boxed{\qquad
       \left\|U_X^Y(f)-\mathbb E[U_X^Y(f)\mid\mathcal X]\right\|_2
          \lesssim_f\frac tR\sqrt{1+\log(R/t)} .
               \qquad}                                              \tag{3}
$$
条件化可以在有限周期盒先作，再对左侧取热力学上极限。本页不把这一上界直接移到无限体积的条件期望。

首先，
$$
              \|U_X^Y(f)-U_X^W(f)\|_2^2
                      \lesssim_f (t/R)^2[1+\log(R/t)] .             \tag{4}
$$
两份三阶颜色张量之差仍无任何单迹，故两簇只能全跨接。这次跨接允许近点。置 $C(x)=\langle X_0 X_x\rangle$，
$$
        C_{u,v}(l)=\sum_{i,j}u_i v_j C(l+i-j).
$$
按前段相同的正负标签配对，两个中心相差 $l$ 时以常数乘
$$
           C_{p,p}(l)^2 C_{|d|,|d|}(l)
               + C_{p,p}(l) C_{p,|d|}(l) C_{|d|,p}(l)
$$
为上界。$|l|_\infty\le 8t$ 时，(2) 和 Jensen 给出 $\sum_l C_{p,p}(l)^2\lesssim t$，同一范围内 $C_{p,|d|}, C_{|d|,p}$ 有常数界，$C_{|d|,|d|}\lesssim t$。因此该段上界的和至多 $C t^2$。更远处上界逐项至多 $Ct^2/|l|^3$。合并并乘上中心求和后剩下的 $R^{-2}$ 即是 (4)。

先设 $f,d$ 非负。给定 $\mathcal X$ 后，剩下 $N-1$ 轴是半径表已知的球面模型。两轴 $Y,W$ 的非负窗对矩满足
$$
      \operatorname{Cov}(Y_{p_x}Y_{d_x},W_{p_y}W_{d_y}\mid\mathcal X)
                                                              \le0 .
$$
确实将剩余坐标分成两块，每块至多二维，分别包含 $Y,W$，用[两块振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)。固定半径只改变各边的非负强度。这个协方差只依赖 $X$ 的绝对值。给定绝对值时 $X$ 的符号服从零场铁磁 Ising，$X_{p_x}X_{p_y}$ 的条件均值非负。相乘求和，得到
$$
       \mathbb E\operatorname{Cov}(U_X^Y(f),U_X^W(f)\mid\mathcal X)
                        \le0 .
$$
两项的条件均值和条件方差分别相同，所以 (3) 左边平方至多 (4) 左边的一半。一般 $f,d$ 分别拆正负部即可。

三分量时，对非负 $d$，(3) 的条件均值明确为
$$
        \frac{\sqrt R}{R^3}\sum_x f(x/R) X_{p_x}\,h_x(|X|),
       \qquad
        h_x(|X|)=\mathbb E[Y_{p_x}Y_{d_x}\mid\mathcal X]\ge0 .
$$
各 $h_x$ 随任一 $|X_i|$ 非增，因剩余图是 XY，各实际半径和边强均非增，使用圆周 Ginibre 即得。$h_x$ 可以读整图，不能把它视为 $t$ 盒内的局部函数。任意固定正交转轴也可作相同逼近，(4) 的常数与转轴无关。
