# 隐一符号后的二次输运不等式

取[单符号投影](sign.md)的任意有限图，固定 $2\le N<\infty$。边作用为 $J_{ij}T_iT_j+z_i^{\mathsf T}L_{ij}z_j$，$\|L_{ij}\|\le J_{ij}$，可见投影 $z_i$ 上允许凹单点势。沿隐藏轴 $T$ 加非负场 $h_i$。以 $\rho$ 记整张可见表的边缘。以下为研究证明，待复核。

## 结论

对点集 $S$ 和正权 $d_i$，$W_d^2$ 表示以 $\sum_{i\in S} d_i |z_i-z_i'|^2$ 为代价的最优耦合费用。以 $D$ 表示相对熵。下列两种选择都成立
$$
   \boxed{\qquad
       W_d^2(\rho_S,\lambda)
             \le 200 D(\lambda\Vert\rho_S)
           \qquad\text{对任意概率 }\lambda .
          \qquad}                                                     \tag{1}
$$

* $h_i>0$ 于 $S$，可取 $d_i=h_i$。也可取 $d_i=h_i/\sup_z m_i(z)$，其中 $m_i(z)$ 是给定可见表的条件纵磁化。
* 全图 $h_i=0$，任取严格正的 $a_i$，可取 $d_i=a_i/\sup_z (K(z)a)_i$，$K$ 是给定投影后 $T$ 的条件二点。特别地取 $a_i=1$ 于 $S$，其余送零，可取 $d_i=1/|S|$。

第一种下，场外的任意多点无需补场。所有费用均用欧氏投影，不包括被略去的符号。关键是平方恒等式还可容许一次非局部、非凹的扰动，其 Hessian 只按算子范数计。

## 一　非局部势

第一种先取全图正场，记 $b=h$，$m,M,D_0=mm^{\mathsf T}-M$ 取[实际场下的条件矩阵](ghost.md)。第二种记 $b=a$，取[四腿矩阵](sign.md#一四腿系数)，此时 $m=Ka$。两种情况都有
$$
       0\le M_{ij}\le m_i m_j,\qquad D_0\succeq0,\qquad
                       d_i m_i\le b_i\quad(i\in S).
$$
四腿矩阵的逐项上界也可从[实际场的逐项界](ghost.md#定理)取场 $t a$ 的二阶系数得到。

在 $\rho$ 上再乘 $e^B$ 归一化，$B$ 光滑且只读 $y_i=\sqrt{d_i}z_i,\ i\in S$。条件符号律保持原样。在[分部公式与平方公式 (4)、(5)](sign.md)中只须给 $g_i(w)$ 增加 $w_i\cdot\partial_{z_i}B$，给平方右侧积分内增加
$$
      -\sum_{i,j\in S}M_{ij}
        (\sqrt{d_i}w_i)^{\mathsf T}
                (\partial_{y_i}\partial_{y_j} B)
                       (\sqrt{d_j}w_j).                              \tag{2}
$$
确实在两次分部中将测试乘以 $e^B$ 就得新的 $g$。再次分部时落在 $w$ 上的微分仍由第二式抵消，落在 $\partial B$ 上给出 (2)。像稠密性的球面提升证明只改变光滑严格正的密度因子，原样适用。

令 $\|\nabla_y^2 B\|_{\rm op}\le1/4$。在 (2) 中分别使用 $mm^{\mathsf T}$ 与 $D_0$ 的 Gram 表示。对任一 Gram 阵 $\langle p_i,p_j\rangle$，只需把 Hessian 张量上恒等算子，作用到 $(\sqrt{d_i}w_i\otimes p_i)_i$ 上。因两份 Gram 阵的对角元各至多 $m_i^2$，故 (2) 的绝对值至多
$$
       \tfrac12\sum_{i\in S} d_i m_i^2 |w_i|^2
                       \le\tfrac12\sum_{i\in S} b_i m_i |w_i|^2 .
$$
这里并未要求 $M$ 是半正定矩阵。质量项还余一半，故由原方差证明，对扰动后的 $y$ 边缘 $\mu_B$ 及其光滑测试 $G$，
$$
       \operatorname{Var}_{\mu_B}G
           \le 2\,\mu_B\sum_{i\in S}
                       \frac{m_i d_i}{b_i}|\nabla_{y_i}G|^2
           \le 2\,\mu_B|\nabla_y G|^2 .                             \tag{3}
$$
中项中的条件量按整张投影表积分。第一种在 $S$ 外有零场时先补正场趋于零，可见闭球上条件均值一致连续，点权也可取对应极限。

## 二　一个沿倾斜曲线的估计

写 $\mu$ 为未扰动的 $y$ 边缘。对欧氏空间上的光滑 $U$，$\|\nabla^2 U\|_{\rm op}\le2$，取 $\mu_t$ 为倾斜 $e^{tU}$ 后的概率，$0\le t\le 1/8$。写 $A(t)=\mu_t|\nabla U|^2$。由 (3)，
$$
 \begin{aligned}
   \operatorname{Var}_{\mu_t}U&\le2A(t),\\
   \operatorname{Var}_{\mu_t}|\nabla U|^2&\le32 A(t),\\
   |A'(t)|&\le 8 A(t).
 \end{aligned}
$$
末式用前两式控制协方差。对对数矩母函数的二阶导数积分，得
$$
      \log\mu e^{t(U-\mu U)}
                     \le e^{8t}t^2\,\mu|\nabla U|^2 .                \tag{4}
$$
只要求 $U$ 在全空间一阶连续且梯度为 $2$-Lipschitz 也够，用光滑卷积逼近即可。

## 三　从最优耦合中取测试

写 $\nu$ 为 $\lambda$ 按同一点权变换后的律。取 $(x,y)$ 为 $\mu,\nu$ 的最优平方耦合，$W^2=\mathbb E|x-y|^2$。其支撑上有某个有限凸函数 $\phi$ 使 $y\in\partial\phi(x)$。这里给出所需构造。由最优性，任一有限支撑点列满足 $\sum_i y_i\cdot(x_{i+1}-x_i)\le0$，末项回到起点。若严格违反，可在这些点的小邻域内各抽出少量等质量，独立抽取各对并循环移动第一坐标，严格降低费用。固定一个支撑点作为起点，取所有从此出发的有限列，在最后一步令 $x_{i+1}=u$，对和式取上确界即为 $\phi(u)$。回到起点时为零，斜率一致有界，故处处有限。追加任一支撑点给出所需次梯度。

置
$$
        U(z)=|z|^2-(\phi+|\cdot|^2/2)^*(2z).
$$
星号是凸共轭。最大点 $X(z)$ 唯一且 $2z-X(z)\in\partial\phi(X(z))$，故由次梯度的单调性
$$
        |X(z)-X(z')|^2\le 2(z-z')\cdot(X(z)-X(z')) .
$$
以两个最大点分别作试验可得 $\nabla U(z)=2(z-X(z))$，上式给出梯度的 Lipschitz 常数至多二。在 $z=(x+y)/2$ 有 $X(z)=x$，故梯度恰为 $y-x$。沿线段积分并用 $2\int_0^1|t-1/2|\,dt=1/2$，得到
$$
          \nu U-\mu U\ge W^2/2,\qquad
                         \mu|\nabla U|^2\le4W^2 .
$$
于是由熵不等式及 (4)，在 $t=1/64$ 有
$$
      W^2/2\le 64 D(\nu\Vert\mu)+4 e^{1/8}W^2/64 .
$$
吸收末项即证 (1)。本页利用光滑小曲率扰动下的统一方差界，单用原始未扰动的谱隙没有这一推论。
