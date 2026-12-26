# 三维迹界与 Maxwell 留数的亏损

**研究推导，待复核。** 沿用[固定质量的 Coulomb 响应](../current/coulomb.md)中的 GG 参数、冻结中心、单侧真空与动能归一磁通 $Y$。这里定量改进[任意长波的有限层估计](../current/patch.md)。$t$ 仍为物理质量平方平移，$e,\kappa,d$ 固定。

## 结论

对充分大的 $t$，单侧真空的质量谱在零点的原子 $w_{t\pm}$ 满足
$$
       \boxed{\qquad 0<1-w_{t+}\le1-w_{t-}
                             \le C e^2/\sqrt t .\qquad}             \tag{1}
$$
于是每个周期连续聚点、每个实 $L^2$ 窗 $k$ 都有
$$
   0\le\|P_T k\|_2^2-\mathbb E Y(k)^2
                      \le C(e^2/\sqrt t)\|P_T k\|_2^2 .
$$
$P_T$ 为横向投影。未求亏损首项或同阶下界。

先固定一个充分大的 $B$，用[逆算子平方](inverse.md#场概率与记号)的记号，$\mu=\sqrt B\,g$，$a=d5^{-h}$，$g=e\sqrt a$，$t_h=2Be^2/a$，$r=a/L$，$L\ge1$，$V=r^{-3}$。$K'$ 取到足以在实际作用求导时使用 $J=12$，并使折叠距离尾的误差至多为 $O(g^4)$。所有指数率都在选 $K'$ 前确定。随后取 $h$ 大。实测试 $f\in C_c^\infty(\mathbb R^3)$，$F$ 表标量站点乘子 $f_r(x)=f(rx)$，在键上按起点乘。令 $u$ 为[压平后的梯度](../current/mask.md#在长波测试中的用法)，$K_\alpha$ 为[固定孔相位 Hessian 扣去纯角项](phase.md#在角方向保留二次系数)。将证明
$$
  \boxed{\quad
     \mathbb E\big|K_\alpha(Fu,Fu)-K_\alpha(u,F^2u)\big|
                     \le C_f r^2 V/\mu .
             \quad}                                                \tag{2}
$$
$\mathbb E$ 包括相位、外部数据与离散表的全平均。右端比[原复盘估计](phase.md#在角方向保留二次系数)少一个 $\mu^{-1}$。直接对实二次系数求界时，两次空间交换只留下梯度方程解的普通平方和。它在三维由局部迹控制。

## 先去掉梯度的稀疏改动

令 $\mathcal I$ 为[可变键集](../current/patch.md#冻结的标量与可变的键)，$\chi_0=D\lambda_0$ 为压平前的确定梯度，$\chi=\mathbf1_{\mathcal I}\chi_0$。取 $\chi_0$ 和 $F$ 的支撑均含在边长 $C_f/r$ 的格盒 $D_0$，$\|\chi_0\|_\infty\le C_f$，$\|\nabla\chi_0\|_\infty\le C_f r$，$\|DF\|_\infty\le C_f r$，$\|\nabla^2 F\|_\infty\le C_f r^2$。这里后两项指站表的一、二阶差分。在足够大环面同时留出[逆测试盒](inverse.md#场概率与记号) $D_1$ 的余地。

对任意对称矩阵 $K$，
$$
        K(Fu,Fu)-K(u,F^2u)=
             -\tfrac12\sum_{b,b'}(F_{b^-}-F_{b'^-})^2 u_bu_{b'}K_{bb'} .
$$
由[固定相位的空间尾 (3)](phase.md#固定相位的导数)及纯角项的指数核， $|(K_\alpha)_{bb'}|\le Cg^{-3}e^{-c\mu d(b,b')}$。由[压平误差 (3)](../current/mask.md#逐点和全空间误差)，$u$ 与 $\chi$ 在 $\mathcal I$ 内逐键的任意固定次差矩均为 $o_{\rm pow}(1)$，在其余位置都为零。至少一个起点在 $F$ 的支撑，平方差有 $C_f r^2 d(b,b')^2$ 的上界。按另一端求和只多一个 $g^{-1}$ 的固定幂，故在 (2) 左端可把 $u$ 换成 $\chi$，总代价 $o_{\rm pow}(1)r^2V$。

按[条件 Hessian 公式 (5)](phase.md#固定相位的导数)，直接二次导数扣去纯角核后，矩阵元至多 $C(1+\ell^6)e^{-c d(b,b')}$，见[折叠角余项 (6)](response.md#带路径的混合导数)及真实活动误差。由上式直接付 $C_f(1+\ell^6)r^2V$，足够。以下只估计负对数作用角导数的条件协方差部分。

## 线性源与三维迹

取[标量积分和矩阵](inverse.md#场概率与记号) $S,\pi,M,H,R_D$，其中 $D=\Lambda\cap D_1$。记 $\partial_b$ 为实际键角导数。令 $Y_\eta=\sum_b\eta_b\partial_b S$，$\eta$ 支在 $\mathcal I$。本节 $Y_\eta$ 是角导数读数。以 $G=G_0$，定义
$$
     G_j(x)=\sum_b\chi_b(F_{b^-}-F_x)^j\,\partial_{Z_x}\partial_b S,
                  \qquad j=0,1,2 .
$$
于是 $G=\partial_Z Y_\chi$，$\partial_Z Y_{F\chi}=FG+G_1$， $\partial_Z Y_{F^2\chi}=F^2G+2FG_1+G_2$。由[混合导数 (4)](phase.md#固定相位的导数)，
$$
       |G_j(x)|\le C_f r^j\ell^3 e^{-c d(x,D_0)},\qquad
       \|G_j\|_2^2\le C_f r^{2j}\ell^6 V .                          \tag{3}
$$
要证的迹界是
$$
 \begin{aligned}
    \mathbb E(G,H^{-1}G)&\le C_f V,\qquad
    \mathbb E\|R_D G\|_2^2\le C_f V/\mu,\\
    \mathbb E(G_1,H^{-1}G_1)&\le C_f r^2 V/\mu .                    \tag{4}
 \end{aligned}
$$
为此先列几个矩阵事实。

**限制逆的迹。** 记 $P_D$ 为 $D$ 上投影，$T$ 取 $P_D H^{-1}P_D$ 或 $R_D$。则
$$
              \operatorname{Tr} T\le C V,\qquad
              \operatorname{Tr} T^2\le C V/\mu .                   \tag{5}
$$
由[强凸性 (1)](inverse.md#场概率与记号)，$T$ 受常数乘 $D_U^*D_U+\mu^2$ 的相应限制逆或逆的压缩支配。正矩阵序可按各个本征值比较两种迹。对磁 Laplace 的 Dirichlet 逆，写成 $(6+\mu^2)I$ 减去带相位邻接矩阵后取逆，几何级数逐路径取模，得到每个矩阵元都受全环面普通有质量逆支配。因此首个迹按对角求和，第二个迹按每行平方和求和。粗环面边长 $n$ 足够大使 $n\mu\ge1$，两个单行上界分别为
$$
      n^{-3}\sum_p
          \left(\mu^2+\sum_i4\sin^2(p_i/2)\right)^{-j}
       \le
          \begin{cases}
              C & j=1,\\
              C/\mu & j=2 .
          \end{cases}
$$
在 $|p|\le\mu$ 用点数 $O((n\mu)^3)$，以外按二进壳求和。两个实分量只多常数。这里不要求 $H^{-1}$ 自身逐矩阵元受普通逆支配。

**条件均值和协方差。** 对内区标量 $Z$，设 $m=\mathbb E_\pi Z$。由[梯度方程 (4)–(5)](inverse.md#边界上的梯度方程)用于线性源，
$$
                \operatorname{Cov}_\pi Z\preceq C H^{-1}.
$$
还在距 $\Lambda^c$ 至少 $n_0/2$ 的内站有
$$
             |m_x|\le C_{B}g^{J-5}+o_{\rm pow}(1),
                         \qquad n_0=5^h=d/a .                      \tag{6}
$$
确实令 $S_0$ 为相同键下把外部标量全置零的 $V^{\rm f}+P$，此时标量整体反号对称。$S$ 与 $S_0$ 之间实线性插值仍满足[统一强凸性及行和](inverse.md#场概率与记号)。差的标量梯度在 $y\in\Lambda$ 至多
$$
               C\ell^3 e^{-c d(y,\Lambda^c)}+C_{B,J}g^J .
$$
第一项来自[折叠标量 Hessian](curvature.md#折叠路径与加权求和)配合外侧点界，第二项来自[真实一阶误差](../gauge/smooth.md#结论)，没有改变远端的真实保留标签。沿插值求均值的导数，用[指数权协方差 (9)](response.md#协变范数与指数权)配坐标 $Z_x$ 和 $S-S_0$。两个对偶范数各至多是普通二阶范数乘 $\mu^{-1}$，权选 $e^{c'\mu d(x,\cdot)}$ 与其逆。故上界可取 $C_{B,J}\mu^{-5}(g^J+\ell^3e^{-c''\mu d(x,\Lambda^c)})$，因指数和为 $O(\mu^{-3})$。由 $\mu n_0\ge c/g$ 得 (6)。无冻结时取到空集的距离为无穷。

**保留线性部分。** 对 $j=0,1$，用固定键下的折叠作用定义
$$
       (Q_j)_{xy}
        =\sum_b \chi_b(F_{b^-}-F_x)^j
                  \partial_b\partial_{Z_x}\partial_{Z_y}V^{\rm f}(0,U).
$$
所取的是全零标量数据，只有在**折叠作用**上取这次额外导数。每个三槽系数以 $Ce^{-c(d(b,x)+d(b,y))}$ 为界，且距 $b$ 超过 $2R+2$ 的站点不被读取。由[冻结几何](../current/patch.md#冻结的标量与可变的键)，$\mathcal I$ 的键起点距冻结站至少一个 $d$ 盒的格步长度，故 $Q_j$ 的两个标量指标均在 $D$ 中且都满足 (6) 的距离条件。由每站的整体标量反号对称及[带路径的混合导数证明](response.md#带路径的混合导数)，减去此线性部分后至少留下三枚标量，额外带 $g^2$。因此
$$
    \|G_j-Q_j(Z-m)\|_2^2\le C_f r^{2j}g^4\ell^{C} V .              \tag{7}
$$
具体地，每次求和估计保留 $e^{-c d(x,D_0)}$。$|F_{b^-}-F_x|^j\le C_f r^j d(b,x)^j$，多出的距离由指数尾支付。三标量余项按 $g^2\ell^9$，均值按 (6)，实际误差按 $C_{B,J}g^J$，对 $h$ 足够大即得 (7)。这里不对 $S$ 的误差作三阶微分。

对 $j=0$ 还要去掉 $\chi$ 在不可变键上的跳变。记 $Q$ 为上式 $Q_0$ 中将 $\chi$ 改为 $\chi_0$，仍仅保留 $\Lambda\times\Lambda$ 标量指标。这些系数只读折叠站项，在 $\mathcal I$ 以外也可计算。$Q=P_D Q P_D$。由[稀疏性 (3)](../current/patch.md#非负分解与另外两枚标记)，每条确定的键不属可变键集的概率为 $o_{\rm pow}(1)$。因此
$$
               \mathbb E\|(Q-Q_0)(Z-m)\|_2^2
                                      \le o_{\rm pow}(1)V .        \tag{8}
$$
确实 $|Z-m|\le2\ell^3$，逐行用指数加权 Cauchy–Schwarz 后只需支付 $C\ell^6$ 乘 $D_0$ 中不可变键数。此步并未改变真实积分。

有
$$
                \|Q H^{-1/2}\|\le C_f,\qquad
                       \|Q_1\|\le C_f r .                         \tag{9}
$$
后式用指数行列和。前式的证明是[带路径的消去式 (7)](response.md#带路径的混合导数)在标量一次部分的应用。将 $Q$ 与两个内区表 $v,z$ 配对。平坦系数和在每个 $y$、每个键方向为零，可把 $\chi_{0,b}T_{yx} v_x$ 换成与 $\chi_{0,(y,i)}v_y$ 的差。协变差分和 $\|\nabla\chi_0\|_\infty\le C_f r$ 给 $C_f\|z\|_2(\|D_Uv\|_2+r\|v\|_2)$。余项含一枚 $g|X|$，用[平移后的曲率估计 (10)](response.md#协变范数与指数权)给 $C_f\|z\|_2\|v\|_\mu$。这里 $X$ 是面主值除以 $g$。故 $|(v,Qz)|\le C_f\|v\|_\mu\|z\|_2$。因为 $Q$ 为折叠标量 Hessian 的角导数，它关于两标量槽对称。用 (1) 的[质量下界](inverse.md#场概率与记号)即得 (9)。

**合并三个迹。** 由 (7)–(8) 可在 (4) 中用 $Q(Z-m)$ 代替 $G$、$Q_1(Z-m)$ 代替 $G_1$，每处用两项平方和的两倍。余项付 $C_f g^4\ell^C V$ 再分别乘 $\mu^{-2},\mu^{-4},r^2\mu^{-2}$，均被 (4) 右端吸收。由 (9) 和条件协方差，$Q(Z-m)$ 的协方差受 $C_f P_D$ 支配。于是 (4) 首行分别用 (5) 中 $P_D H^{-1}P_D$ 的迹和 $R_D^2$ 的迹得到。最后令 $T=P_D H^{-1}P_D$，由 Schatten 不等式
$$
 \begin{aligned}
 \mathbb E_\pi\|H^{-1/2}Q_1(Z-m)\|_2^2
       &\le C\operatorname{Tr}(T Q_1 T Q_1^*)\\
       &=C\|T^{1/2}Q_1 T^{1/2}\|_{\rm HS}^2
           \le C\|Q_1\|^2 \operatorname{Tr}T^2\le C_f r^2 V/\mu .
 \end{aligned}
$$
这证明了 (4)。因此 $Y_\chi$ 满足[逆测试的全部输入](inverse.md#结论)。令 $v=\partial_Z\mathcal L^{-1}(Y_\chi-\mathbb E_\pi Y_\chi)$，已得
$$
                         \mathbb E\|v\|_2^2\le C_f V/\mu .           \tag{10}
$$

## 空间乘子的交换

需要下式，对内区任意向量 $v,z$ 逐配置有
$$
                    |(z,[M,F]v)|\le C_f r\|z\|_\mu\|v\|_2 .         \tag{11}
$$
关键是把唯一一次协变差分留在 $z$ 上。先分出平坦实核 $H_0$，也就是[逐站 Hessian 比较](curvature.md#逐站-hessian-的比较)中的全环面零数据核。将其加直接输运 $T_{xy}$ 记为 $H_0^U$。对 $x,y\in\Lambda$ 有
$$
            |(H-H_0^U)_{xy}|\le
                 C e^{-c d(x,y)}\big(g[|X|]_x+e^{-cR}\big).         \tag{12}
$$
确实在折叠中心 $q$ 处将 $A^q$ 置零，导数差逐项带一枚径向角。它是局部面和，由[折叠路径估计](curvature.md#折叠路径与加权求和)在指数求和中付 $Cg[|X|]_x$。将折后标量坐标由经过中心的路径改成 $T_{xy}$，两路径的相位差也由同样的面和控制。距中心超过 $R/4$ 的原坐标、折叠复制及遗漏的平坦中心用 $Ce^{-cR}$。各步均可保留到 $x,y$ 的一份指数尾。这次只需估计矩阵元，无须在相位差中再提取标量差分。

由 (12)，交换时多出的 $F_y-F_x$ 付 $C_f r d(x,y)$。用指数和及 $g^2\sum_x[|X|]_x^2|z_x|^2\le C\|z\|_\mu^2$，得到 (11) 在这部分的界。$M-H$ 在未计惩罚前的逐行、逐列绝对一阶距离矩为 $O(g^2\ell^6+C_{B,J}g^J)$，由[非线性项的展开](inverse.md#非线性标量项)保留一份指数尾。惩罚只在同块，代价至多 $C g^2\ell^{10}$。这些均小于 $C\mu$，故交换代价至多 $C_f r\mu\|z\|_2\|v\|_2$。

余下对 $H_0^U$，将两表向外延零，在全环面求和。以 $y$ 为中心把 $T_{yx} z_x$ 写成与 $z_y$ 的差加 $z_y$。差项用路径、指数尾与 $|F_y-F_x|$ 给 $C_f r\|D_Uz\|_2\|v\|_2$。补回项用
$$
                  \left|\sum_x H_0(y,x)(F_y-F_x)\right|
                                \le C_f r^2 ,
$$
因为平移不变实对称核对位移偶，取相反位移成对求二阶差即可。在全环面补回可免去冻结边界的一阶损失。因 $r\le\mu$，(11) 得证。

## 协方差的二次差

用[向量方程 (4)](inverse.md#边界上的梯度方程)的双线性型 $\mathfrak t$。取 $v_1$ 为 $Y_{F\chi}$ 对应的梯度解，$z_1=v_1-Fv$。$F$ 只按站乘常数，保留每个圆盘的切向条件，且与积分变量导数和边界型交换。故对任意切向测试 $z$，
$$
       \mathfrak t(z_1,z)
          =\mathbb E_\pi(G_1,z)-\mathbb E_\pi([M,F]v,z).
$$
取 $z=z_1$，由 (11)、(4)、(10) 和[两种下界 (5)](inverse.md#边界上的梯度方程)，
$$
   \mathbb E\,\mathfrak t(z_1,z_1)
        \le C\mathbb E(G_1,H^{-1}G_1)
                 +C_f r^2\mathbb E\|v\|_2^2\le C_f r^2V/\mu .
$$
条件协方差有精确恒等式
$$
 \begin{aligned}
   &\operatorname{Var}_\pi(Y_{F\chi})
                -\operatorname{Cov}_\pi(Y_\chi,Y_{F^2\chi})\\
   &\qquad=
       \mathfrak t(z_1,z_1)+
       \mathfrak t(v,F^2v)-\mathfrak t(Fv,Fv)-\mathbb E_\pi(v,G_2).
 \end{aligned}                                                     \tag{13}
$$
确实第一项方差为 $\mathfrak t(v_1,v_1)$，协方差为 $\mathbb E_\pi(v,F^2G+2FG_1+G_2)$。在 $\mathfrak t(z_1,z_1)$ 中展开 $v_1-Fv$，交叉项用 $v_1$ 的弱方程即得 (13)。中间两项之差恰为
$$
         \tfrac12\mathbb E_\pi
            \sum_{x,y}(F_x-F_y)^2 v_x^{\mathsf T}M_{xy}v_y .
$$
由 $M$ 的[距离二阶矩](inverse.md#场概率与记号)和 (10)，全平均下其绝对值至多 $C_f r^2 V/\mu$。最后一项按 (3) 与 (10) 给 $C_f r^2\ell^3 V/\sqrt\mu$，也在所需上界内。于是 (13) 的绝对值取全平均后至多 $C_f r^2V/\mu$。补回直接二次导数和压平改动，得到 (2)。

## 从格步到连续质量

在[积分各团相位后的精确二次差 (5)](../current/patch.md#角二次型中的抵消)中，(2) 使第一项全平均的绝对值至多
$$
             C_f g^2 r\cdot r^2 V/\mu=C_f g^2/\mu .
$$
其余差额的精度说明如下。

* 孔相位的协方差及压平改动由[同一相位求和](../current/patch.md#角二次型中的抵消)与[压平误差 (4)、(6)](../current/mask.md#在长波测试中的用法)给 $o_{\rm pow}(1)$。折叠纯角核至原核的误差是 $O_f(e^{-cR})$，由[纯角比较 (2)](response.md#结论)，已在选 $K'$ 时预留。
* [两种角乘子](../current/patch.md#两种角乘子)各自的估计用指数小的失败率乘固定多项式，故也是 $o_{\rm pow}(1)$。其中块切口的单块二次导数期望用 Cauchy–Schwarz 和 $e^{-c m^3}$，$m=\lceil\ell^4\rceil$，全部块乘 $O_f(r^{-3})$ 后 $r^3$ 正好抵消。
* [两次分部积分 (9)](../current/patch.md#两次分部积分)左边与 $\|v^0\|_2^2$ 的比较只用压平误差，代价 $o_{\rm pow}(1)$。

因此同页的 (1) 右边的括号可取 $(w^0,H_s w^0)+C_f g^2/\mu$，左侧为 $(\|v^0\|_2^2-o_{\rm pow}(1))^2$。这里 $w^0_{x,j}=\sqrt r f(rx)\mathbf1_{j=i}$，$v^0=Dw^0$。取 $k=\operatorname{curl}(fe_i)\ne0$，按[先固定质量再送长度](../current/coulomb.md#先给定质量再送长度)，每层先送环面再去细格距，帐篷窗与 $k_L=L^{-3/2}k(\cdot/L)$ 的差、纯角核及 Riemann 和误差均至多 $C_f r$。在 $t>t_h$ 的左侧真空作有序比较后令 $L\to\infty$，得
$$
               1-w_{t-}\le C_f g^2/\mu .
$$
最后对给定大 $t$，同一个 $B$ 下取最大 $h$ 使 $t_h<t$。于是 $t/5\le t_h<t$，且
$$
          \frac{g^2}{\mu}=\frac{g}{\sqrt B}
                          =\frac{\sqrt2\,e^2}{\sqrt{t_h}} .
$$
结合[任意周期候选的比较与严格性](../current/coulomb.md#结论)即得 (1)。无需在同一停止高度把质量递推的预留上界送至无穷。
