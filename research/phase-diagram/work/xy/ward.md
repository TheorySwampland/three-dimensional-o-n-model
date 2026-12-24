# 横向 Ward 关系的一阶余项

研究推导，待复核。取三维铁磁 XY 模型，自旋 $(X_i,Y_i)=(\cos\theta_i,\sin\theta_i)$，$z_i=e^{\mathrm i\theta_i}$。固定 $\beta_\chi\le\beta\le\beta_c$。在各向同性相互作用外加纵向单点项、纵向增键和正场，指数为
$$
       \sum_{vw}\big[\beta\cos(\theta_v-\theta_w)+t X_v X_w\big]
            +\sum_v (uX_v^2+hX_v).
$$
边按无向最近邻计一次。令 $u,t\ge0$，$u+t>0$，$h>0$，也允许先取 $h\downarrow0$ 的右极限。用自由态记
$$
 m=\langle X_o\rangle,\qquad K(i,b)=\langle Y_iY_b\rangle,\qquad
 \chi_Y=\sum_b K(o,b).
$$

## 结论

当 $u+t+h\downarrow0$，在整个闭温带上一致有
$$
 \boxed{\qquad
          0\le \chi_Y^{-1}-h/m=o(u+t).
       \qquad}                                                       \tag{1}
$$
特别在 $h=0+$，
$$
                 (u+t)\chi_Y\longrightarrow\infty .
$$
还可对任意固定 $j$ 得到
$$
 \boxed{\qquad
      \frac{\sum_b\langle X_jY_oY_b\rangle}{m\chi_Y}\longrightarrow0.
       \qquad}                                                       \tag{2}
