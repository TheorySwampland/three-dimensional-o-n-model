# 时间衰减的严格初始增量与森林上的大剂量余量

**研究推导，待复核。** 仍取有限零场铁磁 XY，复二点矩阵 $G$ 严格正定。对任意 $v_i\ge0$，记 $V=\operatorname{diag}(v)$，定义
$$
          M(v)_{ij}=\int e^{-v\cdot T}\,d\Pi_{ij},
$$
$\Pi_{ij}$ 是总质量 $G_{ij}$ 的普通桥，$T$ 为各点实际时间。$M(v)$ 也是[根闭迹过程](../../non-gaussianity/interior/damping.md)终图的磁核均值，故半正定。

## 等价

下列两条作为对一切有限图的陈述等价，
$$
  \begin{aligned}
      &M_S\succeq G/G_{SS} &&\text{对任意删点集 } S,                 \tag{1}\\
      &M(v)\succeq (G^{-1}+V)^{-1} &&\text{对任意 }v\ge0.              \tag{2}
  \end{aligned}
$$
$M_S$ 表[实际避开](hard.md)，两侧在 $S$ 以外读矩阵。将两处的矩阵序都换成只对非负实表的二次型比较也等价。若只许有限度数或固定图族，下文从 (1) 到 (2) 的加叶步骤须确保加叶后 (1) 仍然适用。

