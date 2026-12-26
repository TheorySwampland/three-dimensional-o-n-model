# 固定磁通密度的周期余项与严格下界

**研究推导，待复核。** 固定[原格齐次模型](winding.md)，$n$ 为格步边长，$g=e\sqrt\epsilon$ 为本页的**最细**电荷，$K$ 为三个磁通周期。记
$$
     q=k/n^2,\qquad A=2\pi^2/g^2,\qquad
     D_n(k)=-\log z_k,\qquad
     R_n(q)=n^{-3}D_n(k)-A|q|^2 .
$$
$R_n$ 先只在 $n^{-2}\mathbb Z^3$ 上定义。密度 $q_i$ 以每个格面上的单位磁通计。

## 结论

$R_n$ 逐坐标周期一，按各坐标反号不变，$R_n(0)=0$，且
$$
 \begin{gathered}
      |R_n(q')-R_n(q)|
           \le A\sum_i\delta_i(1-\delta_i),\qquad
                 \delta_i=\operatorname{dist}(q'_i-q_i,\mathbb Z),\\
     \boxed{\qquad R_n(q)\ge c\sum_i\sin^2(\pi q_i).\qquad}          \tag{1}
 \end{gathered}
$$
对充分大 $n$ 有统一的 $c>0$。在固定 GG 处方及固定物理质量紧集内，$N$ 充分大后 $c$ 可独立于 $N$。这里是每格点的配分代价。若固定物理磁密度 $Q$ 并取 $q=\epsilon^2 Q$，则第二行除以 $\epsilon^3$ 只给出 $O(\epsilon)$ 的正下界，并未给固定物理量的严格增益。

## 平移面整数

平移 $m$ 加一个整数常量面表，周期从 $k$ 变成 $k+n^2 l$，射影到零均值的曲率不变。Maxwell 代价差恰为 $n^3 A(|q+l|^2-|q|^2)$。故 $R_n(q+l)=R_n(q)$，反号用坐标对称和电荷共轭。

令 $q'-q=d/n^2$，每个 $|d_i|\le n^2$。在相应方向选 $|d_i|$ 条不同横向位置的直线，按符号组成整数闭表 $s$，$\|s\|^2=n\|d\|_1$。在 $K=k$ 中平移 $m$ 加 $s$。每个正向面 $F_p/(2\pi)$ 的条件期望就是所在方向的 $q_i$，由平移对称和周期固定即得。用 Jensen，
$$
           D_n(k+d)-D_n(k)\le A(n\|d\|_1+2n q\cdot d).
$$
扣去两个谐和项，再反向比较，最后按周期取最短差，得到 (1) 第一行。

## 一批可独立改变的单位方圈

按[周期分解的正整数流表示](variation.md#正整数流表示)，零周期下有整数键流 $I$ 和模长 $\rho$ 的正概率。$I$ 散度为零、三个绕数为零，取整数面链 $T$ 满足 $d^*T=I$。记 $\mathcal A_i(T)$ 为各正向面数的代数和。则
$$
       e^{-n^3R_n(q)}
         =\mathbb E\exp(2\pi\mathrm i q\cdot\mathcal A(T)).
                                                                     \tag{2}
$$
这是将[周期商式 (3)](winding.md#谐和部分与双副本)的移位与 $I$ 配对，整表 $s_k$ 只贡献整周。换填面时总面积各分量只改 $n^2$ 的整数倍，所以指数与选择无关。该概率的未归一密度为
$$
  \prod_x \rho_x e^{-a_0\rho_x^2-\lambda\rho_x^4}\,d\rho_x\
       \prod_{b=xy} I_{I_b}(\rho_x\rho_y)\
                        e^{-g^2(I,G_n I)/2}.
$$
$a_0$ 已吸收跳跃对角项，$\lambda>0$，$I_m$ 为修正 Bessel 函数，$G_n$ 为零均值的 Laplace 逆，按键方向独立。

固定方向 $i$，选至少 $c_0 n^3$ 枚无公共顶点的正向单位方形 $p$，法向均为 $i$。沿各 $d^*\mathbf1_p$ 的任意整数和给 $I$ 分轨。在每条轨道内，取一份代表 $I^0$，其它点唯一写成
$$
               I=I^0+\sum_p m_p\,d^*\mathbf1_p .
$$
因为方圈边不重合，系数没有冗余。填面取 $T^0+\sum m_p\mathbf1_p$，故 (2) 只多出 $\exp(2\pi\mathrm i q_i\sum_p m_p)$。固定半径和轨道，Coulomb 二次型在 $m$ 上的矩阵 $C$ 是 $dG_n d^*$ 的主子阵。由[各频率的投影](variation.md#正整数流表示)，$0\le C\le I_{\rm mat}$，$I_{\rm mat}$ 表单位矩阵。取实中心高斯 $\zeta$ 协方差 $I_{\rm mat}-C$，写
$$
        e^{-g^2(m,Cm)/2}=
                   e^{-g^2|m|^2/2}\mathbb E_\zeta e^{g(\zeta,m)} .
$$
增广这一个高斯积分后，给定其值的各整数 $m_p$ 条件独立。每一项的概率正比于
$$
          w(m)=e^{-g^2m^2/2+\alpha m}
                        \prod_{b\subset\partial p} I_{j_b\pm m}(t_b),
               \qquad t_b=\rho_x\rho_y .
                                                                    \tag{3}
$$
$\alpha$ 含外部流与高斯值，不需上界。此处高斯在增广律中的边缘已被各条件配分重新加权，独立性只在给定它时使用。

## 一个整数位的相邻质量

取任意 $t_0>0$。当所有 $t_b\ge t_0$，有常数 $c_1>0$ 使
$$
             w(m+1)w(m-1)\ge c_1^2 w(m)^2
                                  \qquad (m\in\mathbb Z).           \tag{4}
$$
只需逐项估 $I_{j+1}(t)I_{j-1}(t)/I_j(t)^2$，高斯只付 $e^{-g^2}$。由对称性取 $j\ge0$。有
$$
      \frac{I_{j+1}}{I_j}
        =\frac t2\,\mathbb E\frac1{r+j+1}
        \ge\frac{t}{2(j+1)+t},\qquad
             0<I_{j+1}/I_j\le1 .
$$
期望按 $I_j$ 的[正幂级数](variation.md#正整数流表示)中第 $r$ 项归一，$\mathbb E r=(t/2)I_{j+1}/I_j$，故下界用 Jensen。上界可从
$I_j(t)=c_j t^j\int_0^\pi e^{t\cos u}\sin^{2j}u\,du$
求导，$I_{j+1}/I_j$ 即相应概率的 $\cos u$ 均值。积分式直接展开指数后用偶幂积分得到。$j=0$ 用下界的平方。$j\ge1$ 时 $I_{j-1}/I_j\ge\max(1,2j/t)$，第二项由幂级数递推。两者相乘在 $t\le j$ 和 $t\ge j$ 上均有正的常数下界，得 (4)。

将 (3) 归一为 $\pi_m$。每个 $m$ 至少有一个邻居 $m'$ 满足 $\pi_{m'}\ge c_1\pi_m$。给每个 $m$ 取总量 $2c_2\pi_m$ 的相邻等权对，在 $m,m'$ 上各放 $c_2\pi_m$，取 $c_2(1+2/c_1)\le1$。这些成对子质量的总和逐点不超过原概率。由相邻对的特征函数模为 $|\cos(\theta/2)|$，
$$
             \left|\sum_m \pi_m e^{\mathrm i\theta m}\right|
                          \le 1-c_2\sin^2(\theta/2).
$$
于是对所有四站均有 $\rho_x\ge\sqrt{t_0}$ 的方形，条件特征函数给一个统一损失。

## 保留正比例的方圈

在原正整数流概率上，给定流及所有其它半径，单站密度是裸径向密度乘关于该半径不减的 Bessel 因子。故 $\rho_x\ge\sqrt{t_0}$ 的条件概率至少是裸径向概率 $p_0>0$。这也适用于先给定其余站点的任意较少信息。四站全通过的条件概率至少为 $p_0^4$。在上节条件乘积取模后只剩半径函数，故已可用原概率，不在增广高斯给定后主张此下界。

对所选互离方形逐个条件平均，得到 (2) 的模至多
$$
            (1-c_2 p_0^4 \sin^2(\pi q_i))^{c_0 n^3}.
$$
三个方向分别取界，再用最大值至少为平均值，得 (1)。在原 GG 固定物理质量紧集，$a_0=3+O(g^2)$、$\lambda=\kappa g^2$，$g$ 充分小，固定 $t_0$ 的 $p_0$ 有统一正下界，(4) 的常数也可共用。
