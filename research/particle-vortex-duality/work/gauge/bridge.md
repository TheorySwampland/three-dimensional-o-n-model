# 有限程规范涨落与标记回路的自能

**研究推导，待复核。** 本页与[回路占时](occupation.md)、[符号链](chain.md)一起加强[固定格距的磁通响应阈值](coulomb.md#正响应的阈值)。始终保留实面高斯和整数闭条件，先在固定格距做热力学极限。写 $g=e\sqrt\epsilon$，$\kappa>0$ 固定，站点变量 $y_x=\rho_x^2$，总裸标量质量为 $m_{\rm b}^2=-2ag^2$。吸收跳跃对角后站权为
$$
                 e^{-(3-ag^2)y_x-\kappa g^2 y_x^2}dy_x .
$$
$\mathcal L$ 是单位格正 Laplace 算子，符号 $\Lambda(p)=4\sum_i\sin^2(p_i/2)$，$G_*=\int\Lambda(p)^{-1}d^3p/(2\pi)^3$，动量积分均在第一 Brillouin 区。目标是任取
$$
              0<a<a_*=(8\kappa+1)G_* ,                             \tag{1}
$$
当 $g$ 充分小时，对[横向协方差](coulomb.md#未耦合标量的比较)给 $(1+C_a g)^{-1}$ 的下界。取更小的 $a$ 由[质量序](order.md#有限环面)自动得到。$a$ 必须先于 $g$ 选定。

## 每条边的有限程协方差

固定正整数 $R$，令
$$
      C=C_R=\frac1{12}\sum_{s=0}^{R-1}(I-\mathcal L/12)^s,\qquad
      c_R=C_R(0,0) .
$$
$C$ 在三种同向键上各自作用，互相独立。$c_R$ 取无限格值。$C$ 对每个固定 $R$ 一致正定且有界，作用距离至多 $R$，$\Lambda\widehat C\le1$，$c_R\uparrow G_*$。大环面用同一多项式。

给未耦合标量的角配分 $Z_{\rm s}$ 加独立实键高斯 $B$，协方差 $C$，写
$$
   Z_R(b)=\mathbb E_B Z_{\rm s}(b+gB),\qquad
        z_R(b)=Z_R(b)/Z_R(0).
$$
$z_R$ 是一份整数流特征函数，原标量流权多出 $\exp[-g^2(I,C I)/2]$。协方差记为 $\Gamma_R(v)$。原模型的特征函数与协方差 $z_g,\Gamma_g$ 满足
$$
           z_g(v)\ge z_R(v),\qquad
                     \Gamma_g(v)\le\Gamma_R(v) .                   \tag{2}
$$

**证明。** 在两副本中将实高斯作和差分解，$B=B_1+B_2,\ B'=B_1-B_2$，其中 $B_1,B_2$ 独立且各协方差 $C/2$。所以[角源和差不等式](coulomb.md#未耦合标量的比较)仍给
$z_R(b+v)z_R(b-v)\ge z_R(b)^2 z_R(v)^2$。另一方面，纯规范的键角边缘是 $gB$ 与一份独立对称键角的和，均按模 $2\pi$。为说明这一点，按[实面高斯的周期分解](../diagonal/variation.md#正整数流表示)先抽取整数周期，再在恰当二形式上加协方差 $g^2P_{\rm ex}$ 的高斯，最后取给定曲率的均匀平坦角纤维。因 $d C d^*\preceq P_{\rm ex}$，该恰当高斯可分出 $g\,dB$。剩余曲率用对应平坦角纤维提升，独立于 $B$，加回 $gB$ 后仍是正确的均匀纤维。这里 $P_{\rm ex}$ 仅指有限格恰当面空间的正交投影，周期另计。对剩余角及其反号作算术几何平均即得 (2)，不需舍去任何绕数。

## 标记有向圈的强度

沿[有根回路表示](coulomb.md#闭游走的充分条件)，每条有向圈 $\gamma$ 记有向键次数差为 $j_\gamma$。设从实际的 $Z_R(0)$ 圈气体中依次标记 $k$ 条互异的圈，允许形状与位置完全相同，按圈的编号区分。则它们的阶乘矩强度相对
$$
            \prod_{i=1}^k\frac{6^{-l_i}}{l_i}
$$
的密度为下式，其中 $l_i$ 为各圈步数。给每一步出发点配独立均值 $1/3$ 的指数时间 $\tau$，令 $L_x$ 为在 $x$ 的总时间，$T=\sum_x L_x$，$j=\sum_i j_{\gamma_i}$。写 $\mathbb E_R$ 为 $Z_R(0)$ 的正场积分，含 $B$ 及复标量 $\phi$，$\rho_x=|\phi_x|$。则密度为
$$
 \boxed{\quad
 H(\gamma_1,\ldots,\gamma_k)
   =\mathbb E_\tau\mathbb E_R\!
       \exp\!\left[
          ag^2T-\kappa g^2\sum_x L_x^2
           -2\kappa g^2\sum_x L_x\rho_x^2+i g(j,B)
       \right]\ \ge0 .
 \quad}                                                            \tag{3}
$$
$\mathbb E_R$ 中未额外标记任何圈。

确实给站点 $x$ 留下 $n$ 次未标记访问，标记圈访问 $m$ 次。令
$W(y)=\exp[-(3-ag^2)y-\kappa g^2y^2]$。占时恒等式是
$$
 \frac1{(n+m)!}\int_0^\infty u^{n+m}W(u)\,du
   =\frac1{n!}\int_{y,\tau_i\ge0} y^n W(y+\tau_1+\cdots+\tau_m)
                                            \,dy\prod_{i=1}^m d\tau_i .
$$
它由单纯形截面给出。每个 $\tau_i$ 提出因子 $\frac13(3e^{-3\tau_i}d\tau_i)$，故每步原来的 $1/2$ 变为 $1/6$。未标记的标量回路重新求和，得到原正场积分，所加真实站点质量与标记角相位正是 (3)。同形圈也按阶乘强度而非普通幂计数。非负性可在全部圈都展开后作 $B$ 的高斯积分看出。逐项绝对积分可先把角相位取模，回到有限图无背景的四次势配分及有穷阶插入。

## 一段随机游走的条件方差

暂回到无限格，$S_0=0$ 的均匀近邻游走走 $D$ 步，照 (3) 配独立指数时间，记本段的键流与时间表为 $j,L$。给定终点 $S_D=z$，置
$$
 \begin{aligned}
 {\cal J}_D(z)
    &=\mathbb E[(j,Cj)\mid z]
             -(\mathbb E[j\mid z],C\mathbb E[j\mid z]),\\
 {\cal U}_D(z)
    &=\mathbb E[\|L\|_2^2\mid z]-\|\mathbb E[L\mid z]\|_2^2,\\
       F_D(z)&=\frac{4\kappa G_*D}{3}
                      +\tfrac12{\cal J}_D(z)+\kappa{\cal U}_D(z).
 \end{aligned}                                                     \tag{4}
$$
对固定 $D,R$，$F_D$ 非负有界且关于 $z$ 偶。在[占时估计](occupation.md)中，第一项来自真空模平方的下界，后两项控制标记圈自身的规范与标量涨落。有
$$
 \boxed{\quad
  \frac1D\mathbb E{\cal J}_D(S_D)\to\frac23 c_R,\qquad
  \frac1D\mathbb E{\cal U}_D(S_D)\to\frac43 G_*,\qquad
  \frac3D\mathbb E F_D(S_D)\to8\kappa G_*+c_R .
 \quad}                                                            \tag{5}
$$

**未条件化时。** 在动量 $p$ 处将键取在中点。正交于 $(\sin(p_i/2))_i$ 的任一单位向量 $u$ 读到的 $j$ 是鞅差之和，因为一步 $\xi$ 的条件均值中
$\mathbb E[(u\cdot\xi)e^{ip\cdot\xi/2}]=0$。每步模方期望为 $1/3$，故两横向分量贡献 $2Dc_R/3$。纵向分量只读端点差，其平方至多 $4/\Lambda(p)$，按 $\widehat C(p)$ 加权后可积，给 $O_R(1)$。因此 $\mathbb E(j,Cj)/D\to2c_R/3$。又记 $p_n(x)=\mathbb P_0(S_n=x)$，则
$$
   D^{-1}\mathbb E\|L\|^2
     =\frac29\left(1+\sum_{k=1}^{D-1}(1-k/D)p_k(0)\right)
        \longrightarrow\frac29\sum_{k\ge0}p_k(0)=\frac43G_* .
$$
这里 $\sum p_k(0)=6G_*$，可从几何级数 Abel 求和及 Fourier 表达得到。

**扣去条件均值。** 对固定 $A>0$，只看 $|z|\le A\sqrt D$ 的可达点。此时 $p_D(z)\ge c_A D^{-3/2}$，且 $\sup_x p_m(x)\le C(1+m)^{-3/2}$。为记清周期性，在 $\widehat p_1=\sum_i\cos p_i/3$ 的绝对值达一的两点附近分别按 $p=p_*+v/\sqrt D$ 换元，去掉常符号后幂次趋 $e^{-|v|^2/6}$ 且有可积高斯控制，外部指数小。反演误差对 $z$ 一致，两点在可达奇偶类上同号相加，得所述界。

由桥前后半段与这些核界，条件平均的到访次数被
$$
       C_A\sum_{0\le k\le D}(p_k(x)+p_k(x-z))
$$
控制。其平方和至多 $C_A\sum_{i,j\le D}p_{i+j}(0)=O_A(\sqrt D)$。同一界控制条件平均 $L$ 及 $j$ 的平方和，后者允许把邻点到访一起计入。尾部 $|S_D|>A\sqrt D$ 用 Cauchy–Schwarz。若 $N_x$ 是步列的出发次数，则
$\sum N_x^2=\sum_{i<D}N_{S_i}$，每个 $N_{S_i}$ 的二次矩一致有界，因为步列向前、向后各由一次暂态游走的总回访次数控制，该次数有几何尾。于是
$$
       \mathbb E\left[(j,Cj)^2+\|L\|_2^4\right]\le C_R D^2 ;
$$
时间表一项对给定步列用 Gamma 四次矩即可。除以 $D$ 后尾部对条件均值平方的贡献至多 $C_R/A$。先送 $D\to\infty$，再送 $A\to\infty$，即得 (5)。

因此可先选固定 $R$，再选充分大的固定奇数 $D$，使
$$
              \mathbb E F_D(S_D)>aD/3 .
\tag{6}
$$
这里保留了桥内的真实面相位涨落。若只对 (3) 的最后一项直接取模，(6) 会少掉 $c_R$ 所给的规范位移。
