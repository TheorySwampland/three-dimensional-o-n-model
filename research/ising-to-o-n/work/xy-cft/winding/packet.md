# 一枚有号窗的弥散系数与高斯余项

**原格定理，研究推导待复核。** 沿用[真方差磁窗](cumulant.md)的记号。三维最近邻 $\beta_\chi$ 全格零场自由 XY，不要求 W、H 或标度律。将每张有号表展开成带中心和长度的窗，每一枚的普通指数矩可用非负表控制。未要求整个有号表同样有指数矩。

## 系数

各色分别展开。取平滑实偶二进分割 $\theta_k$，支在 $|\xi|\asymp 1/k$，$k$ 取 $1,2,4,\ldots$。$k>1$ 时令 $\theta_k(\xi)=\theta(k\xi)$，支撑紧含于 $(-\pi/k,\pi/k)^3$，例如取两个原点附近光滑截断的差，$k=1$ 补到全环面。取同类环带截断 $\chi_k$ 在 $\theta_k$ 的支撑上为一。定义
$$
 \widehat w_{k,b}(\xi)=\frac{k^{3/2}}{\sqrt{X_k}}
                   e^{-\mathrm i k b\cdot \xi}\chi_k(\xi),\qquad
 b\in\mathbb Z^3 .
$$
Fourier 变换用负号，积分用归一 Haar。每枚窗有
$$
 |w_{k,b}(x)|\le C_N(k^3a_k)^{-1}(1+|x-kb|/k)^{-N},
 \qquad E e^{tY(w_{k,b})}\le e^{Ct^2}.                            \tag{1}
$$
第一式由分部积分。第二式用非负核 $G$ 和 [Wick 上界](../../os/cluster.md)。事实上在边长 $k$ 的方块中 $\sum_{x,y}G(x-y)\lesssim k^3 X_k$，逐块三角不等式及第一式给 $\||w_{k,b}|\|_A\le C$。同理将这枚窗只留在 $|x-kb|\ge d\ge k$ 时，真实范数至多 $C_N(k/d)^N$。

令
$$
   c_{k,b}(f)=\sqrt{X_k}\,k^{3/2}
           \int e^{\mathrm i k b\cdot \xi}\theta_k(\xi)\widehat f(\xi)\,d\xi .
$$
则
$$
 f=\sum_{k,b} c_{k,b}(f)w_{k,b},\qquad
 \sum_{k,b}|c_{k,b}(f)|^2\asymp\|f\|_A^2,\qquad
 \left\|\sum_{k,b} d_{k,b}w_{k,b}\right\|_A\le C\|d\|_2 .           \tag{2}
