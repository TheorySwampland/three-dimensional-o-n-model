# 任意硬割的 Schur 比较与同图时间衰减等价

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

由 (2) 取 $v=t\mathbf1_S$ 再令 $t\to\infty$，左端取实际避开，右端在 $S$ 外取 $(G^{-1}|_{S^c,S^c})^{-1}$，即 Schur 补。反过来，在原图每点 $i$ 额外接 $m$ 枚叶子，每边强度 $\lambda_i=2\sqrt{v_i/m}$，全部叶子合成 $S$。积分掉叶子后原图边缘不变。给定原点自旋，每叶的条件均值为 $g_i z_i$，$g_i=I_1(\lambda_i)/I_0(\lambda_i)$，条件噪声之间正交，方差 $1-g_i^2$，且均与原图正交。于是加叶图的 Schur 补等于
$$
       \left(G^{-1}+\operatorname{diag}
                        \left(\frac{m g_i^2}{1-g_i^2}\right)\right)^{-1}
                    \longrightarrow (G^{-1}+V)^{-1},
$$
由线性最小二乘的配方或矩阵求逆公式即可。

对左端，给定原图内步列与实际时间，余图平方半径为 $\mathbf1-T$。加叶图中要求没有步进入叶子，故相对原图的唯一区别是余图与初图的真空比多出
$$
             \prod_i\left(\frac{I_0(\lambda_i\sqrt{1-T_i})}
                                     {I_0(\lambda_i)}\right)^m
                  \longrightarrow e^{-v\cdot T}.
$$
各因子至多一，按桥积分可取极限。于是甚至只须对删除叶子的情形证明 (1)。$m$ 的增加不涉及任何原图极限。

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