这一等价正是[用叶点实现时间衰减 (1)](../../non-gaussianity/fock/leaf.md#两种全图命题等价)在圆周图的情形。对非负实表也是同一证明，按原图测试，所有新增弱叶的系数取零。

## 一个点和一阶比较

固定 $i$，记 $H_i(a,b)=\mathbb E z_i^2\bar z_a\bar z_b$。由[有号单点比较](hard.md)及[一访换向](../../large-charge/twotrail.md#单点次数与访问概率)，$H_i\preceq G_{\cdot i}G_{i\cdot}$。单点的访问时间在被访问时均匀，亦可用[按任意比例删回线](../../non-gaussianity/cascade/erosion.md#普通桥与点积)和根闭迹生成元算出，
$$
 M(t\delta_i)=G-\left(1-\frac{1-e^{-t}}{t}\right) H_i
                       \succeq (G^{-1}+t\,\delta_i\delta_i^{\mathsf T})^{-1}.
$$
因为 $(1-e^{-t})/t\ge(1+t)^{-1}$。为直接核对均匀律，避开 $i$ 的读数不随在 $i$ 删圈而变。到过 $i$ 的读数在按比例 $u$ 删回线后乘 $1-u$，本点平方半径也乘 $1-u$。由根闭迹生成元，$q_i^k$ 乘以到过 $i$ 的读数的像，是 $-(k+1)/(k+2)$ 乘 $q_i^{k+1}$ 及同一读数。连续取 $k$ 阶得时间矩 $1/(k+1)$。特别对任意 $v\ge0$，
$$
  \left.\frac{d}{dt}\left(M(tv)-(G^{-1}+tV)^{-1}\right)\right|_{t=0}
             =G V G-\tfrac12\sum_i v_i H_i
                           \succeq\tfrac12 G V G .                  \tag{3}
$$

由[严格下界 (2)](price.md)，当度数有界、非零边强有统一上下界且下界为正，(3) 的左端在任意实表 $f$ 上还满足
$$
   \ge c\sum_{i,y} v_i K_{iy} f_y^2,\qquad
                   K_{iy}=\langle z_i^2\bar z_y^2\rangle .
$$
这里用 $\tfrac12 G(i,f)^2+\eta(f_i-G(i,f))^2\ge c f_i^2$。因此每个固定连通有限图、每个固定非零方向 $v\ge0$ 上，(2) 在足够小的正倍数 $tv$ 处有严格余量，即使 $v$ 只支在少数点上。这个小倍数可以依赖图和方向。

## 大剂量必要条件

若 (2) 对全图等剂量成立，则
$$
                \boxed{\qquad
                     G^{-1}\succeq \tfrac12\left(
                     \operatorname{diag}((JG)_{ii})-J\right).
                       \qquad}                                     \tag{4}
$$
这里 $J$ 对称且无自边。记 $d_i=(JG)_{ii}/2$，即 $r_i=1$ 处的平方半径导数 $\partial_{r_i}\log Z(r)$。对固定图有
$$
    M(t\mathbf1)=t^{-1}I+t^{-2}\left(J/2-\operatorname{diag}(d)\right)
                                            +O(t^{-3}).
$$
确实零步迹仅在本点读一枚时间，真空比为 $1-T_i d_i+O(T_i^2)$。一步迹有两枚时间和权 $J_{ij}/2$，真空比为 $1+O(T_i+T_j)$。更长的步列用真空比至多一，逐次时间积分放大到 $[0,\infty)$，由固定图上的几何级数给出余项。与 $(G^{-1}+tI)^{-1}$ 的展开比较即得 (4)。

(3) 只控制原点附近。若试图把它沿根闭迹过程直接迭代，出现 $F^q V F^q$ 的均值，$F^q$ 为随机末图磁核。上界所需的是均值的乘积，不能由 Jensen 得到。一般割的 (1)、(2) 尚未解决。

## 任意有限森林的统一大剂量

有限森林上 (4) 的左端减右端至少为 $I/2$，无须给边强大小或顶点度数任何一致上界。若另有 $\sup_i\sum_j J_{ij}\le B$，则存在只依赖 $B$ 的 $t_0<\infty$，当所有 $v_i\ge t_0$ 时有
$$
             M(v)^{-1}\preceq G^{-1}+V-\tfrac14 I.                 \tag{5}
$$
此处使用[大剂量展开](../../non-gaussianity/schur/dose.md)的方法，有限森林的精度阵可直接算出。

对边 $e$ 写 $g_e=I_1(J_e)/I_0(J_e)$，$c_e=g_e/(1-g_e^2)$。非零边的参数满足
$$
                      0\le \lambda_e=c_e-J_e/2\le c_e/2 .
$$
事实上 $g'=1-g^2-g/J$，又 $g'\ge0$ 由余弦的方差，$g'\le g/J$ 由 $I_1(J)/(J I_0(J))$ 对 $J$ 递减。后者也可由两个偶次幂级数对应系数比 $1/(2k+2)$ 递减直接得到。树上各边角差独立，故任两点二点是路上 $g_e$ 的乘积。逐边消叶，或直接相乘，得
$$
  G^{-1} = I+\sum_{e=ij} c_e
                       \begin{pmatrix}g_e&-1\\-1&g_e\end{pmatrix}_{ij}.
$$
(4) 的两边之差恰将 $c_e$ 换为 $\lambda_e$。每棵树选根并让边从父指向子，把每个子点的 $I/2$ 交给其唯一父边。则每边留下的二阶块
$$
              \begin{pmatrix}
                   \lambda_e g_e &-\lambda_e\\
                   -\lambda_e &\lambda_e g_e+1/2
              \end{pmatrix}
$$
均为半正定，因为 $\lambda_e(1-g_e^2)\le g_e/2$。这证明了统一余量。

最后写 $t=\min v_i$，$A=\operatorname{diag}(d)-J/2$。同上逐步长展开得
$$
          V M(v)V=V-A+E,\qquad \|E\|_{\rm op}\le C_B/t
$$
对 $t\ge 2B+2$ 成立。零步迹泰勒项的常数统一，因为只改一个点的半径，区间 $q_i\ge1/2$ 上两次导数只需该点所有边强和。单步同理只改两点，用一阶误差。局部时间超过 $1/2$ 的区间可用指数尾。长 $\ell\ge2$ 的迹消去两个端点的积分后还留 $\ell-1$ 枚时间，故绝对行和至多 $\sum_{\ell\ge2}(B/2)^\ell t^{1-\ell}$，即使两端重合也各有一枚单独时间。取逆，利用 $\|A\|\le B$ 得 $M(v)^{-1}=V+A+O_B(t^{-1})$，与森林上的统一余量合并即得 (5)。