$$
在 $(-\pi/k,\pi/k)^3$ 用 $k^{3/2}e^{-\mathrm i kb\cdot\xi}$ 正交展开 $\theta_k\widehat f$，再乘 $\chi_k$ 即得。最后一式允许**任意**系数 $d$，因频带重叠次数有界且[原格二点谱](face.md#频率估计)在对应带上可比于 $X_k$。

## 弥散余项

设 $f_1=\sum d_{k,b}w_{k,b}$，$\|d\|_2\le1$，其余有号窗 $\|f_i\|_A\le1$。对于每个固定 $n\ge3$ 有 $\eta_n>0$ 使
$$
       \boxed{\quad
         |\kappa(Y(f_1),\ldots,Y(f_n))|
                            \le C_n\|d\|_\infty^{\eta_n} .
                   \quad}                                          \tag{3}
$$
只需**一枚**窗的系数弥散。特别地，若最大系数趋零，方差收敛，则这一枚窗趋于相应的高斯律。与其它窗的关系还需保留二阶协方差。

对其余窗用 (2) 展开，记各长度的合成表为 $u_{i,k}$，相应系数行的普通二阶范数为 $D_{i,k}$，有 $\sum_k D_{i,k}^2\le C$。在[累积量 (2)](cumulant.md#结论)中先去掉有某个 $k_i/l$ 不在 $[1/M,M]$ 的项，费用至多 $C_n M^{-\lambda/2}$，用每腿一半指数保留对数卷积。对剩余档，用该文 (5) 和 (4) 按最近邻档求和，得
$$
 |U_{n,l}(u_{1,k_1},\ldots,u_{n,k_n})|
   \le C_n M^n\sum_{Q\in\mathcal Q_l}
                \prod_i\sqrt{X_{k_i}}\|u_{i,k_i}\mathbf1_{Q^*}\|_2 .
$$
这里 $X_{s_i}/X_{k_i}\lesssim M^2$。对首腿由 (1) 的快速衰减及格中心求和，
$$
 \sqrt{X_k}\|u_{1,k}\mathbf1_{Q^*}\|_2
                    \le C_n (l/k)^{3/2}\|d\|_\infty .
$$
其余腿中取两腿对 $Q$ 用 Cauchy，再用 (2) 的单带上界。固定各 $k_i/l$ 后，对 $l$ 仍用这两腿的 $D_{i,k_i}$ 作 Cauchy，余者取上确界。故所留部分至多
$C_n M^{n+3/2}(1+\log M)^n\|d\|_\infty$。取 $M$ 为 $\|d\|_\infty^{-1}$ 的小固定正幂即得 (3)。由矩与累积量关系得到高斯矩，二阶紧性、全阶一致矩界及高斯律矩确定性给出分布收敛。

## 一枚窗与远处真方差单位球

给定 $w=w_{k,b}$，$n\ge2$，其余有号窗仍在真方差单位球中。如果其中有一枚窗的支撑距 $kb$ 至少 $D\ge k$，则
$$
 \left|\kappa(Y(w),Y(f_2),\ldots,Y(f_n))\right|
                   \le C_n(k/D)^{\epsilon_n},\qquad\epsilon_n>0 .   \tag{4}
$$
当 $n\ge3$，在直径 $l\ge c_nD$ 用[累积量 (2)](cumulant.md#结论)的首腿频带，取出一半指数得正幂。对较小直径，首窗只能用到距中心至少 $D/2$ 的部分。替换成这部分后，用 (1) 末句及累积量的求和上界。上述截断核求和界对直径的任意子集成立，所以替换只在小直径中做即可。

当 $n=2$，令 $G_l$ 为相同的直径分档。由[单腿格差 (3)](slot.md#只移动一枚标签)与光滑截断，对频带 $|\xi|\asymp 1/h$，
$$
        |\widehat G_l(\xi)|\le C_m X_l \min(1,(h/l)^m) .
$$
故 $\sum_{l>h}|\widehat G_l|\le C X_h$，用 $m>2$ 和滑动红外。较小档直接用 $\sum_{l\le h}\|G_l\|_1\le C X_h$。因此任取直径子集仍给真方差单位中的有界双线性型。$l\ge cD$ 的和在首窗支撑带上除以 $X_k$ 后至多 $C_m(k/D)^{m-2}$，较小档同上使用首窗的空间尾部。得到 (4)。

特别地，若另一枚也是 (1) 的窗，两枚中心距离 $D$ 且两长度均 $o(D)$，则含两枚窗的任一固定阶联合累积量趋零，其它窗只须真实方差一致有界。先把第二窗截在其中心的 $D/3$ 邻域，所损失的真实范数趋零，再用 (4) 即可。

## 一枚窗与普通磁测试

取 $R\to\infty$，$k=o(R)$，$\varphi$ 为固定光滑紧支二分量窗，令
$$
          \varphi_R(x)=(R^3a_R)^{-1}\varphi(x/R).
$$
则 (4) 的趋零结论在 $f_2=\varphi_R$ 时也成立，**没有位置分离要求**。事实上，由分部差分
$|\widehat\varphi_R(\xi)|\le C_N a_R^{-1}(1+R|\xi|)^{-N}$。
在 $h$ 频带上其真方差范数至多 $C_N(a_h/a_R)(1+R/h)^{-N}$，为 $h/R$ 的对数几何尾。$h\ge R$ 用滑动红外，$h\le R$ 用 $X_h\le X_R$。于是可只保留 $h\asymp R$ 的有限组频带。二阶由 Fourier 支撑不交，较高阶由[跨档几何衰减](cumulant.md#结论)得到结论。$R$ 取任意实数，$a_R$ 仍按整数部分计算。
