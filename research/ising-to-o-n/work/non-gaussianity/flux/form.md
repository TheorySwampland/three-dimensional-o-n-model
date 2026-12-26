# 同时保留隐藏轴的割边计数与裸路的过割次数

**研究推导，待复核。** 在[混合割的逐份计数公式](stein.md)中，直接用完整割的裸路能精确消去内部实场项，逐表界却要付割边数的指数。下面让这条路本身也计入记录。多出的项恰是计数方向的差分，其中二次项只用实梯度和离散梯度，空间误差来自外端。所得形式兼容[把水平边移入割](../nullcone/hop.md)的记录，还需要用实测的差分权控制它。

## 给每份记录一个变量

记号用[有限区域和记录](stein.md#有限区域和记录)。$y$ 为可见坐标的高斯记录，$Z$ 为未见的一轴，$h$ 为外邻送入的可见场。以下 $q=\mathbf1$，变换时仍给每点任意正的平方半径。割边按 $i$ 编号，引入形式变量 $z_i$。置
$$
     K(z)=J+\sum_{\alpha}(z^{d_\alpha}-1)G_\alpha ,
        \qquad d_\alpha\in\mathbb N^E\setminus\{0\}.
$$
这些 $G_\alpha$ 是对称非负项矩阵，有以下各项。

* 每条割边 $i=uv$ 取 $d_\alpha=\delta_i$，$(G_\alpha)_{uv}=(G_\alpha)_{vu}=J_{uv}$，其它为零。
* 可再按[记录的位置](../nullcone/hop.md#记录的位置)选取左半层相邻的两点 $u,v$，设所接两条割边为 $i,j$。取 $d_\alpha=\delta_i+\delta_j$，$G_\alpha$ 是这条边的已移动耦合矩阵，非对角元为 $s\beta$。单点自环取 $i=j$ 和唯一对角元 $2s\beta$。允许不移动。所有水平边移去的耦合不超过原值。

用 $P(z)=\sum_k z^k P_k$ 记加标签后的[混合密度 (1)](stein.md#有限区域和记录)。精确说，$P(z)$ 取消原式的割边计数因子，把指数中的 $Z^{\mathsf T}J^0 Z/2$ 换成 $Z^{\mathsf T}K(z)Z/2$，其余不变，包括外界给定的 $\prod_i Z_i^{r_i}$ 和可见块的 $\tfrac12 V^{\mathsf T}(J^0-D)V$。$z=1$ 意为全部取一。于是 $P_k$ 是实际记录密度，底为 $dy$ 乘计数测度，略去共同常数。所有 $P_k\ge0$，包括可能为零的项。

以 $\mathcal L(z)=R(z)/2$ 表从 $J$ 换成 $K(z)$ 的半份裸路，乘密度意味着在半径上卷积，在 $z$ 上作通常乘法。其 Laplace 变换为
$$
               M=(2S-K(z))^{-1}.
$$
即一般步都按 $K(z)$ 计数。自环减去的对角项按负的点时间势读。具体将
$K(z)=K(0)+\sum_\alpha z^{d_\alpha}G_\alpha$
代入，$K(0)$ 的非对角元非负，对角元非正。以移到对角的势作每次停留的指数衰减，其余步按非负权展开。因此 $\mathcal L(z)$ 的各系数仍为非负测度。

## 两次散度

方向记号 $[a,b]=a^{\mathsf T}\mathcal J b$，包括对相同的顶点指标求和。用 $U=\nabla_h$ 表在 $P$ 上插入一枚可见腿的微分，以下 $U$ 只作用于 $P$，不微分显式的 $h$。省略 $\mathcal L$ 与其后密度的卷积号。令
$$
 \begin{aligned}
     A &= (I+W^{\mathsf T}\mathcal L W)\otimes\mathcal J\, P ,
              & v &=\mathcal J W^{\mathsf T}\mathcal L h\, P,\\
     E_\alpha&=\mathcal J W^{\mathsf T}\mathcal L G_\alpha U P,
              & c_\alpha &=-[G_\alpha U,\mathcal L h]P ,\\
     D_{\alpha\lambda}&=[G_\alpha U,\mathcal L G_\lambda U]P .
 \end{aligned}
$$
$\mathcal L$ 作用于顶点，$\mathcal J$ 作用于可见颜色。$A$ 是反对称实矩阵，$D_{\alpha\lambda}=-D_{\lambda\alpha}$。有
$$
   \boxed{\begin{aligned}
    P\mathcal J y&=-\operatorname{div}_y A +v
                       -\sum_\alpha(z^{d_\alpha}-1) E_\alpha ,\\
    \operatorname{div}_y E_\alpha&= c_\alpha
                       +\sum_\lambda(z^{d_\lambda}-1)D_{\alpha\lambda}.
   \end{aligned}}                                                    \tag{1}
$$

作 $q$ 的 Laplace 变换，令
$$
      C=(2S-J^0+D)^{-1},\qquad
         m=C(h+Wy),\qquad r_*=y-W^{\mathsf T}m .
$$
这里对角矩阵 $D$ 沿用[割边定义](stein.md#有限区域和记录)，与带两个下标的 $D_{\alpha\lambda}$ 不同。变换以后
$$
          \nabla_y\widehat P=-r_*\widehat P,\qquad
                         U\widehat P=m\widehat P .
$$
在 $D_{\alpha\lambda}$ 的两个 $U$ 上直接代入两枚 $m$ 即可，微分 $m$ 多出的协方差因颜色反对称而消失。令 $G=K(z)-J$，有
$$
     M^{-1}=C^{-1}-WW^{\mathsf T}-G,\qquad
                M W r_* =m+M Gm-M h .
$$
这是因为 $Wy=C^{-1}m-h$。因此
$(I+W^{\mathsf T}M W)r_*=y+W^{\mathsf T}M Gm-W^{\mathsf T}M h$，
得 (1) 第一行。对第二行，微分 $m$ 的迹仍因颜色反对称为零，余项除以 $\widehat P$ 是
$$
         -[M W r_*,G_\alpha m]
          =[G_\alpha m,M Gm]-[G_\alpha m,M h] .
$$
用了 $[m,G_\alpha m]=0$。这就证得所需公式，先在 $z$ 的实邻域变换并反变换，再逐个取系数。有限图下对固定紧集的解析性可由带标签的实际路及球面积分同时得到。

## 实梯度和离散梯度

用 $A_k,v_k,E_{k,\alpha},D_{k,\alpha\lambda},c_{k,\alpha}$ 记各自的 $z^k$ 系数。$\sum\!\int$ 表对全部 $k$ 求和并对 $y$ 积分。对复函数 $u_k(y)$ 置
$$
 \Delta_\alpha u_k=u_{k+d_\alpha}-u_k,\qquad
          \omega_k=\operatorname{Im}(\bar u_k\nabla u_k),\qquad
          \omega_{k,\alpha}=\operatorname{Im}(\bar u_k u_{k+d_\alpha}).
$$
取有限计数支撑、光滑紧支 $u$，则
$$
 \boxed{\begin{aligned}
  \sum\!\!\int P_k\mathcal J y\cdot\omega_k
  =\sum\!\!\int\Bigg[&
        A_k:\partial\omega_k+v_k\cdot\omega_k
              +\sum_\alpha c_{k,\alpha}\,\omega_{k,\alpha} \\
       &-\sum_\alpha E_{k,\alpha}\cdot
              \operatorname{Im}
               \big(\overline{\Delta_\alpha u_k}
                         (\nabla u_{k+d_\alpha}+\nabla u_k)\big)\\
       &+\tfrac12\sum_{\alpha,\lambda}D_{k,\alpha\lambda}
         \operatorname{Im}\left[
              \overline{(u_{k+d_\lambda}-u_{k+d_\alpha})}\,
                       (u_{k+d_\alpha+d_\lambda}-u_k)\right]\Bigg] .
 \end{aligned}}                                                      \tag{2}
$$
$\partial\omega$ 的 $ij$ 元为 $\partial_j\omega_i$，故第一项只留两根一阶实梯度。确实，对 (1) 第一行用求和分部，乘 $z^{d_\alpha}-1$ 在测试中恰对应 $\Delta_\alpha$。再用
$$
     \Delta_\alpha\omega_k
       =\nabla\omega_{k,\alpha}
         +\operatorname{Im}\big(\overline{\Delta_\alpha u_k}
                                (\nabla u_{k+d_\alpha}+\nabla u_k)\big).
$$
第一项用 (1) 第二行。对 $D$ 消去对称部分，
$\Delta_\lambda\omega_{k,\alpha}-\Delta_\alpha\omega_{k,\lambda}$
正好是末行的虚部。所得 (2) 在可由截断传递时同样成立。

## 真实系数而非大配分比

令
$$
                T_{k,ij}=[z^k]\,\mathcal L_{ij}(z)*P(z).
$$
这恰是插入 $Z_i Z_j$ 并只留两枚新增腿相接的系数。确实对未见的 $Z$ 轴作高斯配对，新增两腿相接时给 $M_{ij}$，余下标签照旧。在反变换以前已经给每一步割边和移入记录的水平边副本计数，故这条路也消耗 $k$。在原图也可先给定可见坐标，对隐轴按幂级数和符号求和。带上实际路的解释则用[时间切口](../twoplane/tilt.md#负二次势和两条路)。遇到自环分解时，把未移入记录的负对角项留作负平方势，保留正系数。特别有
$$
       0\le T_{k,ij}\le [z^k]\,P(z;Z_i Z_j),\qquad
                   \sum_k T_{k,ij}\le\sum_k P_k .                   \tag{3}
$$
第一式中右端指加了两枚 $Z$ 腿的未归一密度，含它们分别接到旧腿的情形。第二式先置 $z=1$ 再用[真实平均 (4)](stein.md#两种真空平均)。若在 $T_{k,ij}$ 的卷积中用 $U P$ 或 $U U P$ 代替 $P$，各可见坐标插入的绝对值仍由 $T_{k,ij}$ 支配，因为扣路后可见坐标模至多为一，未见轴对固定可见表的符号积分非负。因此 (2) 的每项都有直接的费用，$A$ 的恒等部分只读 $P_k$，其余逐项只需 $T_{k,ij}$ 和原式中的确定系数。

需注意 $P_k=0$ 时 $T_{k,ij}$ **不必为零**。例如两半各自连通且无外腿时，实测记录的 $\sum_i k_i$ 为偶数。若两根位于不同半图，$T_{k,ij}$ 却只出现在奇数记录。因而 (2) 要在所有计数上先给定 $u$，不在 $P_k=0$ 的格点除以它。对荷态式，左侧只用实测值，右侧可自行延拓再估计。若直接在奇数记录上补零，计数差不再受[相邻移位的能量](../nullcone/hop.md#两种梯度的积分)控制。
