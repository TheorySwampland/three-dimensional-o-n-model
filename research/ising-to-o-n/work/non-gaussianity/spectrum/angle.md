# 两个独立的推进排除二荷三点的最后一个角模

**研究稿，待复核。** 取[二荷质量谱](charge.md)的临界自由 XY、W、合格条件 (1)，把范围扩大到
$$
                         0<\lambda<3/2,\qquad \rho=3/2+\lambda<3.
$$
对任一这样的半径列，仍可同时取两种荷的全部分离读数极限。对分离三点有
$$
 \boxed{\quad
    H(u,v)=\langle U(0)\bar Z(u)\bar Z(v)\rangle
      =J(|u|,|v|)=\iint B(m,n)Y_m(|u|)Y_n(|v|)\,d\mu(m)d\mu(n).
       \quad}                                                       \tag{1}
$$
$G(r)=\int Y_m(r)d\mu(m)$ 为磁二点，$Y_m(r)=e^{-mr}/r$。$B$ 实对称，仍满足[条件负定性 (3)](charge.md)。两磁粒子上的投影二点 $K_{\rm mag}$ 仍是该文的正质量谱，系数为
$$
              \frac12\iint_{m+n\le M}|B(m,n)|^2d\mu(m)d\mu(n).
$$
$K-K_{\rm mag}$ 在各坐标反射空间有非负联合能量动量谱。当 $\lambda<1$ 时 $K$ 也径向，故仍有该文的质量谱下界。$\lambda\ge1$ 时这里没有证明 $K$ 本身径向；也未把[二次交换](commute.md)中的 $\lambda$ 范围扩大。

## 只剩一阶角项

