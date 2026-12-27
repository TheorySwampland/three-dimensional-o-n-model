# 同一双曲面上的无穷远标量响应

**研究推导，待复核。** 在[同顶点的两锥与截角](hyperboloid.md)的几何上，沿用[一阶标量 (1)](../selection/valuation.md#一份有隙改动)和[固定低带的远处读取](../cofinal/band.md#同一片的全部低带)。三维最近邻自由 XY 在 $\beta_\chi$ 的任一伸缩不动磁聚点，$\phi_v$ 取[完整物理点场](../copy/covariant.md#结论)中的单位标量初级，能量 $d>0$。内积第二槽线性。这里保留原时空的无穷远标记。

## 两个外包盘

仍令 $\Phi_u$ 为将 $\Sigma_u$ 送到水平单位盘的变换，保真空酉实现为 $U_u$。取水平图中的外包盘 $M_r$，半径 $r=1-c u$，常数按[两盘公式 (3)](hyperboloid.md#双曲面化为一张平面)使试验离其边缘至少 $c u$。在原时空中，$U_u^* M_r U_u$ 是时间轴上两尖
$$
                u\frac{1-r}{1+r},\qquad u\frac{1+r}{1-r}
$$
的双锥。因此可在原时空取**固定**的零面同心盘 $M_R$，$R$ 充分大，使
$$
            U_u^* M_r U_u\subset M_R,\qquad
                          U_u M_R' U_u^*\subset M_r'.               \tag{1}
$$
这一步只把有界的目标双锥搬回，未在整个无界外部指定一张共形坐标图。

写 $Q=Q_D(A,B)$ 为[一侧截角](hyperboloid.md#两条直翼和截角)的条件信息表，$A$ 采用 $\rho<x<1/\rho$ 的剪裁，$B$ 不裁。以下几何估计均在水平圆盘图中做。两端由根轴分开，$A$ 离轴至少 $c'\rho$。将分隔线向 $A$ 移动 $c'\rho/2$，横截底片的两个边界点留在各自原交点的 $O(\rho)$ 邻域，距角点至少 $c''\rho$，横截角有共同正下界。令
$$
                         w=c_1\min(u,\rho)
$$
取 $c_1$ 足够小。每一处横截框都能取尺寸 $w$，框内条件只在一张有界曲率圆弧的一侧。确实处在根轴的一侧时，交片边界沿固定一只圆，离另一圆的距离未必与 $w$ 可比，但另一圆没有在该框贡献交片的实际边界。各框及两片都离 $M_r$ 外部至少 $w$。

## 标量与幂次

在水平图按所选横截开宽 $\delta$ 的缝，$G_\delta$ 为[四项正隙梯度](../selection/valuation.md#只要切口附近正则)的有号和。记 $L_s$ 为长度乘 $s$ 的酉，$J=\Delta_{M_1}^{1/4}$，$M_1$ 是零面单位盘代数。定义
$$
    \boxed{\quad
       \Lambda_v(u,\rho)=R^d\lim_{\delta\downarrow0}
              \langle J L_{1/R} U_u^*G_\delta,v\rangle .
     \quad}                                                         \tag{2}
$$
极限存在，不依赖横截及充分大的固定 $R$。对任意 $\kappa>0$，$0<\epsilon<1$，有
$$
      \boxed{\qquad
           |\Lambda_v(u,u^\kappa)|\le C_{\epsilon,\kappa}u^{1-\epsilon}.
           \qquad}                                                  \tag{3}
$$
此时用的是实际的类空面代数及同一外部效应。未使用未截角的单片熵。

记 $g_{u,\rho}(Y)$ 为原时空中 $Y\in M_R'$ 的[共同外部响应](../cofinal/effect.md#共同补片上的一阶泛函)，即把 $\widetilde Y=U_u YU_u^*$ 当作水平图外部效应。开缝时同样定义 $g_{u,\rho,\delta}$。先作用在中心化自伴方向，再线性延拓。对某个 $\alpha>0$，
$$
 \begin{split}
   |g_{u,\rho,\delta}(Y)|+|g_{u,\rho}(Y)|
             &\le C w^{-2}\|Y\|^{1-\alpha}
                          \|\Delta_{M_R}^{-1/4}Y\Omega\|^\alpha,\\
             g_{u,\rho,\delta}(Y)&\longrightarrow g_{u,\rho}(Y).
 \end{split}                                                        \tag{4}
$$
在水平图第一行由[远处模估计 (1)](../selection/remote.md#结论)与[横截区上盖 (3)](../selection/valuation.md#只要切口附近正则)给出。具体把初始缝宽和薄带深度取 $w$ 的小倍数，概率 $p$ 时再将深度乘 $p^{2\beta/5}$。测后间距费用至多 $C w^{-2}p^{\beta/5}$，框费至多 $C p^{\beta/5}$。各处与远试验所需的间隙也只取 $c w$，故允许外包余量本身为 $O(u)$。其后的线性化及模带求和仍只付 $C w^{-2}$。再由 (1) 和[子代数式 (1)](quarter.md#只向一侧留下小片)得
$$
       \|\Delta_{M_r}^{-1/4}\widetilde Y\Omega\|
                 \le\|\Delta_{M_R}^{-1/4}Y\Omega\|.
$$
第二行是[开口差 (2)](../cofinal/band.md#同一片的全部低带)，在每个固定 $u,\rho$ 使用，不要关于缝宽的一致速率。

每个 $G_\delta$ 在 $M_r$ 自伴真空实闭包中，故 $U_u^*G_\delta$ 在 $M_R$ 的相应闭包中。现在可在原时空按[固定球谱 (4)–(8)](../cofinal/band.md#同一片的全部低带)取读数。对模共轭固定的单位初级 $v$，给任意固定 $N>d/\alpha$，有一列 $Y_T\in M_R'$，$T\ge2$，只依赖 $v,N,R,T$，可中心化并自伴，使
$$
       \|Y_T\|\le C_N T^d,\qquad
       |\Lambda_v(u,\rho)-g_{u,\rho}(Y_T)|
                      \le C_N w^{-2}T^{d-\alpha N}.                 \tag{5}
$$
已将 $R^d$ 合入 $Y_T$。这是对同一固定外包盘读 (4) 后的低带提取，故可比较不同的 $u,\rho$ 或不同切口。也证明了 (2) 的存在及切口无关。换外包半径只用[盘的缩放](../screening/low.md#全部荷上的四分之一模幂)。一般复向量先分成模共轭的两实方向，范数上盖不变。

另一方面由[真实外部一阶式 (2)](../cofinal/effect.md#共同补片上的一阶泛函)取正负幅度并优化，结合[截角费用 (1)](hyperboloid.md#记号和结论)，当 $u^2\log(e/\rho)$ 足够小时，
$$
            |g_{u,\rho}(Y_T)|
                        \le C_N T^d u\sqrt{\log(e/\rho)} .           \tag{6}
$$
于 $\rho=u^\kappa$ 取 $T=u^{-\epsilon/(2d)}$，再取 $N$ 足够大，使 (5) 的误差为 $O(u^2)$，得到 (3)。

## 标记真正落到哪里

用上半平面变量 $z$ 写
$$
          \psi_v(z)=e^{i(\Re z)H}\Psi_v(\Im z,0),\qquad \Im z>0 .
$$
记号同[正欧氏时距的标量](../selection/euclid.md#结论)。有
$$
      U_u\psi_v(z)
            =\left(\frac{2u}{(u+z)^2}\right)^{d}
                         \psi_v\left(\frac{z-u}{z+u}\right).        \tag{7}
$$
幂在实正时间取正值，按上半平面延拓。沿时间轴 $\Phi_u$ 的公式就是这个分式变换，局部倍率为其导数。由[标量初级的共形律 (2)](../copy/covariant.md#结论)先在一小段正实时间取值，再同任一共形群光滑向量配对作上半平面唯一性。实边配对连续，因为该向量及其逆像都有全部时间能量矩，按[热板的单位能量块](../fixed/board.md#实时间光滑窗)可逐块求和。于是 (7) 在向量范数下成立。

特别对 $z=i\tau$，$\tau\to\infty$ 时水平坐标为零，新的物理时间为
$$
         \frac{i\tau-u}{i\tau+u}=1+2iu/\tau+O_u(\tau^{-2}),\qquad
         \tau^{2d}\left(\frac{2u}{(u+i\tau)^2}\right)^d
                                      \to(2u)^d e^{-i\pi d}.
$$
因此应在水平图使用真实时间 $+1$ 的上边值。为核对归一化，对每个固定 $\delta$ 及 $\eta=U_u^* G_\delta$，
$$
          \lim_{\tau\to\infty}\tau^{2d}\langle\eta,\psi_v(i\tau)\rangle
                       = R^d\langle J L_{1/R}\eta,v\rangle .        \tag{8}
$$
确实令 $x=J L_{1/R}\eta$，$D_{\rm p}$ 为径向能量，$C$ 为反演后的时间能量。由[真空热板 (2)、(4)](../fixed/board.md#从真空一腿到整张原格壁)在两槽各留时间 $\tau/2$，左边取极限前为
$$
       \tau^d\langle (2R/\tau)^{D_{\rm p}}x,\ e^{-C}L_{1/2}v\rangle .
$$
后向量属于 $v$ 生成的共形子表示，其最低层只有 $v$，其余层在 $d+1$ 以上，见[初级子表示](../selection/far.md#实推进上的两枚标量点)。最低层系数为 $2^{-d}$，因 $e^{-C}v=2^{-d}L_{1/2}v$ 且 $v$ 归一。于是 (8) 成立。热板等式先用于有界制备，再按实闭包传递。

(2) 因而也可用 (7)、(8) 先在固定缝宽取上述实边标记，再送缝宽趋零。没有交换两个极限。特别没有把变换后标记当成距水平面固定正欧氏时间的单位向量。这里尚未证明任意趋于光锥的类空分割都给相同的单片读数。
