# 微观聚集余下的 Coulomb 能

**研究推导，待复核。** 加强[任意位置点阵的上界](offset-array.md)。仍取 $t_N\to t$、相隔固定正物理距离的有界整数点、$k=O(L^2)$、$\sum b_i=0$、$f_L=L^{-2}\sum_i b_i\delta_{x_i/L}\rightharpoonup f$，缩小后支在固定紧集。$\Xi_q$ 以[逐点乘子和真空分母](../current/array.md#条件与结论)定标。无需面积增长。令 $C=c_e^2=e^2/(4\pi^2)$。使用 $\mathbb R^3$ 的 $K(x)=1/(4\pi|x|)$，$\|z\|_{\dot H^{-1}}^2=\|\nabla K*z\|_2^2$。若 $f\notin\dot H^{-1}$，原上界已给总质量超体积衰减。以下设 $f\in\dot H^{-1}$。

## 结论

任取紧支、光滑、非负、径向、积分一的核 $\xi$ 和固定物理长度 $r_0>0$，记 $B_L=\xi_{r_0/L}$，$\xi_a=a^{-3}\xi(\cdot/a)$。置
$$
        E_L=\|B_L*(f_L-f)\|_{\dot H^{-1}}^2,\qquad
                       E_*=\liminf E_L .
$$
对任意强缓增分布闭集 $\mathcal C$ 及任意实光滑紧支 $F$，
$$
 \boxed{\begin{aligned}
  \limsup L^{-3}\log\Xi_q[Y\in\mathcal C]
      &\le -\inf_{v\in\mathcal C,\ \operatorname{div}v=f}
                   \int A(t,v)-\frac{E_*}{2C},\\
  \limsup L^{-3}\log\Xi_q[e^{L^3Y(F)}]
      &\le \sup_{\operatorname{div}v=f}
                    \left\{\langle F,v\rangle-\int A(t,v)\right\}
                              -\frac{E_*}{2C}.
 \end{aligned}}                                                     \tag{1}
$$
均只在 $L^2$ 上取极值。若 $E_L\to\infty$，第二式还给
$$
         \limsup (L^3 E_L)^{-1}\log\Xi_q[e^{L^3Y(F)}]
                                            \le-1/(2C).
                                                                    \tag{2}
$$
原先格距与长波的任意联合列和先去格距的读法均可。特别[位置变分极限](concentration.md#位置的变分极限)的任何有限费率恢复列，必须有 $B_L*f_L\to f$ **强** $\dot H^{-1}$ 收敛。结论只给出必要性，不由此直接推出充分性。

## 选一份梯度

用宏观坐标，记 $\Delta_L=f_L-f$。先写
$$
          Z_L=\nabla K* B_L *\Delta_L,\qquad
          \Phi_L=\chi(K*B_L*B_L*\Delta_L).
$$
$\chi$ 为光滑紧支函数，$0\le\chi\le1$，在全部支撑的固定扩大中等于一。$\|Z_L\|_2^2=E_L$。有
$$
 \langle f_L,\Phi_L\rangle
     =E_L+\langle\nabla K*B_L*f,Z_L\rangle
     =E_L+o(1+E_L).                                                \tag{3}
$$
确实 $B_L$ 偶，且 $\chi=1$ 于点表。第二项在 $E_L\to\infty$ 时为 $O(\sqrt{E_L})$。在 $E_L$ 有界的子列上，$Z_L$ 分布趋零故在 $L^2$ 弱趋零，而 $\nabla K*B_L*f$ 在 $L^2$ 强收敛。此证也说明有限 $E_*$ 的值不受核和半径选择影响。具体地，两种核下的 $\|B_L*f_L\|_{\dot H^{-1}}^2$ 之差为 $O(k/L^3)$。各点间距大于固定的物理半径时，径向核不改 Newton 位势。近邻对和自身至多 $O(k)$ 个，逐对差为 $O(L/L^4)$。再用 (3) 处理混合项即可。

记 $u_L$ 为 $\nabla\Phi_L(x/L)$ 的真实细格线平均表，梯度在缩放前计算。则
$$
 \begin{aligned}
   L^{-3}\|u_L\|_{2,\epsilon}^2&\le E_L+o(1+E_L),\\
   L^{-3}\sum_B P^3\sup_B|u_L|&=o_P(1),\\
   \sum_p \sup_{|x-x_p|<r_1}|u_L(x)|^2&\le C_{r_1}L^3(1+E_L).
 \end{aligned}                                                      \tag{4}
$$
中式对任意固定物理宽度 $P>0$ 的立方铺分成立，$o_P(1)$ 表固定 $P$ 后随 $N,L$ 消失，末式 $r_1$ 任意固定。上确界可含边线平均用到的端点。

为证 (4)，$\nabla\Phi_L=\chi(B_L*Z_L)+o(1)$，误差支在固定紧集且一致趋零。确实 $\nabla\chi$ 的支撑离点表及 $f$ 有固定距离，可用核的光滑性及弱收敛。对 $B_L*Z_L$ 的取样和线平均先用 Jensen，再对每个方向分别求和。核在物理单位光滑且尺度固定，网格 $\epsilon$ 的 Riemann 和为 $1+O(\epsilon/r_0)$，对平移一致。得第一式。其次 $Z_L\to0$ 在每个紧集的 $L^1$ 成立，因为 $\nabla K$ 局部可积，在稍大盒中用连续函数一致于卷积测度的总变差作 $L^1$ 逼近。每个 $P$ 盒上的后一次卷积上界为 $C_{r_0}L^3$ 乘 $Z_L$ 在相应宏观小盒略扩后的绝对积分，用有界重叠即得第二式。平方后同理用 $\|Z_L\|_2^2$ 和点距正下界，得第三式。

## 少数大读数和多数小读数

对固定 $H\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 及实数 $\beta$，写 $H_L$ 为高度 $N$ 的真实线平均，取 $U=H_L-\beta u_L$。下面证明
$$
 \limsup
  \frac{L^{-3}\log \Xi_q[e^{J_N(U)}]
              -\int G(t,H)-C\beta^2 E_L/2}{1+E_L}
                                \le0 .                             \tag{5}
$$
若不分两种读数，直接对整张表作高斯比较会在普通区域损失真实的 $G$。

先列出[任意相位的分壳证明](offset-array.md#随机平移一张棋盘)的局部版本。$0<r\le r_1$ 充分小且固定，$U^0$ 支在全部点的半径 $r$ 邻域内，写 $M_p$ 为该点附近 $|U^0|$ 的上界。则
$$
   \log\Xi_q[e^{J_N(U^0)}]
       \le C_1 k\log(2+k)+C_1 r\sum_p M_p^2 .                      \tag{6}
$$
常数 $C_1$ 不随 $r$ 改变。事实上只取从 $r$ 向下的二进壳，半径 $s$ 一片的平方范数用 $C' s^3\sum_p M_p^2$。Hölder 权仍为 $c_1s$，最内给 $c_1\epsilon$，余权给无源质量。固定粗棋盘宽度 $\rho$ 不随 $s,r$ 变，$s\log(1/s)$ 可和；最后那个最内余球的代价也被 (6) 吸收。对 $U$ 取近项，外部为 $U^1$，先用 Hölder 指数 $1+\alpha$ 在外部，$p'=(1+\alpha)/\alpha$ 在近项。由 (4)、(6)，近项对 $L^{-3}$ 归一对数的贡献至多 $C'_{\beta,H}p'r(1+E_L)+o(1)$。

对外部选固定大胞宽 $P$，另取小胞宽 $\rho'<r/10$，可使二者及 $d$ 有需要的共同整数倍关系。选大网和小网对齐并使小壁距的倒数和为 $O_r(k\log(2+k))$，如[任意位置的上界](offset-array.md#任意位置的上界)。在大胞棋盘上把下列胞单列为一类。

1. 碰到半径 $r$ 内的点区，或含荷的胞。
2. 满足 $\sup_B |u_L|>\delta$ 的胞，其中 $\delta>0$ 固定。

由 (4) 和 $k=O(L^2)$，这类大胞的总体积是 $o_{r,P,\delta}(L^3)$。其它大胞上测试逐分量至多相差 $|\beta|\delta$ 就是 $H_L$。按[大胞恒源上界](../current/array.md#大胞上的恒源代价)的 Lipschitz 估计，其对 $L^{-3}$ 归一后、未取 Hölder 次根时的贡献至多
$$
          \int G(t,(1+\alpha)H)+O_{\alpha,\beta,H}(\delta)
                         +o_{P\to\infty}(1)+o_{N,L}(1).
$$
测试全支撑留在固定的放大盒内，补回少数胞用 $G\ge0$。

对单列的大胞，在其反射复制内再作小胞棋盘。每个带荷小胞因直径小于 $r$ 而无源，合计对数损失至多 $O_r(k\log(2+k))$。其余各小胞直接用[真空 Maxwell 上界](../lattice/maxwell.md#定理二分出-coulomb-自能)，得到这类大胞上的
$$
             C(1+\alpha)^2\|U^1\|_{2,\epsilon;\,\mathrm{单列}}^2/2 .
$$
这里必须保持系数。在两次棋盘的公共面上都把源平分，二形式在所在镜面上取向不变，故反射后正好合回，开复制数次根后每个胞内面权为一，公共面权仍为一半。参见[公共面的平方和](intensity.md#通过点荷时的锐上界)。大胞间的受限范数用同一半权约定。由单列胞的总体积及 (4)，
$$
        L^{-3}\|U^1\|_{2,\epsilon;\,\mathrm{单列}}^2
                          \le \beta^2 E_L+o(1+E_L).
$$
这是先忽略缺失区域用非负的平方和，再把 $H_L$ 的自身项及交叉项按小体积和 Cauchy 支付。

总计时取 Hölder 次根。先固定 $r,\alpha,\delta,P$ 送周期及 $N,L$，再令 $P\to\infty$、$\delta\downarrow0$、$r\downarrow0$，最后 $\alpha\downarrow0$。由 $G$ 连续有 (5)。整个实源上界可先按[质量序](../current/unique.md#真实磁通倾斜的质量序)提到稍大的层唯一质量后作棋盘。故也适用于原周期选择。

## 代回 Ward

有 $J_N(u_L)=-L^3\langle f_L,\Phi_L\rangle$。取 $\beta=1/C$，(3)、(5) 给
$$
   L^{-3}\log\Xi_q[e^{J_N(H_L)}]
              \le\int G(t,H)-E_L/(2C)+o(1+E_L)
$$
按上极限理解。若 $E_L$ 发散即得 (2)。在有界子列，取 $H=F+\nabla\psi$，再代入固定梯度的 Ward，得到上界
$$
           \int G(t,F+\nabla\psi)+\langle f,\psi\rangle-E_* /(2C).
$$
按[梯度商对偶](../current/transport.md#两边合并)优化，所需有限费率解由紧支 $f\in\dot H^{-1}$ 给出，见[位置变分极限](concentration.md#位置的变分极限)。这给 (1) 第二式。取普通固定测试作局部指数上界，散度不合的点用 Ward 排除，按[闭集证明](../current/array.md#闭集上界)用指数紧性和有限覆盖即可。若 $E_*=\infty$ 直接取 $H=0$。

固定 $L$ 先去格距只用光滑紧支的 $\Phi_L$ 和 $H$。亦可在 (1)–(2) 左边的各固定窗估计中逐 $L$ 取足够细的对角层，固定 $L$ 的 $E_L$ 与卷积测试对位置连续，故上述结论保留。最后，若费用收敛到有限的最佳值而 $E_L$ 不趋于零，沿 $E_L$ 有正下界的子列用 (1) 于 $F=0$ 即矛盾。
