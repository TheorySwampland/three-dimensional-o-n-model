# 薄带上的全部线性预测与稀薄时间势

**研究推导，待复核。** 在[镜像窗](../onset/gap.md)中，可以用法向层数任意增长、相对厚度趋零的整条带，且优化时不限制系数符号或大小。这样把一层上的无限剂量改为每点都趋零的确定剂量。以下不用真面上实际时间的下尾界。

## 结论

沿用三维最近邻零场单位球面，固定整数 $N\ge3$，偶周期磁化率端点 $\beta_*$，取该温度的偶周期热力学极限态。设 $V(i,j)=2\langle s_i^1 s_j^1\rangle$，$g_R=V(0,Re_1)$。令 $f$ 为[镜像窗](../onset/gap.md#结论)中的格点概率**再除以** $\sqrt{g_R}$，$h=f+\theta f$，$m=R/4$ 为到真面 $P$ 的距离。写 $B_R=V(f,\theta f)$，$L_R(D)$ 为用 $D$ 中所有单点坐标线性预测 $\sqrt2\sum_i f_i s_i^1$ 的方差，可用有限支预测的上确界。$D$ 为整条带时，$\theta$ 保持集合，不要求 $f$ 和 $\theta f$ 的最佳系数相同。

假设 W，沿[宽二荷纪录](../tensor/apply.md#结论)的共同子列，$3/2<\rho<2$，取 $d=d_R\ge0$ 为整数且 $d/R\to0$。令 $D_d=\{|i_1|\le d\}$。有
$$
   \boxed{\quad
      L_R(D_d)-L_R(P)\longrightarrow0,\qquad
      L_R(P)\longrightarrow\mathcal L,\qquad B_R\longrightarrow\mathcal B .
     \quad}                                                        \tag{1}
$$
右边按[逐频投影 (4)](../onset/gap.md#硬命中至少收回线性预测)。同样 $h$ 在带上的最佳预测方差趋于 $4\mathcal L$，由下界取真面、上界用三角即得。若 $G$ 具有多种质量，则 $\mathcal L<\mathcal B$。

进一步取任意 $d\to\infty$。先在充分大偶周期图上令
$$
   S=D_d\cap Q_{\lfloor MR\rfloor},\qquad T=A/d,\qquad
   V_T^S(i,j)=\int e^{-T\sum_{x\in S}T_x^\gamma}\,d\mu_{ij}(\gamma)
$$
为未改真空的普通桥核，$A,M\ge2$，$T_x^\gamma$ 是访问点的实际时间。$V$ 在有限图上取相应协方差。记 $P_S$ 为位置坐标的正交投影。则
$$
 \boxed{\quad
 \liminf_R\liminf_{\rm vol}
   \Big[(V^{-1}+T P_S)^{-1}(h,h)-V_T^S(h,h)\Big]
      \ge 2(\mathcal B-\mathcal L)-C(e^{-cA}+1/M).
 \quad}                                                           \tag{2}
$$
$C,c>0$ 不随 $A,M$ 变。因而在这类宽纪录上，排除多质量只需将 (2) 左侧用随 $A,M$ 一起增大而趋零的量上控。允许只选一份 $d_R$。例如可取 $d_R=\lfloor R/\log R\rfloor$。所需的是与衰减桥同真空的比较。

## 单一切频的带宽估计

用[格点条件一维谱](../../infrared/sharpness/extension.md#条件一维谱)。固定几乎处处的切频，法向协方差序列为
$$
                   C_n=\int_{[0,1]} r^{|n|}\,d\lambda(r)
$$
的有限正混合，$0^0=1$。记 $L_d^{(k)}$ 为距离 $m$ 的单层在第 $-d,\ldots,d$ 层上的逐频预测方差。若 $2d\le m$，则
$$
 \frac{C_m}{\sqrt{C_0}}\le\sqrt{L_d^{(k)}}
      \le \frac{C_m}{\sqrt{C_{2d}}}
                       +\sqrt{2(C_{2m-2d}-C_{2m})}.                \tag{3}
$$
分母为零时相应商取零。此估计只用有限个层的标量协方差。

给出复系数 $a_j$，$-d\le j\le d$，置 $u=\sum a_j U_j$，$b=\sum a_j$，其中 $\langle U_i,U_j\rangle_r=r^{|i-j|}$，第二位置线性。存在向量 $E$ 使 $\langle E,U_j\rangle_r=1$ 且
$$
      \|E\|_r^2=1+2d(1-r)/(1+r).
$$
确实对 $r<1$，$U_{-d}$ 和 $(U_j-rU_{j-1})/\sqrt{1-r^2}$ 给出正交归一基，所求内积依次为一及 $\sqrt{(1-r)/(1+r)}$。$r=1$ 直接取 $U_0$。于是
$$
   r^{2d}\|E\|_r^2\le1,\qquad
   \|U_d-r^d E\|_r^2\le2(1-r^d)\le2(1-r^{2d}),
$$
第一式用 $(1+x)^{2d}\ge1+2dx$，取 $x=(1-r)/r$ 即得。记 $Q=\int\|u\|_r^2 d\lambda$，则 $|b|^2 C_{2d}\le Q$。另一方面，
$$
 \left|\sum_j a_j C_{m-j}-b C_m\right|
      =\left|\int r^{m-d}\langle U_d-r^d E,u\rangle_r\,d\lambda\right|
      \le\sqrt{2Q(C_{2m-2d}-C_{2m})}.
$$
对 $Q=1$ 取上确界即得 (3)。特别是即使允许所有系数随频率和带宽变化，也只出现同一个 $b$。

取定标切频 $k$，格点频率为 $k/R$，记 $C_n$ 采用这一频率。按[单频 (2)](frequency.md#格点的单频比)证明，将该处的 $X_R$ 改为 $R^3g_R$，有
$$
       C_{n_R}/(R^2 g_R)\longrightarrow A_a(k)
       \qquad (n_R/R\to a\ge0)
$$
于几乎所有非零 $k$，$A_a$ 是 $G$ 的面协方差乘子。事实上同一正反射谱上界给
$C_0/(R^2 g_R)\le C(1+|k|^{-1})$。在法向频率绝对值至多一时积分 $C(1+(p^2+|k|^2)^{-1})$，其余积分 $C|p|^{-l}$，$1<l<3-\rho$ 由[普通增长](../twoplane/regular.md)。故上述法向变换允许相位随 $n_R/R$ 收敛。由 (3)，归一后的上、下界平方都趋于 $A_{1/4}(k)^2/A_0(k)$。切向概率窗的离散 Fourier 变换有任意幂衰减，逐频预测方差至多 $C_0$。对任一有限支带内系数先用逐频上界再积分，真面下界用已知的投影收敛，证得 (1)。

## 真实带的衰减

对充分大偶周期图，先在 $M R$ 尺度的盒内看桥。$h$ 的两份跨面项上的路以及同侧两项中触及 $P$ 的路，在留盒时至少访问带内 $d$ 个不同格点。由[每个走过的点](../../continuity/noisy-path.md#每个走过的点)的条件时间估计，给定步列后，
$$
       \mathbb E\left[e^{-T\sum_{x\in S}T_x^\gamma}
                        \mid\text{步列}\right]
                \le(1-c\min(T,1))^d\le e^{-c A}
$$
于充分大的 $R$。这里实际时间等于削弱表的平方半径差。出盒部分按六张反射面和[同号预测](../../continuity/predict-ward.md#一任意共同的观测集)上控，先热力学再格距的上极限为 $O(1/M)$，见[整面远尾](../fock/clock.md#用固定权控制所有非负权)。这里 $h$ 的两部分都位于每张远面的同一侧。桥的全部质量有统一上极限。

同侧硬命中 $P$ 的质量在上述极限的下极限至少 $\mathcal L$，用[面上软势 (5)](../onset/gap.md#硬命中至少收回线性预测)即可，只需任一固定紧片的下界后扩张。因此
$$
  \liminf_R\liminf_{\rm vol}(V-V_T^S)(h,h)
       \ge 2\mathcal B+2\mathcal L-C(e^{-cA}+1/M).
$$
给定 $R,M$ 时有限集 $S$ 的硬线性预测方差收敛，因为无限图的有限 Gram 正定。软预测收益 $V-(V^{-1}+TP_S)^{-1}$ 不超过该硬预测方差，再用 (1) 对 $h$ 的上界便得 (2)。
