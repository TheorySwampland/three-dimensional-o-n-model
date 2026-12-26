# 平行子层负响应的平方预算与逐点变化

研究推导，待复核。三维最近邻零场 XY，有限自由子图。给定非负端点对权 $w_{xy}$，写 $F=\sum w_{xy}G_J(x,y)$，$h_e=\partial_{J_e}F>0$。这里是实际温度导数。取 $0<J_i\le\beta_c$，允许不齐次。给定受测键集 $E$，记 $r_{ij}$ 为两键的最小端点距离加一，设
$$
         \sup_{i\in E}\sum_{j\in E}r_{ij}^{-2p}\le B ,
$$
其中 $1<p<3/2$ 如[普通严格幂](../xy/endpoint.md)，$B\ge1$。例如[子层](../solid/onset.md#结论)的全部穿面键，无须先抽成匹配，均可取 $B$ 为固定常数，因为局部计数幂为 $2+\alpha<2p$。

对 $e=uv$ 记
$$
  H_e=\tfrac12\sum_{x,y}w_{xy}\langle
                 \cos(\theta_x+\theta_y-\theta_u-\theta_v)\rangle_J,
   \qquad a_i=-J_i\partial_{J_i}\log h_e .
$$
$H_e$ 取当前异温图的值。[真空与按定向平方改权 (7)](../fidelity/matching.md#只按一条键的角流平方改权)给 $a_i=2\mathbb E_0 n_i-\mathbb E_{\nu_e} k_i$ 于 $i\ne e$。下文也允许 $e\in E$，这时 $a_e$ 始终按微分定义。则
$$
 \boxed{\qquad
        \sum_{i\in E}(a_i)_+^2\le C B\log(H_e/h_e).
       \qquad}                                                     \tag{1}
$$
常数不读两端、各键下界、$H_e$ 大小或图大小。这给出与**同一图上到访上界的比**有关的费用。若 $J_e$ 另有正下界，$H_e$ 与把一枚近腿从 $v$ 移回 $u$ 的普通一访问量可比，见[单边移荷 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)。平方预算的一个用途是控制多个半径和多个子层共同选出的亏量。

## 沿所有非负表一起降低

在任何 $\widehat J\le J$ 上，[能量协方差 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)给 $h_e(\widehat J)\le H_e(\widehat J)\le H_e$，末步为 Ginibre。对两条普通键 $i,j$ 的能量 $C_i,C_j$，同一估计及[普通四点配对](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)给
$$
      0\le \operatorname{Cov}_{\widehat J}(C_i,C_j)
                              \le C r_{ij}^{-2p}.
$$
具体地，要配的是同号两端各出自同一键的角荷矩，故每一种普通配对都用两次跨键点积，后者由 $\beta_c$ 的全格自由点积上控。重合和近点直接用常数。于是以 $\ell_i=\log\widehat J_i$ 为坐标时，$\log Z$ 在受测集上的 Hessian 算子范数至多为 $C B$，因为非对角为 $\widehat J_i\widehat J_j\operatorname{Cov}(C_i,C_j)$，对角还多 $\widehat J_i\langle C_i\rangle$。

另一方面，[双角平方展开](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)使 $Z^2h_e$ 关于全部键强的幂级数系数非负，故在 $\ell$ 坐标下取对数为凸函数。任取非负表 $v$ 支于 $E$，写 $J'_i=J_i e^{-v_i}$，沿线积分得
$$
       \log\frac{h_e(J')}{h_e(J)}
            \ge\sum_i a_i v_i-C B\sum_i v_i^2 .
$$
左侧至多为 $\log(H_e/h_e)$。取 $v_i=(a_i)_+/(2CB)$ 即证 (1)。

固定此前任一较大图 $J^0$，在 $J'\le J\le J^0$ 且只削弱 $E$ 的情形，也有
$$
   \sqrt{\log\frac{H_e(J^0)}{h_e(J')}}
     \ \ge\ \sqrt{\log\frac{H_e(J^0)}{h_e(J)}}-
                         C\sqrt B\,\|\log J'-\log J\|_2 .           \tag{2}
$$
只须逐点使用 (1)，仍以 $H_e(J^0)$ 作较大的共同分子，分母不动时可先给根号内加正数。因为沿削弱方向只需对数导数的正增长，所以不要求对大幅增加的键保持相同控制。

## 超过对数时的必要分布

用[单子层的取样 (3)](../solid/onset.md#结论)，$D$ 为整个受测子层，$A=\sum_{f\in B_0}a_f$，$B_0$ 为该处选出的亏量键集。$h_e\ge R^{-C}$，$H_e\le1$，故在该图
$$
          \sum_{i\in D}(a_i)_+^2\lesssim\log R,\qquad
                      A/\log R\longrightarrow\infty.
$$
任取 $0<\eta<1$，仅保留 $0<a_f\le C_\eta\log R/A$ 的键，仍至少有 $(1-\eta)A$ 亏量，且每一项均趋零。特别有效个数 $A^2/\sum_{B_0}a_f^2$ 必须超过任意常数倍 $\log R$。即使看完图再取至多 $o(A^2/\log R)$ 个位置，也只能取得 $o(A)$ 的总亏量。这些限制还不排除大量很弱的亏量沿两个横向方向分布。只用平方预算替换所需的一次预算，仍有横向面积的损失。
