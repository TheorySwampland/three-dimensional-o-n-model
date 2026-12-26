# 整数弦及有限宽度直管的共同正积分

**研究推导，待复核。** 本页准备[分离直管判据](path.md#配分比的判据)的格点比较。宽度 $\rho=d5^{-l}$，格距 $\epsilon=d5^{-N}$，先在固定 $\rho$ 下用 $N>l$ 的共同容许环面取热力学极限，再送 $N\to\infty$，最后送 $l\to\infty$。质量先取普通 GG 配平点。允许固定有限条互有严格正距离的有向直线段 $\Gamma_\alpha$，长度、距离均不随 $\rho$ 变。每一条可选择整数弦或实管。

## 面表

按[软标量 Maxwell 原格](../lattice/maxwell.md#有限环面和方向)的约定，$D$ 是原格外差分，$\mathcal R=*D$，$\partial$ 是对偶格净流出。格表范数均取计数测度。将所选对偶边表之和写成 $s=s^{\rm p}+s^{\rm r}$，定义如下。

* 整数弦用沿直线的一条格点阶梯路，端点取最近对偶站，$\partial s^{\rm p}=q^{\rm p}$。可逐次过格面时连接两盒的中心，重合时按固定次序分开。路在原段 $C\epsilon$ 内，在任意半径 $r\ge\epsilon$ 球中长至多 $C r$。
* 实管在每份对偶边上取[连续管 (1)](path.md#同一条路的两种读法)穿对应正向原格面的实通量。因而 $\partial s^{\rm r}$ 是 $q_\rho$ 在各立方上的积分。$\epsilon^{-2}s^{\rm r}$ 的胞常数代表对固定 $\rho$ 在 $L^2$ 中收敛到 $s_\rho$ 之和。对任意一份管有
  $$
      |\nabla_{\rm lat}^m s^{\rm r}|\le C_m(\epsilon/\rho)^{2+m},
        \qquad \operatorname{supp}s^{\rm r}\subset
                               \{\operatorname{dist}(x,\Gamma)\le C\rho\}.
                                                                    \tag{1}
  $$
  $\nabla_{\rm lat}$ 表任意一步差。末式在固定次差分时允许扩大固定倍数。

每个分量只读相应线段。对每条选光滑物理截断 $\chi$，在含该段固定邻域处为一，支在较大的互不相交邻域。先在无限格取
$$
   A_N^\alpha=\chi_\alpha(-2\pi\mathcal R^*G_{\rm lat}s^\alpha),
   \qquad A_N=\sum_\alpha A_N^\alpha,\qquad
   F= D A_N+2\pi *^{-1}s,\quad f=D^*F,                              \tag{2}
$$
$G_{\rm lat}$ 在各分量为无限格 Green。将紧支表放入足够大的环面；$P_{\rm cl}$ 为到闭二形式的正交投影，包含调和部分。记 $g_j=e\sqrt{a_j}$，$a_j=d5^{-j}$，$\ell_j=-\log g_j$，$s_j=a_j/\epsilon$，$c=g_N^2/(4\pi^2)$。无下标 $s$ 只指对偶边表。

## 确切的正积分

记
$$
          H(s)=\mathbb E_{\rm vor}
                    \exp\{2\pi i(K,*P_{\rm cl}*^{-1}s)\}.
$$
$K$ 是有限环面正 Poisson 表中的整数边类。整数部分给去掉 Coulomb 项的角乘积，因
$2\pi(K,*P_{\rm cl}*^{-1}s^{\rm p})
       \equiv 2\pi(K,D_{\rm dual}G_n q^{\rm p})\pmod {2\pi}$，
$G_n$ 是环面均值零逆。实管部分正是 (3) 型的相位，Poisson 的 $B_N$ 取[物理相位单位](../lattice/phase.md#结论)。因此用 $H(s)$ 除以各分量单独的 $H(s^\alpha)$，前两次极限给[角交叉比 (3)](path.md#同一条路的两种读法)。这里点的定标完全消去；有实管时用源 $v_\rho$ 的胞面平均，不同于中心采样的误差按二阶范数趋零，确定项按点与实管分离取极限。

令 $U$ 为真空圆周键，$F^{\rm vac}$ 为真空真实面角，$Z_N$ 是细复标量，$K_{N,U}$ 为该圆周键的磁 Laplace。对任意上述表有正公式
$$
 \begin{aligned}
   H(s)&=\exp(-B_F)\ \mathbb E_0 e^{-D_N^{\rm true}},\\
   B_F&=\|P_{\rm cl}F\|_2^2/(2g_N^2),\\
   D_N^{\rm true}
       &=g_N^{-2}(F,F^{\rm vac})
                 +\tfrac12\operatorname{Re}
                    (Z_N,(K_{N,U e^{iA_N}}-K_{N,U})Z_N).
 \end{aligned}                                                       \tag{3}
$$
与[实联络正积分 (3)](../lattice/lifted.md#正积分)一样，将第一项实指数用 Poisson 配方，所得相位为 $i(K,*[P_{\rm cl}F-D A_N])$。此处对偶表可以全为实数，未把实表加到整数面变量上。

把真空按 (3) 改权后再作同一套无荷正增广，记为 $\mathbb Q_s$。底层未加 $F$ 的真面仍闭。反向变换为真实底层先把角加 $A_N$，整数面加 $*^{-1}s^{\rm p}$，主值折回时改相应的整数余量。于是新真面为
$$
                     F^{\rm vac}+F-2\pi *^{-1}s^{\rm r}.
$$
这是有荷 $q^{\rm p}$、再作一份实磁通倾斜的概率，倾斜恰为该新真面与 $-2\pi *^{-1}s^{\rm r}/g_N^2$ 的配对。故[带实倾斜的理想标量比较 (1)](../guard/charge.md#结论)对拉回后的理想标量逐字成立，固定的角差只多确定相位。此结论不付 $H(s)^{-1}$。

## 统一的几何界

以下单独对每段写。置 $b=0$ 于整数弦，$b=\rho$ 于实管，$d_\Gamma$ 表物理距离，$p_-,p_+$ 为两端点。实际弧度下有
$$
 \begin{aligned}
 |A_N(y)|&\le\frac{C\epsilon}{\epsilon+b+d_\Gamma(y)},\\
 |F(y)|&\le C\sum_{\pm}
                  \frac{\epsilon^2}{(\epsilon+b+|y-p_\pm|)^2},\\
 \|f\|_\infty&\le C\epsilon^3,\qquad
       \limsup_n B_F\le C .
 \end{aligned}                                                       \tag{4}
$$
$f$ 只支在物理截断带及一格内。任意边长 $s_j$ 格步的立方内有
$$
              \sum(|F|+|s|+|DA_N|)\le C s_j .                     \tag{5}
$$
证明用[格 Green 差分界](../gauge/green.md#粗协方差和插值)。
第一式把 $C(1+\operatorname{dist}_{\rm lat})^{-2}$ 沿阶梯路求和。实管时刻度大于 $b$ 的同一分壳仍适用，小于 $b$ 用 (1)。未截断的 $F$ 恰是散度 $\partial s$ 的 Coulomb 面乘 $2\pi$，故第二式由端点测度及同样的分壳得到。在截断带，$A_N$ 及一次、二次差分别至多 $C\epsilon,C\epsilon^2,C\epsilon^3$。最后一界用[紧支联络 (1)](../convex/pole.md#紧支的确定场)的同一外区平方和，$P_{\rm cl}$ 消去未截断的 Coulomb 面。由 (4) 和路径的球内长度即有 (5)。更具体地，任意固定尺度外的 $A_N/\epsilon$ 及定阶差分商，在先去格距后去管宽时有整数弦的同一极限，由外部 Green 差分渐近或按[格点至连续联络](../lattice/holonomy.md#两个连续函数的估计)逐段配对。$B_F$ 和各线性项亦有同一极限，因为只在截断带及其外配对，外部尾一致可积。

在[自由 Maxwell 提升 (4)](../convex/pole.md#自由-maxwell-提升与线性项)下取
$$
           l_j=s_j\mathcal B_j^* f,\qquad
                    L_j(B)=g_j^{-2}(l_j,B).
$$
$|l_j(x)|\le C a_j^3 e^{-c\,d_j(x,\operatorname{supp}f)}$，$D^*l_j=0$，沿用同页的证明。注意 (3) 的线性项只来自 $f$。实管内部的 $D^*D A_N$ 可以较大，量为 $-2\pi D^*(*^{-1}s^{\rm r})$，以后单独处理。

## 管的代价只需粗估

对 $q^{\rm p}$ 含 $k$ 枚互离单位点，固定足够小 $\rho$，有
$$
       \limsup_{N\to\infty}\limsup_{n\to\infty}
           \left| \log H(s)+ k\Delta_1\log(1/\epsilon)\right|
                            \le C(1+\rho^{-1}).                      \tag{6}
$$
取[实源的记号](translate.md#结论)。管相位即相应的 $W_{q^{\rm p}}(v)$，$v$ 为所有实管的 $-s_\rho/c_e$，按动能单位读取。$\|v\|_2=O(\rho^{-1})$。上界由[穿点实源](lowpass.md#结论)及无实管的分离点定标。下界用[真空方差的半凸性](../guard/compensate.md#记号和结论)的同一证明。具体由[实倾斜协方差](../gauge/duplicate.md#扇区与源)，在连续极限
$$
      F_{q^{\rm p}}(v)\ge
           \mathbb E_{q^{\rm p}}(Y_{q^{\rm p}},v)
                             -\tfrac12 A(v),\qquad
      A(v)=\|\Pi v\|_2^2-\mathbb E_0 (J/c_e,v)^2 .
$$
线性项由[真面二阶界](../guard/compensate.md#记号和结论)支付 $C/\rho$。由[高动量极化 (1)](../gauge/polarization.md#谱重)，$A(v)\le C\int |p|^{-1}|\widehat v(p)|^2\,d^3p$。单段沿第三轴时，$\widehat s_\rho$ 为一维区间的 Fourier 变换乘 $\widehat\eta(\rho p)$。以 $|p_\perp|^{-1}$ 作上界，先积横向给 $C/\rho$，再用一维 Plancherel。多段用二次型三角不等式即得 (6)。这条粗估不预设实管自项有极限。
