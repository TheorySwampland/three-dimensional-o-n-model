# 四次单轴测试迫使横向二次型的行列式越界

**研究推导，待复核。** 任意固定 $N\ge3$。三维最近邻铁磁球面模型取周期磁化率端点 $\beta_*$ 的态。在 W 的[牛顿平台](../plateau/selector.md)上用可积二荷纪录和共同子列。下文把[近乎不变的红蓝读数](channel.md)换成次数至多四的单轴多项式。给出一个只问横向零场图上**非严格不等式**的检验。

## 有限图问题

取 $m=N-1$ 分量铁磁图，零场，各点半径 $r_i\in(0,1]$ 任意确定，$Y,Z$ 是两个实轴。对任意实对称矩阵 $H$，记
$$
   \mathcal J(H)=
     \mathbb E\det
           \begin{pmatrix}
              Y^{\mathsf T}H Y&Y^{\mathsf T}H Z\\
              Y^{\mathsf T}H Z&Z^{\mathsf T}H Z
           \end{pmatrix}
                     -(\mathbb E Y^{\mathsf T}H Y)^2 .
$$
若能在上述端点对应的偶周期有限图和各个半径上证明
$$
                       \boxed{\quad\mathcal J(H)\le0,\quad}           \tag{1}
$$
则排除 W 的牛顿平台。这里没有证明一般的 (1)。事实上在原 $N$ 分量图上，W 必须给出一批 $H$ 依赖于一根真实坐标 $X$ 的测试，使对其余 $N-1$ 根坐标的 (1) 平均后仍有严格反号。三分量时所需横向图只剩 XY，写 $w=Y+\mathrm i Z$，则 (1) 等价于
$$
            \operatorname{Var}(w^* H w)\le
                                \mathbb E|w^{\mathsf T} H w|^2.       \tag{2}
$$
这是因为 $4\det$ 等于 $(w^* H w)^2-|w^{\mathsf T}H w|^2$。与[高通二次型](../../dimer-hit/highpass.md)的判据相比，右边也是真实自旋的矩。

## 两次共同旋转

回到原 $N$ 分量有限图，$X,Y,Z$ 为不同实轴，都用单位自旋，不带 $\sqrt2$。给定 $X$，剩余模型恰为上面的半径图，$r_i^2=1-X_i^2$，写 $C(X)=\mathbb E[ZZ^{\mathsf T}\mid X]$。对闭立方体上的光滑实函数 $h$ 写
$$
   H=\nabla^2 h,\qquad
   D_Y h=X\cdot\nabla h-Y^{\mathsf T} H Y,\qquad
   Lh=X\cdot\nabla h-\operatorname{tr}(C(X) H),\qquad
   \mathcal G(h)=\mathbb E(Y\cdot\nabla h)^2 .
$$
有恒等式
$$
  \boxed{\begin{aligned}
       \mathbb E h\,Lh&=\mathcal G(h),\\
       \|Lh\|_2^2&=\mathcal G(h)-\mathbb E\mathcal J_X(H),\\
       \|D_Y h\|_2^2&=\mathcal G(h)+3\mathbb E(Y^{\mathsf T} H Z)^2.
  \end{aligned}}                                                    \tag{3}
$$
其中 $\mathcal J_X$ 总在给定 $X$ 的模型内计算。用全图共同旋转 $R_Y=Y\cdot\partial_X-X\cdot\partial_Y$，$R_Z$ 同理，均为斜自伴。$D_Y h=-R_Y^2 h$ 且 $\mathbb E[D_Y h\mid X]=Lh$，即得首式及对应的双线性式。记 $B=Y^{\mathsf T} H Z$。因 $R_Y R_Z h=R_Z R_Y h=B$，$[R_Y,R_Z]R_Zh=-R_Y h$，
$$
  \mathbb E[D_Yh\,D_Z h]
     =-\mathbb E[(R_Y h)R_Y R_Z^2 h]
     =\mathbb E B^2+\mathcal G(h).
$$
给定 $X$ 后两项的协方差是 $\mathcal J_X(H)+\mathbb E[B^2\mid X]$，得中式。最后由 $Y,Z$ 转四十五度，
$\mathbb E(D_Y h-D_Z h)^2=4\mathbb E B^2$，即得末式。

若 (1) 成立，则所有只读 $X$ 的光滑函数 $f$ 都有
$$
                    \operatorname{Var} f\le\mathcal G(f).           \tag{4}
$$
事实上 $L$ 在光滑函数上的值域包含光滑中心化函数。解 $Lh=f-\mathbb E f$，则
$$
        (\operatorname{Var} f)^2\le\mathcal G(f)\mathcal G(h),
        \qquad
          \mathbb E\mathcal J_X(\nabla^2 h)
                         =\mathcal G(h)-\operatorname{Var} f .      \tag{5}
