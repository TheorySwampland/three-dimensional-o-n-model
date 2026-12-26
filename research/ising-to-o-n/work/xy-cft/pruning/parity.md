# 以端荷奇偶检验相位边缘

**有限维归约，待复核。** 沿用[整流格与相位边缘](../screening/theta.md#整流格和相位)的 $E,B,L=\Lambda_B$、端荷泛函 $N$、方向微分 $D$、子格曲率 $T_B$ 与边缘 Fisher 量 $I_E(B)$。本页只要求相位密度在移动半圈后有可测差异，不需要 Fisher 切平面对任意方向非负。末尾的离散高斯协方差下界尚未证明。

## 奇偶子格

设 $L$ 有奇端荷，否则以下奇偶检验没有内容。令
$$
      L_0=\{n\in L:N(n)\in 2\mathbb Z\},\qquad L=L_0\sqcup(v+L_0).
$$
用原来格的欧氏结构识别对偶。写 $W=\operatorname{span}_{\mathbb R} L$，
$$
   \Gamma=\{\gamma\in W:\langle n,\gamma\rangle\in2\pi\mathbb Z
                                           \ \forall n\in L_0\}.
$$
在 $W$ 上定义拟周期和
$$
 F_u(x)=\sum_{n\in L_0}
               e^{-\|n+u\|^2/4} e^{\mathrm i\langle n+u,x\rangle},
 \qquad M_u(x)= F_u(x)/F_0(x),\qquad
 R_u=\frac{\int |F_u|^2}{\int F_0^2}.
$$
这里 $u$ 模 $L_0$ 取值，积分用 $W/\Gamma$ 的 Haar 概率测度。带非平凡拟周期的单项不单独取积分，以下被积量均为周期函数。由高斯 Poisson 求和，$F_0>0$，$|M_u|\le1$。置 $d\nu=F_0^2/\int F_0^2$ 乘 Haar 测度，定义
$$
                J(u,v)=\operatorname{Re} E_\nu
                               [M_v M_u\overline{M_{u+v}}] .
$$

$L$ 的对偶环面是 $W/\Gamma$ 的二重覆盖。令 $s$ 表特征为 $(-1)^{N(n)}$ 的半圈平移，故 $s\in\Gamma$。函数 $h=M_v$ 在此二重覆盖上实值，$|h|\le1$，$h(x+s)=-h(x)$。若 $F$ 表用整个 $L$ 作和的未移位函数，则
$$
                     h(x)=\frac{F(x)-F(x+s)}{F(x)+F(x+s)}.
$$

[相位边缘 (4)](../screening/theta.md#边缘是同一个格的平移混合)是若干 $p_u$ 的概率混合，各 $p_u$ 都是 $|F_u+F_{u+v}|^2$ 在二重覆盖上的归一密度。逐个取两张上的和，得到
$$
       \boxed{\qquad \int h(x)p_u(x)\,dx
                            =\frac{2J(u,v)}{R_u+R_{u+v}} .\qquad}    \tag{1}
$$
特别 $J(0,v)=R_v$，$J(u+v,v)=J(u,v)$。对实际混合 $p_B$，按半圈平移取差再用 Cauchy，
$$
          2\left|\int hp_B\right|
            \le\int|p_B(x)-p_B(x+s)|\,dx
            \le\pi\int |D p_B|
            \le 2\pi \sqrt{I_E(B)}.                                 \tag{2}
$$

由 Parseval，
$$
      R_v=\frac{\Pr_B(N\text{ 为奇数})}{\Pr_B(N\text{ 为偶数})}
         =\frac{1-\phi_B(\pi)}{1+\phi_B(\pi)},
$$
$\Pr_B$ 用子图重算的离散高斯净流，$\phi_B$ 为端荷特征函数。对[平行边逼近](../screening/theta.md#从有界曲率的-xy-到图格)中所需的每张有限图，原 XY 曲率至少 $c>0$ 时 $\phi_B(\pi)$ 的极限至多 $e^{-2c}$，由[相对角零点乘积](../../lee/phase/angle.md#相对转角的零点)即得。每个有限图及选中的有限个子图可同时取足够好的逼近。

所以只需在 $R_v$ 有固定正下界的所需图列上证
$$
       J(u,v)\ \ge\ c_1 R_v\,\max(R_u,R_{u+v})                        \tag{3}
$$
且 $c_1>0$ 一致，甚至只需在 (1) 的实际混合后有正下界。若成立，(2) 给 $I_E(B)$ 正下界，接[相位分数打包 (1)](../screening/theta.md#正交分数打包)与[稀疏诱导环](dilute.md)即可在 W、H 下得到固定剂量检验 U。

## 一个高斯后验中的两个余弦

令 $g(x)=e^{-\|x\|^2}$，$H(x)=\sum_{a\in\Gamma}g(x+a)$。取 $X\in W$，密度关于 Lebesgue 测度正比于 $g(x)H(x)$。给定 $X=x$ 后，在 $\Gamma$ 上独立抽 $A,B'$，各自的条件概率为
$$
                 p(a\mid x)=g(x+a)/H(x).
$$
则 $A,B'$ 的边缘相同，均正比于 $e^{-\|a\|^2/2}$，且
$$
 \boxed{\begin{aligned}
       R_u &= E\cos\langle u,A\rangle,\\
       J(u,v)&= E[\cos\langle u,A\rangle\cos\langle v,B'\rangle].
 \end{aligned}}                                                     \tag{4}
$$
此处 $B'$ 仅为随机格向量，与子图无关。边缘由高斯配方得到。由 Poisson 求和，条件指数矩 $E[e^{\mathrm i\langle u,A\rangle}\mid X=x]$ 是 $M_{-u}(x)$，随和式中对偶格的号约定也可同时取共轭。在 $X$ 的积分中按 $x\bmod\Gamma$ 分组，余类内的条件权仍是 $g(x+a)/H(x)$。因 $2v\in L_0$，第二个余弦恒为 $\pm1$。两个条件指数矩相乘后再求余类和，正好多出共轭的 $M_{-(u+v)}$，而 $X\bmod\Gamma$ 的密度正是 $d\nu$。同理单独一个指数矩多出自己的共轭，证得 (4)。

若此观测下两余弦的协方差非负，(3) 可取 $c_1=1$。确实由 (4) 先有 $J\ge R_u R_v$，再将 $u$ 换成 $u+v$。另一种等价表述是取 $A$ 的上述离散高斯先验，作观测 $X=-A/2+G$，其中 $G$ 独立、协方差为 $I/4$ 的中心高斯。$B'$ 由相同观测作一次后验重抽。故待证的是两个不同余弦在后验取条件均值之后仍有非负协方差。仅用同一余弦取两次给出的平方非负不够。

## 一项直接下界

若 $1-\max(R_u,R_{u+v})\le R_v/8$，则 (3) 有 $c_1=1/2$。由对称性可设 $R_u$ 较大。给定 $x\bmod\Gamma$，对两个独立的升起位置取期望，用
$$
   M_{u+v}\overline{M_u}-M_v
$$
表示一枚 $v$ 字符乘两次升起位置之差的 $u$ 字符减一的均值，因而其模平方至多 $2(1-|M_u|^2)$。乘上 $M_v$ 后积分，得到
$$
               J(u,v)\ge R_v-\sqrt{2R_v(1-R_u)}.
$$
该条件在任意平移混合中未必成立，特别是另有许多与端荷无关的格方向时，$R_u$ 本身可以极小。目前未证一般的 (3)，也未排除不同 $u$ 在 (1) 中互相抵消。
