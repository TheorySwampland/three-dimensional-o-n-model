# 带孔区域积分标量后的折叠角响应

**研究推导，待复核。** 使用[折叠作用的曲率条件](curvature.md#结论)与[带权协方差法](../current/shield.md#带指数权的协方差)。在固定的任意圆周键上对实角取切向导数，不用全局实势。区域可以有孔，测试梯度的变化可以集中在少数键。

## 结论

记 $D$ 为不除格距的外差分，$D_U$ 是协变标量差分，$\mu=\sqrt B\,g$。取点界参数 $p\ge3$，$C_0\ge1$。在 $\Lambda$ 中积分逐站圆盘 $|Z_x|\le\ell^3$，外部标量固定，取
$$
      S=V^{\rm f}+P,\qquad
      \pi(dZ_\Lambda)=\frac{e^{-S}dZ_\Lambda}{\int e^{-S}dZ_\Lambda},
                  \qquad \Psi(U)=-\log\int e^{-S}dZ_\Lambda .
$$
$P$ 是使[强凸性 (2)](curvature.md#结论)在整圆盘积成立的块惩罚。角导数 $\partial$ 按 $U_b\mapsto U_b e^{i t w_b}$ 取。$M^{\rm f}(U)=\sum_{q\in\mathcal Q}g^{-2}\mathcal E_q(0,A^q)$ 为经典纯角部分，写
$$
     H^{\rm f}=g^2\partial^2 M^{\rm f},\qquad
     \mathcal K=\partial^2\Psi-g^{-2}H^{\rm f}.
$$
对实键表 $\chi$，$|\nabla\chi|^2$ 表各方向分量向三个坐标作一步普通差分的平方和。以 $[\,\cdot\,]_x$ 记[指数卷积](curvature.md#折叠路径与加权求和)，$\Omega$ 外标量置零。取
$$
  \mathcal A(\chi;Z)=\sum_x
          \big(|\chi_x|^2+\mu^{-2}|\nabla\chi_x|^2\big)
                           \big(1+[|Z|^2]_x\big).
$$
有如下三个估计，常数与 $B$、环面、区域及固定外部数据无关。

* 经典纯角项对任意 $w$ 满足
    $$
       0\le (w,H^{\rm f}w)\le C\|Dw\|_2^2 .                        \tag{1}
    $$
    若所有读到 $w$ 的折叠中心均属于 $\mathcal Q$，特别是 $w$ 支在 $\Lambda$ 的内部键，则还可与[同一环面的 Maxwell 核](../gauge/probe.md#读数与结论)比较，
    $$
          |(w,(H^{\rm f}-H_s)w)|\le Ce^{-cR}\|Dw\|_2^2 .            \tag{2}
    $$
* 任意实键表 $\chi,\chi'$ 有
    $$
        |\mathcal K(\chi,\chi')|
          \le C\big(\mathbb E_\pi\mathcal A(\chi;Z)
                          \mathbb E_\pi\mathcal A(\chi';Z)\big)^{1/2}. \tag{3}
    $$
* 若 $\chi=D\lambda$，实站表 $\lambda$ 在所有冻结非零标量处取同一个值，令 $f$ 为实站表，$\delta=\|Df\|_\infty$，$(f\chi)_{x,i}=f_x\chi_{x,i}$。则
    $$
       \boxed{\quad
        |\mathcal K(f\chi,f\chi)|
                \le C(\delta/\mu)^2\mathbb E_\pi\mathcal A(\chi;Z).
                       \quad}                                      \tag{4}
    $$
    允许从 $\lambda$ 减去一个常数，使之在上述外部站为零。在不同孔分别取不相等的常数而冻结其标量相位，一般不满足这里的 Ward 前提。若整个外部标量取零，则对 $\lambda$ 不加此限制。

例如 $\|\chi\|_\infty\le C$、$\|\nabla\chi\|_\infty\le C\mu$ 时，(4) 右端的期望因子至多 $C(|\operatorname{supp}\chi|+\mathbb E_\pi\|Z\|_2^2)$。若只在一组键附近违反变化率上界，可直接对这些位置按 $\mu^{-2}|\nabla\chi|^2$ 支付。在本文中积分的是折叠站项，未对真实活动积分的锐窗边界作微分。

## 纯角项的局部面界

记 $L_q w$ 为按径向路径从 $q$ 至各点的 $w$ 线积分作规范变换、再按原定半径 $R$ 折叠得到的实键表。具体地，在未折叠的球内
$$
     (L_q w)_{xy}=w_{xy}+\int_{q\to x} w-\int_{q\to y}w .
$$
上式为一条闭路的线积分。因[径向主角](curvature.md#折叠路径与加权求和)远离支切，$A^q(U e^{itw})=A^q(U)+tL_q w$ 对充分小 $t$ 成立。$L_q$ 在闭键表上为零，逐项系数满足
$$
   \sum_b e^{-c d(q,b)} |(L_q w)_b|^2\le C [|Dw|^2]_q .          \tag{5}
$$
证明同[曲率界 (3)](curvature.md#折叠路径与加权求和)，此处按实数线积分，不用 $w$ 有界。以 $H_{s,q}=\partial^2_A\mathcal E_q(0,0)$ 记未折叠站核，有
$$
                 H^{\rm f}=\sum_{q\in\mathcal Q} L_q^* H_{s,q}L_q .
$$
$H_{s,q}$ 正半定，因零标量时经典能量只有角的线性临界解的曲率平方和及常数，见[经典能量的分配](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L19-L34)。各核有[逐项指数界 (7)](action.md#局部导数与纯角项)，从而 (5) 求和给 (1)。全体 $H_{s,q}$ 求和为 $H_s$，由变分式 $H_s$ 消去所有闭键表，包括常量。因此每站也消去闭键表。

为得 (2)，可补齐全部 $q$。在粗边长 $n$ 的环面上，先将 $w$ 换为 $w_0=D^*\Delta_+^{-1}Dw$，逆在常量取零。由逐频正交投影，$D w_0=D w$ 且 $\|w_0\|_2\le Cn\|Dw\|_2$。选 $r=\lfloor n/5\rfloor$，有 $r\ge2R$。对每个 $q$，用 $w_0$ 的径向路径积分在 $B_r(q)$ 上作实规范变换，路径积分在外部延零，所得全环面键表记作 $w^q$。其与 $L_qw$ 在 $B_R(q)$ 的内部键上一致，且 $(w^q,H_{s,q} w^q)=(w,H_{s,q}w)$。在 $B_r(q)$ 内部，$w^q$ 的指数加权平方和仍由 (5) 控制。盒边和外部只用 $\|w^q\|_\infty\le C n\|w_0\|_2$。故取核速率以下的固定 $\alpha>0$，有
$$
 \sum_{q,b}e^{-\alpha d(q,b)}
           (|w_b^q|^2+|(L_qw)_b|^2)
        \le C\|Dw\|_2^2 .
$$
其中盒边和外部的代价至多 $C n^{10}e^{-c n}\|Dw\|_2^2$。比较两个二次型时，发生差别的一槽距 $q$ 至少 $R-1$。从指数核中先取出 $e^{-c R}$，再以余下权及上式求和即得 (2)。此处保留了旋度范数，因而比较不随测试长度增大而失效。

## 带路径的混合导数

设 $U_1=S-M^{\rm f}$，$E=\partial^2 U_1$，$J(w)=\partial U_1[w]$。这里 $U_1$ 是作用的余项。令 $J_0$ 为实二维平面的正向四分之一转动，$T_{xy}$ 也按二维旋转读。以下 $b,b'$ 表键，$x,y,z$ 表站点，$d(b,x)$ 用起点。由逐站局部界可得
$$
        |E_{bb'}|\le C e^{-c d(b,b')}(1+[|Z|^2]_{b^-}).            \tag{6}
$$
更重要的是，对外延零的标量变分 $v$ 有
$$
 \begin{aligned}
  \partial_Z J(w)[v]
    &=\sum_{b,x,y} c_{bxy}w_b\,v_x^{\mathsf T}J_0 T_{xy}Z_y
                                 +\mathcal R(w,v),\\
  |c_{bxy}|&\le C e^{-c(d(b,x)+d(b,y))},\qquad
       \sum_x\sum_{b\parallel e_i} c_{bxy}=0\quad(\forall i,y),\\
  |\mathcal R(w,v)|&\le
    C\sum_{b,x,y,z}e^{-c(d(b,x)+d(b,y)+d(b,z))}
        |w_b|\,|v_x|\,|Z_y|\,(g|X_z|+g^2\ell^{2p}).
 \end{aligned}                                                     \tag{7}
$$
系数 $c_{bxy}$ 为实数，在**全环面**定义。即使 $\mathcal Q$ 只是部分站点，上式也不需附加边界系数。

证明如下。在一个中心 $q$ 处，记 $a^q_x(w)=\int_{q\to\phi_q x}w$。角变化时 $Z^q_x,v^q_x$ 同乘 $e^{it a^q_x(w)}$，$A^q$ 加 $t L_qw$。一次求导在原角或径向路径上各带一个有界系数的线性和，长度至多 $C(1+d(q,x))$，每个所读键到 $q$ 的距离至多 $d(q,x)+1$。二次导数同样只多出固定次的距离因子。用[未折叠的局部界 (7)–(8)](action.md#局部导数与纯角项)及[折叠后的求和 (3)](curvature.md#折叠路径与加权求和)，每一阶的径向路径及折后位置仍带统一指数尾。具体地，先按原指标的最大距离 $l$ 分层，路径和复制项的数目至多 $C(1+l)^C$，每个输出指标距 $q$ 至多 $l+1$，用原指数的一半支付这些因子，再把最大距离换成距离和的固定倍数。零标量时，纯角余项只有 $W_q(0,A^q)$，它的角导数与 $B$ 无关。含标量的部分至少有两个 $Z$ 因子，因标量反号和积分余项。由 $2|Z_xZ_y|\le |Z_x|^2+|Z_y|^2$ 得 (6)。

再写
$$
       K_q(A)=D_Y^2(\mathcal E_q+g^2W_q)(0,A).
$$
用 $J_q$ 表角导数中来自中心 $q$ 的一项。$\partial_Z J_q(w)[v]$ 在标量一次的部分是
$$
   \left.\frac{d}{dt}\right|_{0}
   \left(e^{it a^q(w)}v^q,\,
         K_q(A^q+t L_qw)\,e^{it a^q(w)} Z^q\right)_{\mathbb R}.
                                                                  \tag{8}
$$
较高次部分留一枚 $Z$ 后至少再有两枚 $gZ$，代价如 (7) 中的 $g^2\ell^{2p}$。确实对 $Y$ 的四阶导数以及再加一枚角的导数都用[局部类界 (7)](action.md#局部导数与纯角项)，并用 $(1+B)g^2\le1$。

在 (8) 的 $K_q$ 与其导数中把背景 $A^q$ 置零。每个差多一枚径向角，展开成面主值和即给 (7) 的 $g|X_z|$。余下的平坦 $K_q(0)$ 是实对称核，角一次导数是纯虚 Hermite 核。两类贡献在端点经过折叠后均为实数乘 $v_x^{\mathsf T}J_0 P_{qx}^{-1}P_{qy}Z_y$。将经过中心的输运改为 $T_{xy}$，两条路径在 $B_R(q)$ 内，按[换路所用的局部填充](curvature.md#折叠路径与加权求和)直接估相位差，同样给 $g|X_z|$。这次只取一次小量即可。各个相位和旋转矩阵彼此交换。

所得系数只由全平坦背景的两标量一角导数决定。可先在全部中心上定义它们，因为 $q\notin\mathcal Q$ 的折叠站项对 $v$ 恒为零。对全环面求和的 $c_{bxy}$ 平移协变。它在 $x,y$ 下反对称，因两标量槽为同一实 Hessian 的两个变量，而 $J_0$ 为反对称矩阵。固定键方向先对其所有起点求和，得到平移不变的反对称核，每列之和为零。这证明了 (7) 的消去式。$Z$ 在读数区之外延零不会影响原配对。

## 协变范数与指数权

对内区的向量定义
$$
            \|v\|_\mu^2=\|D_Uv\|_2^2+\mu^2\|v\|_2^2
$$
及其对偶范数 $\|\cdot\|_{\mu,*}$。在协方差和导数中按实二维坐标计算，复参数只作多线性延拓。给 $W$ 以站点权 $e^{\omega_x}$，$\|D\omega\|_\infty\le c_0\mu$，则
$$
 |\operatorname{Cov}_\pi(F,G)|
 \le C\big(\mathbb E_\pi\|W\partial_Z F\|_{\mu,*}^2\big)^{1/2}
       \big(\mathbb E_\pi\|W^{-1}\partial_Z G\|_{\mu,*}^2\big)^{1/2}.
                                                                  \tag{9}
$$
[指数权的协方差证明](../current/shield.md#带指数权的协方差)原样适用。事实上令 $M=D^2_{ZZ}S$，$WMW^{-1}$ 的对称部分与 $M$ 的差只给 $(\cosh(\omega_x-\omega_y)-1)M_{xy}$。由[折叠核 (4) 与加权二阶矩](curvature.md#折叠路径与加权求和)，它在 $\ell^2$ 的算子范数至多 $C c_0^2\mu^2$，取 $c_0$ 小即可保留协变范数的下界。其余 Neumann 分部积分只对标量积分坐标求导，空间站点集合的拓扑无关。

若 $r$ 为任一周期位移，曲率满足
$$
       g^2\sum_x |X_{x+r}|^2|v_x|^2
                        \le C(1+d(0,r))^2\|v\|_\mu^2 .             \tag{10}
$$
在原位置用曲率块平均和 $|v|$ 的块 Poincaré 估计，与[强凸性证明](curvature.md#逐站-hessian-的比较)相同。在平移位置用 $|v_x|^2\le 2|v_{x+r}|^2+2(|v_x|-|v_{x+r}|)^2$，差项按 $\|X\|_\infty^2$ 和 $|v|$ 的普通梯度支付即可。即使平移到冻结区也只用点上界。

给 $\delta>0$，置 $w_\zeta(b)=\chi_b e^{\zeta f(b^-)}$，$|\zeta|\le c_1\mu/\delta$，$\omega_x=-(\operatorname{Re}\zeta)f(x)$，则
$$
              \|W\partial_Z J(w_\zeta)\|_{\mu,*}
                               \le C\mathcal A(\chi;Z)^{1/2}.       \tag{11}
$$
用 $v$ 配对时，(7) 各项多出的指数模至多 $e^{C c_1\mu d(b,x)}$。余项按固定偏移求和，令 $y$ 为基点，$b=(y+r_1,i)$，$x=y+r_2$，$z=y+r_3$。Cauchy–Schwarz 的两个因子是
$$
      \left(\sum_y|\chi_b|^2|Z_y|^2\right)^{1/2},\qquad
      \left(\sum_y|v_x|^2(g|X_z|+g^2\ell^{2p})^2\right)^{1/2}.
$$
第二项用 (10) 及 $g^2\ell^{2p}\le\mu$，只多固定多项式的位移因子。第一项乘足够小速率的负指数 $e^{-c'd(0,r_1)}$ 即受 $\mathcal A(\chi;Z)^{1/2}$ 控制，选其定义中的卷积速率足够小。所有偏移都能按剩下的指数求和。

首项中将 $v_x$ 先输运到 $y$，按 $y,i$ 分组，用 (7) 从 $\chi_b e^{\zeta f(b^-)+\omega_x}T_{yx}v_x$ 减去 $\chi_{y,i}e^{i(\operatorname{Im}\zeta)f(y)}v_y$。差的绝对值至多
$$
 C e^{C c_1\mu d(b,x)}\left(
  |\chi_b|\,|T_{yx}v_x-v_y|+
  |\chi_b|\,\mu(d(b,y)+d(x,y))|v_y|+
  |\chi_b-\chi_{y,i}|\,|v_y|\right).                               \tag{12}
$$
第一项对固定偏移用协变差分，路径上各键出现的次数至多是位移长度的固定多项式。第二项用质量范数。最后一项沿 $y$ 至 $b^-$ 的最短路取 $\nabla\chi$ 的和，$v_y$ 的二阶范数付 $\mu^{-1}$。与余项相同的加权 Cauchy–Schwarz 给出的正是 $\mathcal A$ 中 $\mu^{-2}|\nabla\chi|^2$ 的平方根。故得 (11)，无须 $\chi$ 本身缓变。

## 梯度相消

条件积分的积分域固定，求导给
$$
 \mathcal K(w,w')=\mathbb E_\pi E[w,w']-
                            \operatorname{Cov}_\pi(J(w),J(w')) .
$$
经典纯角项与 $Z$ 无关。由 (6)、(9)、(11)，整个上述复盘内
$$
     |\mathcal K(\chi e^{\zeta f},\chi' e^{-\zeta f})|
       \le C\big(\mathbb E_\pi\mathcal A(\chi;Z)
                        \mathbb E_\pi\mathcal A(\chi';Z)\big)^{1/2}.
$$
确实 (6) 中剩下 $\exp(\operatorname{Re}\zeta(f(b^-)-f(b'^-)))$，由指数尾支付，两槽用相应行和及 Cauchy–Schwarz。协方差项在第二槽取逆权。令 $\zeta=0$ 得 (3)。

按[径向规范在站点变换下的协变性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L57-L61)，$U\mapsto U e^{itD\lambda}$、$Z\mapsto e^{-it\lambda}Z$ 时，每个折叠站项的角不变，两标量只受该中心的共同相位变换。故每站作用不变。取 $\lambda$ 在所有冻结非零标量处为零，内部圆盘及惩罚均保持，换元得 $\Psi$ 沿该方向恒定，$M^{\rm f}$ 亦同。对另一角方向求导即 $\mathcal K(D\lambda,w)=0$。

取 $\chi'=\chi=D\lambda$。上述全纯函数在零处的二次系数正是 $\mathcal K(\chi,f^2\chi)-\mathcal K(f\chi,f\chi)=-\mathcal K(f\chi,f\chi)$。以 $c_1\mu/\delta$ 为半径作 Cauchy 估计，得到 (4)。$\delta=0$ 时直接由相消成立。证明从未复化背景键，只在测试槽使用了复参数。