$$
这也给出一旦 (4) 失效时的反向见证。

**值域说明。** 如[闭球面上的散度算子](../elliptic/space.md#逼近常数)，把 $X$ 的边缘律抬到球面乘积。相对独立球面先验的密度为 $p_*(X)$，这是闭立方体上光滑严格正的函数。对 $i\ne j$，$C_{ij}/(r_i^2 r_j^2)$ 也光滑，由余图边展开时各点半径仅有偶次、这两点各至少有二次即得。对角有 $C_{ii}=r_i^2/(N-1)$。在球面乘积上定义梯度的二次型
$$
     \frac1{N-1}\sum_i |\eta_i|^2+
       \sum_{i\ne j}\frac{C_{ij}}{r_i^2 r_j^2}
                 (\eta_i\cdot\nabla_i X_i)(\eta_j\cdot\nabla_j X_j).
$$
给定 $X$ 的角律相对独立先验的密度有固定图的严格正下界，故 $C\succeq c_{\rm graph}\operatorname{diag}(r_i^2)$。利用球面上 $|\nabla_i X_i|=r_i$，在 $\nabla_i X_i$ 方向和正交补上分别比较，可知上述二次型一致正定。带密度 $p_*$ 取对应的负散度型算子，限制在只读 $X$ 的函数上即为 $L$，由 (3) 的双线性式及逐点绕 $X$ 轴的对称性得到。紧连通流形上的光滑一致椭圆散度方程对光滑中心化右端有光滑解。逐点平均绕轴的转动后，解也只读 $X$，两极的横坐标 Taylor 展开只留半径的偶幂，故在闭立方体上光滑。这里的椭圆常数不要求对体积统一。

## 牛顿平台上四次函数的能量趋零

由[细柱排除余核](../plateau/selector.md)，平台上 $K_0=0$。沿用[无色局部平方](../coloring/square.md#高斯局部平方的误差)的 $Q_a=\alpha{:X_a^2:}/2$、$H_0=\sum_a Q_a$、$B_\epsilon$ 和中心化的 $\dot B_\epsilon$。这里 $X_a$ 为该文的定标高斯轴。固定一枚非零非负实测试 $v$，局部平方的外窗用 $v$。任一单位颜色方向 $e$ 上，记
$$
     D_e=Q_e-H_0/N,\qquad
     F_{\epsilon,e}=\frac{N^2}{N-1}
             \big[\dot B_\epsilon(D_e,D_e)-(1-2/N)D_e(v)\big].
$$
该文 (2) 给
$$
               F_{\epsilon,e}\longrightarrow H_0(v)
                  \qquad\text{于二阶均方，}\quad\epsilon\downarrow0 .
$$
确实沿 $e$ 的系数是 $1-1/N$，其余为 $-1/N$，逐个平方后再扣掉线性项就全部相同。$H_0(v)$ 的方差严格正且不依赖颜色基。

固定 $\epsilon$，在格点将 $D_e$ 换为 $m_R^{-1}\sum_i((e\cdot s_i)^2-1/N)\delta_{i/R}$，减掉真实均值，得到 $F_{\epsilon,e,R}$。这是单轴的四次多项式。对固定有限组方向，其二次矩和相互内积传到上述连续式，所用输入是[无余项的联合张量律](../frequency/residual.md#等式)与固定光滑窗的张量高矩。平滑卷积中的平移测试可先作积分，每个读数的四阶以上固定矩在平移紧集上一致有界，故用支配收敛即可。

令 $e(\phi)=e_1\cos\phi+e_2\sin\phi$。对每个格点配置，$\phi\mapsto F_{\epsilon,e(\phi),R}$ 是次数至多四的三角多项式。其零点处导数恰为 $R_Y F_{\epsilon,e_1,R}$。该导数是九个等分角处的值的固定线性组合，系数和为零。由上面的联合收敛，
$$
  \lim_{\epsilon\downarrow0}\lim_R \mathcal G(F_{\epsilon,e_1,R})=0,
  \qquad
  \lim_{\epsilon\downarrow0}\lim_R \operatorname{Var} F_{\epsilon,e_1,R}
                              =\operatorname{Var}H_0(v)>0.
$$
对每个 $R$ 先在充分大的有限偶周期图使用公式，按先格距后平滑尺度作对角选择即可。因此 (4) 不可能成立。把这批测试归一至方差一，(5) 给一列 $h$ 满足
$$
              \mathcal G(h)\longrightarrow\infty,\qquad
         \mathbb E\mathcal J_X(\nabla^2 h)=\mathcal G(h)-1 .
$$
所以若不要求逐图的 (1)，只需对这些 Hessian 的平均右端有 $\mathbb E\mathcal J_X(\nabla^2 h)\le(1-c)\mathcal G(h)$，其中 $c>0$ 与尺度无关，也已足够排除这一平台。
