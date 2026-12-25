# 普通开迹首次碰到斜面后，未走过的一侧须有常数量级的真空响应损失

研究推导，待复核。考虑三维最近邻 XY 的假设温带 $\beta_\chi<\beta_c$。在相距 $4R$ 的两源之间，选一张离两端都至少 $R/3$ 的斜面，从一端按**单份**普通开迹走到首次触面，留下已耗时间削弱的图。取斜面向另一侧伸出的全部边。在原图两点间，典型斜面上的变温响应按严格负幂趋零。在余图的触面点与另一端之间，同一批边的响应却有常数下界，实际只需第一触点处任一朝前的边。两者之差恰由**零荷**的余图与原图之差支付。这个论证也适用于这批边上的整数净流二阶矩，给出半正定矩阵恒等式。

## 斜面的几何

取自由盒 $\Lambda=[-M,M]^3\cap\mathbb Z^3$，$M>5R$，源为 $x=0,y=4Re_1$，$R\ge2$ 为整数。令 $\ell(z)=z_1+z_2+z_3$，
$$
    D_s=\{\ell=s\}\cap\Lambda,\qquad
    E_s=\{(i,b):i\in D_s,\ b\in D_{s+1},\ b\sim i\},
                    \qquad R\le s\le 2R.
$$
令 $r_v\in[0,1]$ 任取，只要求在 $\ell\ge s$ 为一。写 $J^r_{vw}=\beta r_v r_w$，$G^r$ 为这张图的普通点积。用 $\mathbb E^r_{iy}$ 表示物理有向流取散度 $i-y$ 时的期望，$n_{vw}$ 计从 $v$ 到 $w$ 的净数。零散度写下标 $0$。令
$$
 Q^r_e(i,y)=J^r_e\partial_{J^r_e}\log G^r(i,y).
