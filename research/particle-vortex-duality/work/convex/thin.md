# 同一磁密度有不同热密度的例外质量集

**研究定理，推导待复核。** 采用[恒源和指定磁密度的标量压强](coexistence.md)。记
$$
      p(t,h)=P(t)+G(t,h n),\qquad
      q(t,b)=P(t)-A(t,b n)
$$
其中 $n$ 为单位向量，$h,b$ 均可取全实轴。由[正交协变性](isotropy.md#结论)，两函数与方向无关，且磁变量上都是偶函数。以 $r_\nu$ 表[局部律的热密度](selection.md#导数公式)。

## 结论

令
$$
       \mathcal N=\{t:\ \exists\, b\ge0,\
                     \partial_t q(t,b)\ \text{不是单点}\}.
$$
则
$$
       \boxed{\qquad \mathcal H^{1/2}(\mathcal N)=0 .\qquad}        \tag{1}
$$
对每个 $t\notin\mathcal N$，下面的结论同时对全部方向和大小成立。

* 有连续函数 $r(t,b)=\partial_t q(t,b)$，任意 $\nu\in\mathcal K_B(t,0)$ 满足 $r_\nu=r(t,|B|)$。这里连续首先指磁变量，另有下文的移动参数结论。
* $r(t,0)=P'(t)$，$r(t,b)\ge P'(t)$。若取等，所有该密度的切态有同一热场边缘，等于无源真空。
* 若 $G(t,\cdot)$ 在 $H$ 可微，则 $P+G$ 在 $(t,H)$ 联合可微。若 $H$ 是磁折点，则 $r(t,\cdot)$ 在相应共存段仿射。此断言只确定局部热密度，不断言全部热磁场切态唯一。

## 两份支撑向量

若 $s\in\partial_t q(t,b)$，任选 $h\in\partial_b A(t,b n)$，这里指对标量 $b$ 取次梯度，则
$$
                       (s,b)\in\partial p(t,h).
$$
因为 $p(t',h')\ge q(t',b)+h'b$，在原点 $(t,h)$ 取等。反向若 $(s,b)\in\partial p(t,h)$，固定 $t$ 得磁支撑条件，再对任意 $t'$ 对 $h'$ 取下确界，得 $s\in\partial_t q(t,b)$。该截面就是[指定密度切态的全部热斜率](slice.md#局部联合律)。

取两个有理数 $u<v$。考虑所有三元组 $(t,h,b)$，其中 $t,h,b$ 的绝对值不超过整数 $M$，$h,b\ge0$，并有
$$
               (u,b),(v,b)\in\partial p(t,h).
$$
由有限凸函数的闭图性质，这是紧集。对其中两点，设 $t_1\le t_2$，在第一点用 $(v,b_1)$、第二点用 $(u,b_2)$。支撑不等式相加得
$$
           (v-u)|t_2-t_1|
               \le (b_2-b_1)(h_2-h_1)
               \le\tfrac14 |(h_2+b_2)-(h_1+b_1)|^2 .              \tag{2}
$$
故在 $z=h+b$ 的紧投影集合 $E$ 上，$t$ 是单值函数 $\tau(z)$，且满足二次模连续。对 $u,v,M$ 取可数并，所得值域覆盖 $\mathcal N$。因为 $b\ge0$ 时可选非负的支撑源，包括 $b=0$。

## 临界维数的零测度

给一段 $I$，对 $a<c$ 属于 $I\cap E$，用 (2) 在 $[a,c]\cap E$ 上沿递增的有限点列求和。可使相邻点的最大距离不超过 $2\delta+|I\setminus E|$，例如在该紧集取含两端的有限 $\delta$ 网。于是
$$
             \operatorname{diam}\tau(I\cap E)
                           \le C|I|\,|I\setminus E|
$$
由 $\sum(\Delta z)^2\le\max|\Delta z|\sum\Delta z$ 并送 $\delta\downarrow0$ 得到。将一固定有界区间分成网距 $\rho$ 的小区间，只保留触及 $E$ 的项，得
$$
       \sum_I\big(\operatorname{diam}\tau(I\cap E)\big)^{1/2}
             \le C\left(\sum_I |I|\right)^{1/2}
                        \left(\sum_I|I\setminus E|\right)^{1/2}
                  \longrightarrow0 .
$$
确实保留区间的并包含于 $E$ 的 $\rho$ 邻域。各像直径一致趋零，故 $\mathcal H^{1/2}(\tau(E))=0$，证明 (1)。

## 移动参数与增长

当 $(t_i,b_i)\to(t,b)$ 且 $t\notin\mathcal N$，任意 $s_i\in\partial_t q(t_i,b_i)$ 必趋于 $r(t,b)$。这只用 $q$ 对磁密度连续和对质量的凸差商夹逼。因此 $b$ 在紧段时连续性可对选取的斜率一致使用。由 $q(t,0)=P(t)$ 和 $A$ 随 $t$ 不增，有 $r(t,b)\ge P'(t)$。取等时的整份热场边缘由[热场比较 (1)](domination.md#结论)。联合可微性及共存段结论按[联合次梯度的截面](coexistence.md#共存段上的热密度)得到，包括 $H=0$。

另有全部质量点都可用的线性增长界，
$$
        |s|\le C_T(1+|b|),\qquad
               s\in\partial_t q(t,b),\qquad |t|\le T .             \tag{3}
$$
事实上按[全轴热压强界](../gauge/quadratic.md#二次压强)及[物理磁密度双边界](../insertion/burden.md#结论)，有 $q(t,b)\ge-C_T(1+|b|^2)$。取 $d=1+|b|$，用 $q(t\pm d,b)\le P(t\pm d)\le C(t\pm d)^2$ 在 $t$ 两侧作差商，得 (3)。这里先取连续压强后才改变有限的质量参数，不要求一个格距同时处理所有 $b$。
