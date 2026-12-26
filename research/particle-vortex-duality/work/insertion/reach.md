# 有隙时按直径计数的单圈二次矩

**条件定理，研究推导待复核。** 三维最近邻零场 XY，假定 $\beta_\chi$ 的标准柱曲率一致有界。格距 $1/R$，取 $R\ge 2$，实际逆温 $0<b<\beta_\chi$ 满足
$$
                      R m_{\rm ax}(b)\ge m_0>0 .
$$
以下任意有限自由格点子图都可，普通边 $0\le J_e\le b$，可有缺边。以 $h\ge0$ 表额外纵场，包括部分点全钉角零的极限。各距离均用物理长度，格步差分写 $\Delta$。

在[单份配分的圈表](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)上，闭圈任选方向。加纵场时，按[场端计数](../../../ising-to-o-n/work/xy-cft/arm/wire.md#从原图到缩点)把场端开迹也列出，两端都计入其普通点。每条轨迹 $\gamma$ 记沿普通边的有向和为 $w_\gamma(B)$，$B$ 在场腿上取零。以 $\int d\nu_h$ 记对**所有轨迹的和**取期望。按轨迹独立翻向，实指数矩是 $\cosh(w_\gamma(B))$ 乘积的期望，所以
$$
    \operatorname{Var}_{J,h}(I,B)=\int w_\gamma(B)^2\,d\nu_h,\qquad
     1+\int(\cosh(w_\gamma(B))-1)\,d\nu_h
                           \le\mathbb E_{J,h} e^{(I,B)} .             \tag{1}
$$
实色版本在普通点按颜色配对，每条闭圈给二，开迹连接的两个场腿均为第一色。纯虚偏移沿迹相乘，分别给 $2\cosh w_\gamma,\cosh w_\gamma$。所以这里用于开迹的计数和用于单圈增压的计数可取同一规则。

## 远场触及的损失

设 $B$ 支在半径一的物理格盒，$R\|B\|_\infty+R^2\|\Delta B\|_\infty\le1$，按给定的全格延拓理解。则对 $d$ 充分大统一有
$$
 \boxed{\begin{aligned}
    \int_{\rm 开迹} w_\gamma(B)^2\,d\nu_h
         &\le C e^{-c d}
          &&(\operatorname{dist}(\operatorname{supp} h,\operatorname{supp}B)
                                                              \ge d),\\
    \int_{\operatorname{diam}\gamma\ge d}
                w_\gamma(B)^2\,d\nu_0
         &\le C e^{-c d}.
 \end{aligned}}                                                       \tag{2}
$$
常数可依赖 $m_0$。只约束带权二次矩，未假设巨圈总条数已有格距一致界。

为证第一式，取含 $B$ 的半径二格盒 $Q$。按[触及整盒的开迹数 (1)](../../../ising-to-o-n/work/xy-cft/arm/wire.md#记号与结论)，
$$
                 \int_{\rm 开迹}\mathbf1_{\gamma\cap Q\ne\varnothing}
                               \,d\nu_h\le T(Q,h)/2 ,
$$
其中 $T(Q,h)$ 为锁定 $Q$ 到同一角后与全部场之间的相对角曲率。只需非零 $B$。补全普通边并将全部场增至外壳全钉正，半径取 $d/2$。照[远端标签的曲率估计 (3)](threshold.md#壁上的远标签只付实际质量)，分成 $O(d^2)$ 片半径 $O(1)$ 的外壳片，每片与 $Q$ 接成各自的自由方向。两根方向的点积至多 $C\exp(-Rm_{\rm ax}(b)(d/2-C))$，由局部钉扎密度及一荷转移得到。此处 $d/2-C\ge d/4$，所以只需质量下界。每片的点积充分小后可用常数倍的点积上界曲率，得 $T(Q,h)\le C e^{-c d}$。补边与增场可在有限图作，锁住闭壳以后外部无关。

由 (1)、[远离正场的指数矩 (2)](guard.md#离正场有一段距离的小测试)，$\int w_\gamma(B)^4\,d\nu_h\le C$。对触及事件用 Cauchy 即得第一式。

为证第二式，把距 $Q$ 至少 $d/4$ 的全部点记作 $D$。每个直径至少 $d$ 且 $w_\gamma(B)\ne0$ 的圈必触 $D$。给 $D$ 各点加相同强度趋于无穷的正场。每条闭圈的期望计数随场增加不增，触及 $D$ 的闭圈逐条消失。确实按[抽闭圈后的真空比](../../../ising-to-o-n/work/xy-cft/smoothing/amplify.md#加远场的增量)，场相关因子只为
$$
                       Z_{J^p,ph}(0)/Z_{J,h}(0).
$$
该比对各个 $h_i$ 的对数导数非正，且触及的点至少一处 $p_i<1$ 几乎处处。对固定有限图逐个受场的角积分即见比值趋零，可用原无场计数作支配。另一方面由[纯虚增边的二阶比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，总方差随场不减。因此原无场下触 $D$ 的圈的二次矩和，不超过加场后开迹的二次矩和的下极限。应用第一式得证。

## 一张慢变表的方差

设 $L\ge1$，实表 $A$ 支在半径 $C_0 L$ 的物理格盒，普通键有全格延拓满足
$$
                 R\|A\|_\infty+L R^2\|\Delta A\|_\infty\le1 .
$$
则
$$
            \boxed{\quad \operatorname{Var}_{J,h}(I,A)\le C L ,
               \qquad \operatorname{dist}(\operatorname{supp}h,
                              \operatorname{supp} A)\ge c_0 L .\quad} \tag{3}
$$
常数也可依赖 $c_0,C_0$。无场时第二个条件自动满足。

先证无场。对每个二进 $d\ge1$ 计 $d\le\operatorname{diam}\gamma<2d$ 的圈，$d=1$ 时包含一切更小圈。置 $D=\min(d,L)$。若 $d<L$，每个触支撑的这样的圈落在某一张半径 $4d$ 的格盒内，总共只需 $C(L/d)^3$ 张。对每张用一份局部表 $A'$，先把 $A$ 每个方向减去该方向在中心的一个常数值，再乘在四倍盒为一、六倍盒外为零的平滑切口。常值表在任一闭圈上和为零，故在本盒计数的整圈上有 $w_\gamma(A)=w_\gamma(A')$。若 $d\ge L$ 则只用 $A'=A$。两种情况均有
$$
            R\|A'\|_\infty+D R^2\|\Delta A'\|_\infty\le C D/L ,
                       \qquad \operatorname{diam}(\operatorname{supp} A')
                                                  \le C D .          \tag{4}
$$
在 $d<L$ 且用到缺边时仍在延拓表上减常数。

把 $A'$ 用光滑单位分割写成 $O(D^3)$ 张单位格盒测试的和，每张在 (2) 的单位下有界于 $C D/L$。对和的平方用 Cauchy，再用 (2) 第二式，对有界 $d$ 改用 (1) 的单位窗界，得到
$$
 \boxed{\quad
      \int_{\operatorname{diam}\gamma\ge d}
             |w_\gamma(A')|^2\,d\nu_0
                         \le C D^6(D/L)^2 e^{-c d}.
            \quad}                                                    \tag{5}
$$
$d=1$ 时左边包含更小的圈。每档至多 $C(L/D)^3$ 张局部表，求和至多 $C L\sum_d D^5 e^{-cd}\le C'L$，由 (1) 得到无场方差界。

有场时闭圈项仍由无场上界。把 $A$ 直接切成 $O(L^3)$ 张单位格盒表，开迹项按 (2) 第一式和 Cauchy 至多为 $C L^6 e^{-c' L}$。$L$ 有界时可直接用[远离正场的小测试](guard.md#离正场有一段距离的小测试)，常数允许依赖 $c_0$。这完成 (3)。

## 小实剂量

在同样的表与场上，存在只依赖上述常数的 $c>0$，使
$$
        \boxed{\qquad
            \log\mathbb E_{J,h} e^{s(I,A)}
                          \le C s^2 L,\qquad |s| L^{3/2}\le c .
                   \qquad}                                          \tag{6}
$$
在尺度 $LR$ 使用[远离正场的小测试 (2)](guard.md#离正场有一段距离的小测试)，得到 $\mathbb E\exp(c |(I,A)|/L)\le C$。具体将 $A/L$ 以 $LR$ 作格距倒数，重标后表和一步差分满足该条的一致界。把 $\cosh$ 展开到二次，Taylor 余项至多 $C s^4 L^4$。在 (6) 的范围内不超过 $C s^2 L$，加上 (3) 的二次项即得。
