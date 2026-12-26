# 在细圆管上用一个二形式读取迹

**条件定理，研究推导待复核。** 采用[三扇区](../separated/sensor-cycle.md)的三维自由 XY、$\beta_\chi$、W、H、单盒 (P)。在单位坐标取 $M=256^{2m}$、$l=M^4$。以下在真实磁窗上使用外微分，不对抽样位置取外微分。把三形式沿一条闭曲线积分后，其外微分仍小，且与竖直平移和伸缩的配对给出**有向面积乘应力迹**。局部原函数的对应项至多按周长增长。这里给出判据，尚未证明所需的局部原函数存在。

## 原始三形式

把[平面表](../separated/sensor-cycle.md#一张平面表)中所有真磁窗组成线性映射 $X_D$，$D$ 包含位置和取向。令 $\Lambda_D$ 为冻结单侧伸缩量后按字母通道积分的函数，置
$$
                  \omega_D=d_1d_2d_3\Lambda_D .
$$
三个方向组分别在半径 $10l$ 内取三个扇区。外微分 $d\omega_D$ 还必须取一枚域外根。给定任意 $J>0$，选择通道精度使
$$
 \begin{aligned}
     E_D\tau\big[(X_D^*\omega_D)(P_1,P_2,P_3)\big]
                  &=\operatorname{tr}T+O_J(M^{-J}),\\
       \big\|(d\omega_D)(X_D\Phi)\big\|_s
                  &\le C_{s,J}M^{-J}.
 \end{aligned}                                                       \tag{1}
$$
这里 $\Phi$ 是真磁场，$P_i\Phi=\partial_i\Phi$，亦写 $P_v\Phi=v\cdot\nabla\Phi$，$s$ 可预选任意有限个固定高阶，第二行在点表和真场上取矩。$\tau$ 是[平移不变的三阶标量常数项](../separated/sensor-cycle.md#平移与三次交错)。第一行正是该文 (1)。第二行按[四根裁剪](../hodge/cycle.md#只有三枚根外微分几乎为零)直接对真场用[中面微分](../separated/sensor-face.md#只有中面的微分能留下)。不需加噪声，求和的指标数及所需窗速度均只有固定幂代价。

## 沿闭曲线积分

写 $\mathsf D\Phi=(\Delta+x\cdot\nabla)\Phi$，$T_v\Phi(x)=\Phi(x+v)$。给定分段光滑的闭曲线 $v:[0,1]\to\mathbb R^3$，记 $F_u=X_D T_{v(u)}$。对任意场方向 $h,k$ 定义二形式
$$
  \eta_\Phi(h,k)
       = E_D\int_0^1 (\omega_D)_{F_u\Phi}
                       (\partial_u F_u\Phi,F_u h,F_u k)\,du .
$$
它只读取曲线周围半径 $100l$ 的磁记录。可先逐表处理有限窗上的形式，再积分。由对 $u$ 的微分与场变量微分的交错关系，若 $h,k,j$ 为三个方向，则
$$
    (d\eta)_\Phi(h,k,j)
       =-E_D\int_0^1(d\omega_D)_{F_u\Phi}
                     (\partial_u F_u\Phi,F_u h,F_u k,F_u j)\,du .    \tag{2}
$$
的确把 $\omega_D$ 拉回到 $[0,1]\times\{\text{场}\}$，写成不含 $du$ 和含 $du$ 两项。外微分中后者的场微分带负号，前者对 $u$ 的导数积分后在首尾抵消。只须沿有限个场方向计算此式。若曲线有端点，则右侧再加末端与始端三形式拉回之差。

取曲线半径及长度至多 $M^p$，$p$ 任意预定。$h,k,j$ 在沿线所测的线性窗上只要有预定的多项式矩界，即可由 (1)、(2) 把相应 $d\eta$ 的四阶范数压到任意小幂。这些方向允许依赖真场。特别可以代入任何给定有限组三维平移、转动或伸缩。

更有对每个固定 $w\in\mathbb R^3$ 的面积公式
$$
 \boxed{\quad
     \tau\big[\eta(P_w,\mathsf D)\big]
       = w\cdot\left(\int_0^1 v(u)\times\dot v(u)\,du\right)
                    \big(\operatorname{tr}T+O_J(M^{-J})\big).
      \quad}                                                        \tag{3}
$$
确实 $T_v\mathsf D\Phi=(\mathsf D+P_v)T_v\Phi$，而 $\partial_uF_u\Phi=X_D P_{\dot v}T_v\Phi$。用 $\tau$ 的平移不变性去掉 $T_v$。留有 $\mathsf D$ 的项只线性依赖 $\dot v$，沿闭合曲线积分为零。其余项的行列式 $\det(\dot v,w,v)$ 恰为 $w\cdot(v\times\dot v)$，用 (1) 即可。特别取 $w=e_3$，$v$ 为水平面内半径 $R$ 的正向圆，(3) 给 $2\pi R^2\operatorname{tr}T$ 到所示相对精度。在每一个小弧段的三次试验中不需要任何半径为 $R$ 的保护圈。

## 一维方向上的局部原函数检验

取 $R=M^p$，$p>4$。设有一形式 $\beta=\sum_j\beta_j$，也允许对下述界可积的族取积分。每个 $\beta_j$ 是依赖圆管内某一小段的光滑柱一形式，取局部中心 $z_j$ 和支撑半径 $r_j\ge1$。其系数、所需普通微分及速度收缩具有固定高矩，以下只计
$$
          N_j=\|\beta_j(P_w)\|_4+
              \|\mathsf D_{z_j}[\beta_j(P_w)]\|_4,\qquad
          \mathsf D_z=\mathsf D-P_z .
$$
方括号中微分作用于整个标量读数，含平移速度本身。若对一路 $M\to\infty$ 能达到
$$
 \begin{aligned}
       \sum_j r_j^3(1+\log r_j)^b N_j &=o(R^2),\\
        \|\tau[(\eta-d\beta)(P_w,\mathsf D)]\|&=o(R^2)
                   \qquad(w=e_3),
 \end{aligned}                                                       \tag{4}
$$
则磁场共形。$b$ 是[固定伸缩系数](../separated/sensor-tensor.md#共用的有限维空间)的对数次数上界。第二行例如可由全管四阶范数
$\|(\eta-d\beta)(P_w,\mathsf D)\|_4=o(R^{-1}(1+\log R)^{-b})$ 得到。第一行在每单位弧长的分解费用至多 $M^C$、$p>C$ 时自动成立。只要求对这一对方向的差作比较，并未要求在任意方向上估计逆外微分的范数。

证明用标量读数上的交换式 $[\mathsf D,P_w]=P_w$，它由在一枚磁窗上直接计算后用链式法则得到。于是
$$
   (d\beta_j)(P_w,\mathsf D)
      =P_w[\beta_j(\mathsf D)]-\mathsf D[\beta_j(P_w)]
                                                  +\beta_j(P_w).
$$
取 $\tau$ 时第一项为零，第二项可将 $\mathsf D$ 换成 $\mathsf D_{z_j}$，因差为公共平移。再平移每枚读数至自身中心，按该半径的普通四阶范数估计，得
$$
       \|\tau[(d\beta)(P_w,\mathsf D)]\|
                    \le C\sum_j r_j^3(1+\log r_j)^b N_j .
$$
由 (3)、(4) 得 $\operatorname{tr}T=0$，再用[迹判据](../separated/sensor-ward.md)。这里的小段大小可随原平面表增大，但若直接取 $r_j=R$ 用整个环的一份原函数，第一行一般没有节省。

该推导也说明只用两枚常平移收缩 $\eta$ 的局限。两速度在移心时均不变，全部三次试验都只乘 $\dot v$ 的线性函数，闭合后恰为零。伸缩速度的移心项是 (3) 中面积的来源。


## 不对原函数求伸缩导数

还可只用刚性运动。仍取以上水平正向圆，令 $H x=e_2\times x$，$\mathsf R\Phi=(Hx)\cdot\nabla\Phi$。有
$$
 \boxed{\quad
 \tau[\eta(P_1,\mathsf R)]
          =\pi R^2\big(\operatorname{tr}T+O_J(M^{-J})\big),\qquad
       \tau[(d\beta)(P_1,\mathsf R)]=-\tau[\beta(P_3)] .
       \quad}                                                       \tag{5}
$$
第一式仍先移心，内在转动项沿闭合路径为零。另一个速度给 $H v=(0,0,-v_1)$，故行列式 $\det(\dot v,e_1,Hv)=v_1\dot v_2$。第二式用标量读数上的 $[P_1,\mathsf R]=-P_{H e_1}=P_3$。这与空间速度括号相反，因速度用在真场的拉回上。$\tau$ 已取空间正交平均，消去公共转动和公共平移的导数。

因此只要求
$$
 \begin{aligned}
       \sum_j r_j^3(1+\log r_j)^b\|\beta_j(P_3)\|_4&=o(R^2),\\
       \|\tau[(\eta-d\beta)(P_1,\mathsf R)]\|&=o(R^2)
 \end{aligned}                                                       \tag{6}
$$
也足够共形。对每只小段平移回自身中心后，$P_3$ 不变。故 (6) 无需求原函数的伸缩导数，甚至不要求对 $\beta_j(P_1)$ 或 $\beta_j(\mathsf R)$ 有定量界，只需可使用有限表的微分及相应不变性。
