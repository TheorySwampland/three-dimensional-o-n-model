# 同一非负窗的混合命中单泡下界

取[普通首迹的停时标记](stop.md)的有限连通零场 XY 图，$G_{xy}=\langle s_x\cdot s_y\rangle$，$m_x=G_{fx}$，$V=G_{ff}$，$f\ge0$ 非零。$H$ 为两个各带 $ff$ 外腿的普通有源流中，第一条普通开迹与删掉此迹后重配的第二条开迹相交的质量，已除以两个无源配分函数，$0\le H\le V^2$。

## 定理

任意非负 $w$，均有
$$
 \boxed{\quad
 c\left(\sum_x w_xm_x^4\right)^2\le
 H \sum_{x,z} w_x w_z m_x^2m_z^2G_{xz}^2,\qquad
 c=\frac{\theta}{256}
       \left[(1-\theta^2)\left(1-\frac1{2\theta}\right)\right]^2 .
 \quad}                                                               \tag{1}
$$
任取 $1/2<\theta<1$，例如 $3/4$。常数与度数、耦合、图、窗均无关。允许不连通图，在零边上取正耦合趋零即可，所有开迹质量由有限图指数级数支配。

这是 [Ising I 的有限图二矩](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean#L201)在四腿都按同一个窗求和后的形式，把四阶代价换为混合命中质量。这里无须证明[首臂与搭档](../../ising-i/README.md#首臂保护的具体充分条件)的逐点竞争概率下界。另有[直接用普通链剩余响应的容量判据](capacity.md)。尚缺把 $H$ 交给负四阶累积量的比较，并须另处理三维平方泡图。

## 先选权

若 $\sum_x w_xm_x^4>0$，可归一成一。只须在这个约束下取使
$$
 \mathcal E(w)=\sum_{x,z}w_xw_zm_x^2m_z^2G_{xz}^2
$$
最小的非负权证明 (1)，因为 $H$ 与 $w$ 无关。也可将可选位置限制在原来的标记点集。正耦合连通时各 $m_x>0$，故可取极小权，仍记为 $w$。记 $D$ 为它的正支撑，$E=\mathcal E(w)$。在 $D$ 内转移任意两份无穷小的 $w_xm_x^4$ 质量，一阶变分为零。将所得公共系数再按该质量平均，得到
$$
 \sum_z w_zm_z^2 G_{uz}^2= E m_u^2\qquad(u\in D).
$$
于是对 $x,u\in D$ 有
$$
 \sum_z w_zm_z^2G_{xz}G_{uz}\le E m_xm_u.                             \tag{2}
$$
这里的极小权是确定性的，不读取任何路径。

## 在较早停时用势的极大值原理

固定 $x\in D$，按普通链 $\mathbb P_{fx}$ 取[停时式 (4)](stop.md#二访只须在较早的停时估计)中的样本。在 $\tau_x<\infty$ 时记当前位置为 $y$，当前剩余半径为 $p$，令
$$
 A=\{z\in D:\tau_z\ge\tau_x\},\qquad
 b_z=\mathbf1_A(z)p_z w_z m_z^2 G_{xz}.
$$
是否在 $A$ 只看截至 $\tau_x$ 的记录。对每个 $u\in A$ 都有
$$
     p_u(G^p(p f))_u=m_u(p)\ge\theta m_u .
$$
因此在 $b$ 的支撑上，由 $G^p\le G$ 和 (2) 得
$$
      (G^p b)_u\le E m_xm_u
                 \le (E m_x/\theta)(G^p(p f))_u .
$$
应用[二点势的极大值估计 (2)](../../embedding/transfer.md#二点势的极大值估计)，在同一张剩余图逐个历史得到
$$
      (G^p b)_y\le (4E m_x/\theta)(G^p(p f))_y .                      \tag{3}
$$
这一步允许 $y\notin A$，也不要求 $m_y(p)$ 与原始的 $m_y$ 可比。乘以 $m_x/(G^p(p f))_y$，取期望，在未达事件置零，正好得到
$$
 \sum_z w_zm_z^2G_{xz}B_{xz}\le 4 E m_x^2/\theta .
$$
注意先用 $\tau_z\ge\tau_x$ 才有阈值下界。若在换终点时将这个条件也去掉，(3) 的论证便失效。

由[两种标记的二访](stop.md#二访只须在较早的停时估计)及 $M(x,z)\le4m_xm_zG_{xz}$，
$$
 \begin{aligned}
 \sum_{x,z}w_xw_z R[X_xX_z]M(x,z)
 &\le 8\sum_{x\in D} w_xm_x^2\sum_z w_zm_z^2G_{xz}B_{xz}\\
 &\le 32 E/\theta .
 \end{aligned}
$$
代入[停时不等式 (1)](stop.md#结论)，即得定理。这里控制的是极小权下的二访和，未要求每个单独的 $B_{xz}$ 受 $G_{xz}$ 控制。

## 三维临界自由盒的后果

令 $f=\mathbf1_{Q_R}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，用 $H_{\Lambda,R}$ 表示在更大自由盒 $\Lambda$ 中的上述质量。全空间自由态的核写成 $G(x)$，置 $X_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$。在 $\beta_\chi\le\beta\le\beta_m$ 用[两尺度估计](../../infrared/scale.md)及其[温区扩展](../../infrared/sharpness/extension.md)。固定 $R\ge2$，在 (1) 取 $w=\mathbf1_{Q_{\lfloor R/2\rfloor}}$，先送 $\Lambda$ 至全空间。标记区 $m_x\asymp X_R$，$V\asymp R^3 X_R$，双和至多 $C R^3 X_R^4 B_R$，故
$$
 \liminf_{\Lambda\uparrow\mathbb Z^3}\frac{H_{\Lambda,R}}{V_{\Lambda,R}^2}
       \ge c'\frac{X_R^2}{R^3 B_R} .
$$
此式无需先构造无限体积的混合开迹。若有一列半径满足平方泡图上界，沿该列即有统一正混合命中率。要用它排除四阶 Wick 分解，只需证明在所选列上归一负累积量趋零会迫使该命中率趋零，无须线性代价。