由[较快衰减的壳比较 (3)](../../embedding/association/residence-power.md)及[分离解析图](../../embedding/association/harmonic-array.md#解析图)，固定倍率及分离解析性仍适用，$G(t)\lesssim t^{-\rho}$、$K(te_0)\lesssim t^{-2\rho}$ 对 $0<t\le1$ 成立。按[二荷质量谱的分离证明](charge.md#只用一荷和二荷取得分离核)，只需 $G$ 的短距幂小于四即可得到 $G$ 径向及其正谱。若 $2\rho<5$，则[角阶与额外一维 (2)](../../embedding/association/harmonic-spin.md)还给 $K$ 径向。

对三点的**共同**空间旋转，该分离证明只用 $\sqrt{K(2\delta e_0)}$ 的上界。因此虚转角上的增长至多 $C e^{\rho |b|}$，由 $\rho<4$ 仍可用立方对称性消掉所有非零共同角模。反射向量表示亦保留。对两根同号磁腿的相对夹角 $\alpha$，沿[同半径的复夹角和 Fourier 证明](../../embedding/association/harmonic-radial.md#角-fourier-系数)，有
$$
       f(\alpha)=a_0-\sum_{l\ge1}a_l\cos(l\alpha),\quad a_l\ge0,
               \qquad |f(2{\rm i}b)|\le C_r e^{\rho b}\quad (b\ge0).
$$
同号连续对角和系数符号只用磁 Wick 及带根稳定性。沿正实射线延拓非负系数的幂级数，仍得每个 $a_l\cosh(2lb)\le a_0-f(2{\rm i}b)$。所以至多留下 $l=1$。这一步若只用一条复角线，不能在 $\rho\ge2$ 时排除它。

因而在半径 $r$ 的球面上，$H$ 对任意两点只含常数及单位方向的内积。任一在该球面上总质量与向量一阶矩均为零的有限实带号表，落在关于 $G$ 的条件负定子空间，且其二次型为零。与该子空间任何表的双线性配对也为零。对任意点 $v$，从 $\delta_v$ 中减去球面上一点的适当倍数使之落在该子空间，减去项自身的配对已为零。故即使 $v$ 不在同球面，$H(\cdot,v)$ 在该球面也只能是方向的仿射函数。两槽分别如此，再用共同旋转，得到
$$
             H(u,v)=J(r,s)+L(r,s)\,\frac{u\cdot v}{rs},
                       \qquad r=|u|,\quad s=|v| .                   \tag{2}
$$
两个系数在正半径上均实解析，可在两组不同的固定夹角处求出。

## 一次相反方向的双推进

使用[投影系数的证明](charge.md#投影在两个质量上的系数)中尚未使用分别径向性的步骤。记 $P=(E,p_1,p_2)$ 为单磁腿前锥动量，测度 $d\sigma(P)=d\mu(m)d^2p/(2\pi E_m(p))$，$m^2=E^2-|p|^2$。两腿联合测度 $\Sigma=\sigma\otimes\sigma$ 在两份独立的洛伦兹群下不变。存在 $F(P,Q)$ 使 $H$ 是 $F\,d\Sigma$ 的双 Fourier–Laplace 变换，且 $M\ge1$ 时
$$
    \int_{E_P,E_Q\le M}|F|^2d\Sigma
         \le C K(M^{-1}e_0)\le C' M^{2\rho}.                       \tag{3}
$$
确实反射深度取 $1/(2M)$，两份指数阻尼在此区域内均离零，直接用[反射表示 (5)](charge.md#只用一荷和二荷取得分离核)。

对未来类时向量 $\xi=(t,x_1,x_2)$，写 $\xi\cdot_L P=tE-x\cdot p$，$a(\xi)=t+x_1,\ b(\xi)=t-x_1,\ z(\xi)=x_2$。将欧氏 $u,v$ 的横坐标分别取为 $-{\rm i}x,-{\rm i}y$，以 $\eta=(s_0,y)$ 表示第二个未来类时向量。(2) 给
$$
 \mathcal L F(\xi,\eta)=\int e^{-\xi\cdot_L P-\eta\cdot_L Q} F\,d\Sigma
        =J(r,s)+\frac{L(r,s)}{rs}\,\xi\cdot_L\eta ,
                                                                    \tag{4}
$$
其中 $r=\sqrt{\xi\cdot_L\xi},\ s=\sqrt{\eta\cdot_L\eta}$。先在两个时间轴附近作解析延拓即可，整个未来类时域两侧实解析，左侧由 (3) 及谱锥控制。

在 $(a,b,z)$ 坐标置
$$
 \begin{aligned}
     D_h(a,b,z)&=(ha,h^{-1}b,z)\quad (h>0),\\
     N_j(a,b,z)&=(a,b+2jz+j^2a,z+ja).
 \end{aligned}
$$
令 $\widetilde N_j$ 为交换 $a,b$ 后对应的变换。这些都保持前锥及洛伦兹型。由 (4)，
$$
  \mathcal L F(D_h\xi,D_{1/h}\eta)
         =h^2 F_+^\#(\xi,\eta)+F_0^\#(\xi,\eta)+h^{-2}F_-^\#(\xi,\eta),
          \qquad F_+^\#=\frac{L(r,s)}{2rs}a(\xi)b(\eta).
$$
左侧即 $F(D_hP,D_{1/h}Q)$ 的双变换。取三个固定且不同的 $h$ 解线性方程，得到局部平方可积系数 $F_+$，满足 $\mathcal L F_+=F_+^\#$，并且 (3) 对 $F_+$ 仍成立，常数可变。由变换唯一性，
$$
 \begin{aligned}
    F_+(D_h P,D_{1/h} Q)&=h^2 F_+(P,Q),\\
    F_+(N_j P,\widetilde N_k Q)&=F_+(P,Q)
 \end{aligned}                                                       \tag{5}
$$
对每组固定参数几乎处处成立。确实对偶参数的第一根 $a$ 与第二根 $b$ 在相应的零向旋转下都不变。这里 $F_+$ 本身可以带符号。

## 两个横向自由度

若 $L$ 非零，则 $F_+\ne0$。取紧集 $E$ 使 $\int_E|F_+|^2d\Sigma>0$，并令其上 $a(P),b(Q)$ 均有正下界，$z(P)/a(P),z(Q)/b(Q)$ 各落在长度小于一的区间内。这可按可数分块实现，因为 $a(P)=0$ 或 $b(Q)=0$ 在磁质量壳测度下都是零集，即使有无质量原子。

对正整数 $h$ 取 $1\le j,k\le h$，先对 $E$ 作 $(N_j,\widetilde N_k)$，再作 $(D_h,D_{1/h})$。这 $h^2$ 个像互不相交，因在最后的共同变换以前，上述两个比值分别平移整数 $j,k$。且两个末能量均至多为 $C_E h$，第一根的至多二次增长落在 $b$ 上，第二根落在 $a$ 上，分别被最后的推进除以 $h$。每个像上的平方积分由 (5) 恰为 $h^4\int_E|F_+|^2d\Sigma$。故
$$
       \int_{E_P,E_Q\le C_Eh}|F_+|^2d\Sigma
                                     \ge h^6 \int_E|F_+|^2d\Sigma .
$$
这与 $2\rho<6$ 及 (3) 矛盾。因此 $L=0$。

余下直接用[投影系数](charge.md#投影在两个质量上的系数)的独立推进证明 $F=B(m,n)$，从而得到 (1) 及投影质量谱。即使 $K$ 自身尚未证明径向，正交投影余项在同一个时间轴上仍有非负联合谱。该论证把[单个标量核的横向平移](../../embedding/association/harmonic-spin.md#横向平移多出一维)用在两根磁腿的联合投影上。多出的两维恰好让允许范围延至全部 $\lambda<3/2$。

## 无纯接触时任意子列的时间谱

若 W 成立且无纯接触子列，[荷比传递](transfer.md#普通二点与荷二的区间比较)给某个 $\rho<3$ 使 $b(l)/b(R)\lesssim(R/l)^\rho$ 对所有 $l\le R$ 成立。可增大 $\rho$ 使其大于 $3/2$。因此本页适用于**每一列半径**上的分离极限。若半径不取二进值，可在下邻二进半径使用固定倍数比较后再改变读数单位。令 $\tau$ 为沿时间轴的二荷能量谱，即
$$
              K(te_0)=\int_{[0,\infty)}e^{-tE}d\tau(E).
$$
则有
$$
 \boxed{\qquad d\tau(E)\ge c E\,\mu([0,E])^2\,dE,\qquad
                     \tau([0,E])\asymp E^2\mu([0,E])^2
                          \qquad(E>0).\qquad}                       \tag{6}
$$
这里的 $E$ 为能量，故与[质量谱下界 (4)](charge.md#无纯接触时的全尺度比较)相差一重积分。具体地，该处的估计只用 $K(te_0)\asymp G(t)^2$、$J(t,t)\gtrsim G(t)^2$ 及 $G(t/2)\lesssim G(t)$，故对投影质量谱仍有 $d\nu_{\rm mag}(M)\ge c\mu([0,M])^2dM$。由于 $Y_M(t)=\int_M^\infty e^{-tE}dE$，在 $[E/2,E]$ 积分这个下界，再用 $\mu([0,E])\asymp E^{-1}G(1/E)$ 的倍增，得投影时间谱的相同下界。余项为正谱。再积分一次给 (6) 的累计下界，上界用 $\tau([0,E])\le e K(e_0/E)$ 即得。

若某个这样的子列有非径向 $K$，则由[角阶下界 (1)](../../embedding/association/harmonic-spin.md)必有 $K(te_0)\gtrsim t^{-5}$ 在所有充分小的 $t$ 成立，故 $G(t)\gtrsim t^{-5/2}$。特别，当普通二点和向内增长指数能取为大于 $1/2$ 的数时，每个上述子列都有径向 $K$ 及完整的质量谱下界。