$$
省略上标即所有 $r_v=1$。固定一个正紧逆温区间。对任意 $i\in D_s$ 及任意 $e=(i,b)\in E_s$，都有与盒和 $r$ 无关的常数
$$
 \boxed{\qquad \mathbb E^r_{iy} n_e\ge c,\qquad
                        Q^r_e(i,y)\ge c'.\qquad}                     \tag{1}
$$
普通坐标面的一枚后邻点未必有保留强度的短绕路，以下用斜面避免这个问题。

### 在第一触点后钉住一条出边

删去 $i$ 后的图用上标 $-$ 表示，保留其它半径。

在给定有向流的每一点均匀配对，跟踪从 $i$ 到 $y$ 的开迹，取最后离开 $i$ 的边 $iv$。从这一支箭头开始的后缀不再碰 $i$。由两端互换，对从 $y$ 首次触及 $\{i\}$ 用[一次到达式](../erosion/once.md#有限图上的分离)。末步以前的路径都在删点图。对给定前段的时间标记，记新的半径为 $\tilde r$。将 $i$ 加回余图，配分比相对原图至多付出 $e^{6\beta}$，因为加点前后指数至多相差 $6\beta$，加点后的原图配分不减。停止处的 $\tfrac12 J^r_{iv}$ 取出后，余下正是从 $y$ 到 $v$ 的删点开迹计数，允许零步。具体地，末步前在 $v$ 的最后一段停留时间即删点开迹在终点的那段时间，因在终点仍有一个外腿。这证明
$$
                   G^r(i,y)\le e^{6\beta}
                         \sum_{v\sim i}\tfrac12 J^r_{iv} G^-(v,y).     \tag{2}
$$

$i$ 至少有两根朝前的格边，否则两坐标等于 $M$，与 $\ell(i)\le 2R<M$ 矛盾。两个前邻点在删点图中可经 $i+e_a+e_b$ 用两步相连。对后邻点 $v=i-e_d$，选一个可走的前方向 $e_a,\ a\ne d$，则 $v,v+e_a,i+e_a$ 是删点后的两步路，边强为 $\beta r_v,\beta$。因此按 Ginibre 三角乘积及单键下界，
$$
        G^-(v,b)\ge c r_v,\qquad
                  G^r(i,y)\le C G^-(b,y).
$$
第二式用了 $G^-(b,y)\ge G^-(b,v)G^-(v,y)$ 及 (2)。$b$ 与 $y$ 确有正强度连接，例如先升至盒的上角，再走到 $y$，全程可在 $\ell\ge s+1$ 内。

流的降阶乘给
$$
 G^r(i,y)\,\mathbb E^r_{iy} n_{ib}
   =\tfrac\beta2\left[G^r(b,y)
        -\langle\cos(2\theta_i-\theta_b-\theta_y)\rangle_r\right]
   =\beta\langle\sin(\theta_b-\theta_i)
                      \sin(\theta_y-\theta_i)\rangle_r .
$$
将 $\theta_i$ 固定为零。其余点上的场非负且沿第一轴。在未归一的分子展开所有场及键，只留无场项给至少 $Z^- G^-(b,y)/2$，其余项按实坐标球矩非负。又 $Z^r\le e^{6\beta}Z^-$。这就证明 (1) 第一项。

第二项用[定向平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#问题与结果)。净流均值是两份合并以后指定边上各支方向条件均值之和的期望，因无源份净均值为零。故其平方不超过 $Q^r_e(i,y)$ 乘该边两份支数的期望，后者至多 $2\beta+2$，见[任意背景加一偶极](../xy/coin.md#结论)。得到 (1)。

## 有源变温与真空损失的逐边恒等式

回到原图，从 $x$ 沿一份 $x-y$ 流的普通开迹走到第一次碰 $D_s$。用 $I$ 记第一次碰到的位置，把它之前的前缀与单纯形时间记为 $\gamma$，$\ell_v^\gamma$ 是已经使用的时间，$r_v=\sqrt{1-\ell_v^\gamma}$。在 $I$ 还未用时间。以下对记录的平均写 $\mathbf E_s$。按照[给定前缀后的分解](../../../ising-to-o-n/work/xy-threshold/arm.md#条件于任何有限前缀)，给定 $\gamma,I$ 后，余下箭头的条件律为 $\mathbb E^r_{Iy}$，没有经过的全部边均只读余图上的计数。

对任何 $\ell\ge s$ 一侧内部的边 $e$，令 $g_e^r=G^r(e_-,e_+)$。则
$$
         \boxed{\quad
            Q_e(x,y)+\beta\mathbf E_s(g_e-g^r_e)
                           =\mathbf E_s Q^r_e(I,y).
                   \quad}                                          \tag{3}
$$
这是两份物理箭头总次数的一阶矩之差，等价地把 $Q_e$ 写成有源次数期望减无源次数期望。三项都非负。向 $E_s$ 求和，用 (1)，得到
$$
       Q(E_s)+\beta\sum_{e\in E_s}\mathbf E_s(g_e-g^r_e)\ge c',
       \qquad Q(E_s)=\sum_{e\in E_s} Q_e(x,y).
                                                                    \tag{4}
$$

还有对实表的版本。记 $\mathcal C^r_p=\mathbb E_p^r[n n^{\mathsf T}]$，只读未走过一侧内部的全部边。写 $m^r=\mathbb E^r_{Iy}n$。则
$$
       \boxed{\quad
       \mathcal C_{xy}-\mathcal C_0+
                 \mathbf E_s(\mathcal C_0-\mathcal C^r_0)
           =\mathbf E_s(\mathcal C^r_{Iy}-\mathcal C^r_0)
                       \succeq \mathbf E_s m^r (m^r)^{\mathsf T}.
                 \quad}                                             \tag{5}
$$
等号后第一项的半正定下界来自[两列定向的 Gram 式](../erosion/matrix.md#任意多份荷移动)，等号来自相同的余箭头分解。$\mathcal C_{xy}-\mathcal C_0$ 半正定。$\mathcal C_0-\mathcal C^r_0$ 也半正定，因为只降低了一侧的强度，观测边保留原强度。具体地，在更强的无源物理流把各边多出的强度另作记号，将其方向全读出，其余两图合起来只读普通总数。此时和、差两列仍条件独立同律，见[两温度的记录](../erosion/reveal.md#亲和度)。在观测边上没有记号，故两种净数的二阶矩之差正是每列条件均值向量的二阶矩。

## 选中的面

取 $\beta_\chi<a<b<\beta_c$，$R=2^k$。对每个 $R$ 取充分大的有限盒，使整个温区上 $G(x,y)\ge c_{a,b}R^{-3/2}$。这是[倒数和推论](../../../ising-to-o-n/work/infrared/inverse.md#结论)在 $a$ 处的自由逼近。对每个 $R$ 在 $R\le s\le2R$ 一致选面。则
$$
           \int_a^b\frac1{R+1}\sum_s Q(E_s)\,d\log\beta
                         \le C\frac{\log R}R.
$$
因为各组边不交，所有非负项的和由全图温度导数控制。故对几乎每个内部温度，充分大 $k$ 时，除去比例 $O_\beta(k^{-2})$ 的面，均有 $Q(E_s)\le k^5/R$，由 Markov 和可和性。因而 (4) 的第二项至少是固定正常数。

(5) 也有同样的常数障碍。在 $E_s$ 上取迹，右端由 (1) 至少为 $c^2$。为直接应用[支数截断](cut.md#与温度导数的关系)，可在选盒时取 $M=R^2$，$R$ 充分大。事实上按[普通链首次触面后的反射 Cauchy](../xy/inside.md#带根闭迹与内部二荷)即该处 (7) 推导中对普通链的部分，从全格缩到该盒的二点损失至多是六份轴值 $g(\lfloor M/2\rfloor)$，另见[磁化率尺度的同一用法](../xy/slice.md#平面上有一个幂次差距)。在 $a$ 处这项由[二点严格幂](../xy/endpoint.md)即为 $o(R^{-3/2})$，然后用温度单调性。故在上述好面上
$$
       \operatorname{tr}_{E_s}(\mathcal C_{xy}-\mathcal C_0)
            \le K Q(E_s)+C |E_s|e^{-K}=o(1)
                 \qquad(K=12\log R).
$$
综上，在相同的带前缀律下必有
$$
 \boxed{\qquad
     \beta\sum_{e\in E_s}\mathbf E_s(g_e-g_e^r)\ge c'/2,\qquad
     \operatorname{tr}_{E_s}\mathbf E_s(\mathcal C_0-\mathcal C_0^r)
                                                 \ge c^2/2 .
       \qquad}                                                       \tag{6}
$$
两项都在没有被用过任何时间的点上量。未证左边必须小。整片删去斜面后方的图会给远大于常数的粗上界，需要利用实际前缀和所耗时间。