$$
这利用了[普通单臂的耗尽](../../../ising-to-o-n/work/embedding/association/last-exit.md#结论)，只用振幅 FKG 会得到 (2) 的左边至多为一。尚未由 (1) 推出阈值重合。

各局部 Fourier 矩都可用 Ginibre 扩盒及取 $h\downarrow0$，因为 $X_vX_w$ 是 $\cos(\theta_v-\theta_w)$ 和 $\cos(\theta_v+\theta_w)$ 的半和。横向和与 (2) 的分子也可取这两个极限，由[弱轴指数界](../axis/transverse.md#有限图)及振幅 FKG 的逐项界 $0\le\langle X_jY_oY_b\rangle\le\langle X_j\rangle K(o,b)$ 即得。右极限 $m>0$ 由[单向增键定理](../disorder/axis.md)及 Ginibre 给出。有限盒中对一切角同时旋转，在 $Y_o$ 上分部积分，扩盒后用平移不变性得到
$$
  m=h\chi_Y+2u\sum_b\langle X_oY_oY_b\rangle
              +t\sum_{j\sim o}\sum_b\langle X_jY_oY_b\rangle .       \tag{3}
$$
所以只需证 (2)。

## 一条通至正场的路径

在任意有限图的上述模型中，允许各个参数依点或依边非负变化。记 $m_i=\langle X_i\rangle$。有
$$
   0\le\langle z_i z_j z_k\rangle
       \le m_i\langle z_j z_k\rangle+
            m_j\langle z_i z_k\rangle+m_k\langle z_i z_j\rangle       \tag{4}
$$
包括标签重合的情形。

用[实坐标配对](ray.md#先披露所有场腿)，将每个 $u$ 副本的两枚 $X$ 腿连成强制使用 $X$ 的自环，每个 $t$ 副本的两枚 $X$ 腿也连成强制使用 $X$ 的边，只有 $h$ 腿不连。各向同性边称为普通边。先保留全部配对而对每个分量求和颜色。不含强制边的纯普通圈得权二。两枚 $z$ 腿经纯普通路径相接，收缩为 $1+\mathrm i^2=0$。被强制边或 $h$ 腿定色的分量颜色必为 $X$，收缩为一。因此只剩非负项。三枚带标号的 $z$ 腿中，至少一枚沿这套配对到达一条 $h$ 腿。

对从 $i$ 腿到达某条 $h$ 腿的部分，先取出这整条路径。每点余下半径记为 $r_v$，用[单纯形积分](ray.md#先披露所有场腿)处理各点配对的阶乘。路径中的普通边和强制边分别在各自副本中选择编号，同样消去二项式系数。余图的参数在每个未取走的端点处乘 $r_v$，故 $u_v$ 变成 $u_v r_v^2$，$t_{vw}$ 变成 $t_{vw}r_v r_w$，$h_v$ 变成 $h_v r_v$，普通耦合也变成 $\beta_{vw}r_v r_w$。余下外腿贡献为
$$
               r_j r_k \langle z_j z_k\rangle_r
                         \le \langle z_j z_k\rangle
$$
乘余图真空配分，不等式由 Ginibre。将余下两枚外腿拿掉后，取出路径与余图真空的总权除原图配分恰是 $m_i$，因为单枚 $z_i$ 只能接到 $h$ 腿。对三种起点求和就得到 (4)。

## 纵向单源的局部律

以下任取 $\beta_n\to\beta\in[\beta_\chi,\beta_c]$ 及 $u_n+t_n+h_n\to0$，$u_n+t_n>0,h_n>0$。对齐次参数取足够大的自由盒，以下用有限盒记号并常省略 $n$。可令各固定位置 $i$ 的行和及纵向均值满足
$$
 \chi_Y(i)/\chi_Y(o)\to1,\quad \chi_Y(o)\to\infty,\qquad
 m_i/m_o\to1,\quad m_o\to0,\quad h/m_o\to0 .                       \tag{5}
$$
同时令任意固定总荷非零的 Fourier 单项式期望趋零。确实全格态的任意聚点由平移不变性及[无磁化时的分类](../../input/README.md#哪些温度必须分清)为参数 $\beta$ 的各向同性自由态。行和发散由 Fatou。最后一项可先用 Ginibre 去掉 $u,t$ 并缩到任意固定盒，在此盒送 $h\to0$ 所得 $m_o/h$ 极限为对应的纵向零场行和，再增大固定盒。自由盒的对角列还可迫使 (2) 左边任意逼近全格值。

在 $X_i$ 单外腿的实配对展开中，除去配分后以 $m_i$ 归一，称为纵向单源。现在将每份 $u,t$ 的两枚 $X$ 腿拆开，连同 $h$ 的单腿统称为场腿。由外腿 $X_i$ 经普通边至某条场腿，设其位置为 $b$。将此场腿作标记，先披露其它所有场腿之间的路径，暂时保留从 $i$ 至 $b$ 的路径不读。用[先披露所有场腿](ray.md#先披露所有场腿)的积分，得到
$$
                  m_i=\frac12\int p_i p_b G^p(i,b)\,\lambda_n(dp,b).
                                                                    \tag{6}
$$
这里 $p$ 是披露后的余半径，$G^p$ 为普通耦合 $\beta_n p_vp_w$ 的各向同性点积。正测度 $\lambda_n$ 包括全部场腿及其标记的权、披露的路径、半径积分和余图真空与原图真空的配分比。此测度与 $i$ 无关。即使标记腿属于某一对 $u,t$，其另一条腿仍可像其它场腿一样披露。给定披露后，剩下的有源配对按闭圈随机定向和外腿路径从 $i$ 至 $b$ 定向，恰得普通有向流的配对律。

为用[混合单根识别](ray.md#允许混合的单根识别)，须证标记位置趋远且各固定窗中没有披露的路径。先看局部的度。令 $d_v$ 是点 $v$ 的全部配对数，$k_v$ 是其中披露的配对数。在纵向单源下，$v$ 处全部场腿数的期望为
$$
     \frac{h\langle X_i X_v\rangle+
      2u\langle X_i X_v^2\rangle+t\sum_{w\sim v}\langle X_i X_v X_w\rangle}
     {m_i}
           \le h/m_i+2u+C t .                                       \tag{7}
$$
为证末项，给定振幅 $a=|X|$，用 $\sigma$ 记 $X$ 的符号。条件 Ising 上由 GKS，
$$
 \langle\sigma_i\sigma_v\sigma_w\rangle_a
             \langle\sigma_v\sigma_w\rangle_a\le\langle\sigma_i\rangle_a,
 \qquad
 \langle\sigma_v\sigma_w\rangle_a\ge
     \tanh(\beta_n a_v a_w)\ge c a_v a_w .
$$
同样条件下，$Y$ 的符号独立于 $\sigma$，故 $\langle X_iY_vY_w\rangle\le m_i$。由普通边副本期望 $\beta_n\langle X_i \cos(\theta_v-\theta_w)\rangle/m_i$ 一致有界，结合 (7) 得 $\mathbb E_i d_v\le C$ 对固定 $i$ 成立。(7) 同时排除了固定窗内的标记场腿。

再看一个指定配对。拆开强制边的表示下有
$$
            \mathbb E_i\frac{k_v}{1+d_v}=
                    \frac{\langle z_i z_v^2\rangle}{m_i}.             \tag{8}
$$
确实插入三枚 $z$ 时，任何两枚经纯普通路径互接都为零，故三枚分别通至场腿。保留 $i$ 腿，把另外两条路径在 $v$ 接成一处指定配对，必属于披露部分。逆向有两种顺序，增一对的权比为 $1/(2+2d_v)$。式 (4)、(5) 和二荷矩趋零给出 (8) 右边趋零。由度数界和 Cauchy，$\Pr_i(k_v>0)\to0$。于是 (6) 满足混合单根识别的全部条件，取 $T_n=2m_o$。

特别地，固定窗中的 $d_v$ 联合律在纵向单源下依总变差趋于普通单源的对数律，计入起点外腿。真空下相应的局部律趋于普通真空，可直接用局部降阶乘矩及扩盒极限，或如[横向开迹 (3)](ray.md#先披露所有场腿)先披露所有场腿。在 $t>0$ 时同样将两枚 $t$ 腿拆开，该式不变。

## 有限处削弱与完整横向路径

令 $r\in[0,1]^{V_n}$ 在固定窗 $D$ 之外为一。按 (4) 证明中的规则削弱一切参数，记此图未缩放的均值为 $m_j^r=\langle X_j\rangle_r$。实配对立即给出
$$
        \frac{m_j^r}{m_j}
              =\frac{\mathbb E_j\prod_{v\in D}
                             r_v^{2d_v-\mathbf1_{v=j}}}
                     {\mathbb E_{\rm vac}\prod_{v\in D} r_v^{2d_v}}
           \ \longrightarrow\ \Lambda_j(r).                         \tag{9}
$$
这里 $0^0=1$。分母由改变有限处的指数代价一致远离零。上节的总变差收敛使极限在全部这些半径上一致。用普通各向同性 $j,b$ 两端流作同一计算，取 $b$ 在窗外并送远，即知极限为 $\lim_{|b|\to\infty}G^r(j,b)/G(b)=\Lambda_j(r)$，见[有限处削弱](../../../ising-to-o-n/work/embedding/association/last-exit.md)。这里也用了 $G(j,b)/G(b)\to1$。

最后取对 $b$ 求和的 $Y_oY_b$ 配对展开，以 $\chi_Y(o)$ 归一。按[横向开迹](ray.md)给配对分配单纯形时间，把 $Y$ 外腿间的整条路径取出，包括终点配对。所余半径 $r_v$ 的平方等于一减去取走的配对所占总时间。按相同的单纯形积分，插有 $X_j$ 的图只多出一个留给余图的外腿，因此有精确等式
$$
          \frac{\sum_b\langle X_jY_oY_b\rangle}{m_j\chi_Y(o)}
                     = \mathbb E_Y\big[r_j m_j^r/m_j\big].            \tag{10}
$$
可先固定路径与各次时间，未用配对的总权中出现的真空配分刚好换成余图的单源配分，再乘外腿 $r_j$。这说明 (10) 无需把两种插入下的条件时间律视为相同。

令 $r^{(k)}$ 仅减去开头 $k$ 个路径配对的时间，路径提前完成时就减去全程。由 Ginibre，(10) 右边至多为 $\mathbb E_Y[r_j^{(k)} m_j^{r^{(k)}}/m_j]$。固定 $k$，此半径只改动固定窗，故由 (9) 和[横向开迹的带标记前缀极限](ray.md#多个壳层上的换源)，上界趋于
$$
                        \mathbb E_o
                      [r_j^{(k)}\Lambda_j(r^{(k)})]                  \tag{11}
$$
其中读普通单臂。该前缀极限在当前参数下仍成立。拆开 $t$ 腿后披露论证逐式保留，先取出 $Y$ 路径时余图只多了 $t r_v r_w$ 的强制边，$\langle \cos 2\theta_v\rangle_r$ 仍由 Ginibre 统一控制。

在普通单臂上，每个固定窗的全部配对数有限，故 $r^{(k)}$ 最终在该窗等于整条臂留下的半径 $p$。由单调性，
$$
             \limsup_k\Lambda_j(r^{(k)})
                \le\inf_{D\text{ 有限}}\Lambda_j(p|_D)
                =\Lambda_j(p)=0
$$
几乎必然。末个等号为[最后离盒的耗尽结论](../../../ising-to-o-n/work/embedding/association/last-exit.md#结论)。因此 (11) 趋零，得 (2) 及 (1)。各正场列均如此，故也包含先取 $h\downarrow0$ 的情形。
