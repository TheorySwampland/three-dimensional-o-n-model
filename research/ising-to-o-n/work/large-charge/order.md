# 单个高阶矩给出的刚度和大荷下界

取 $\beta=\beta_\chi$。沿用[长平板估计](tail.md)的全格齐次场记号 $K_h,\chi_h,A(h)=h^2\chi_h,\pi_h$。令
$$
 d_p(h)=\left(\chi_h^{-1}\sum_x |x_1|^p K_h(x)\right)^{1/p},
 \qquad p\ge2 .
$$
这里 $d_p$ 只用在本页表示长度。记 $M_R=|B_R|$，$E_q(R)$ 是原自由侧壁、零场传递的相对真空能量。全格正场极限总在选取 $h$ 后计算。

## 对数阶的一个矩

给定任意 $\lambda>0$、$\sigma\ge1$。假定对每个充分小的 $h>0$，只在
$p=p(h)=\lceil\lambda\log(1/h)\rceil$ 有
$$
 d_p(h)\le C p^\sigma A(h)^{-1/3}.                                     \tag{1}
$$
置 $\nu=3(\sigma-1)$。若另有 $A(h)d_2(h)^3\le C$，则可取 $\nu=\sigma-1$。有
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C'\log^{\nu}(2R),\\
 g_{\beta_\chi}(\mu)&\le C'|\mu|^3\log^{\nu}(2/|\mu|),\\
 E_q(R)&\ge c\,|q|\sqrt{|q|/M_R}\,
             \log^{-\nu/2}(2M_R/|q|).
 \end{aligned}}                                                       \tag{2}
$$
压强式取充分小非零 $|\mu|$，荷式取 $1\le |q|\le M_R$。常数与荷和截面一致，可依赖模型及假设中的参数。特别是 $\sigma=1$ 时，(1) 将给出题设刚度上界，并且对每个固定正整数 $q$ 有 $\liminf_{R\to\infty}R E_q(R)/q\ge c'\sqrt q$。这里没有假定固定 $h$ 时直到任意高阶的矩界，没有排除微小谱权延伸到低质量的情形。

## 固定阶的一个矩

若只对某个固定实数 $p>2$ 及所有充分小的 $h$ 假定
$$
 Q_p(h)=A(h)d_p(h)^3\le C_p,                                           \tag{3}
$$
则存在 $0<\eta<1/2$，使
$$
 \boxed{\begin{aligned}
 \alpha&=\frac{1-\eta}{p+2-\eta},\\
 \mathcal T_R&\le C R^\alpha\log^2(2R),\\
 g_{\beta_\chi}(\mu)&\le C|\mu|^{3-\alpha}\log^2(2/|\mu|),\\
 E_q(R)&\ge c|q|\left(\frac{|q|}{M_R}\right)^{1/(2-\alpha)}
                 \log^{-2/(2-\alpha)}(2M_R/|q|).
 \end{aligned}}                                                       \tag{4}
$$
若只用临界红外上界而省去严格降幂，可直接取 $\eta=0$。例如四阶矩给出严格小于 $1/6$ 的刚度幂。若 (3) 对任意大的固定阶成立，无须知道常数随阶数的增长，就能给出任意小的正幂损失。以上两种假设均尚未证实。

## 只看一个随场变化的阶数

取充分大的历史纪录 $T=\mathcal T_R$。置 $Y=(\log R)^{\sigma-1}$，选场使
$$
 A(h)=(D Y/R)^3 .
$$
$D$ 为待定大常数。由 $M(h)\le1$ 和[临界横向削弱](../lee/transverse.md)，
$$
 A(h)\le h\le C A(h)^{3/4}.
$$
所以固定 $D$ 后 $h\le h_*=\sqrt T/R^2$，$\log(1/h)$ 在 $2\log R$ 与 $3\log R$ 之间，对充分大 $R$ 成立。使用[长平板 (10)](tail.md)，取 $a=\log R$，$N=\lceil32aR\rceil$。该式在吸收快速部分之前并未使用 $A(h)=T/R^3$，只需要 $h\le H=e^{K a}h_*$。因此对现在的 $h$ 有
$$
 T\le C R^3 A(h)\,
 \mathbb E[\cosh(y\min(1,4 |J|/N))-1] ,                              \tag{5}
$$
$J$ 是 $K_h/\chi_h$ 的第一坐标，$y=Nb/R+2\operatorname{arcosh}(H/h)$。这里 $b,K$ 取该文的固定常数，和本页的 $D$ 无关。由 $T\le C R$ 及 $h\ge R^{-3}$ 得 $y\le C_2\log R$，$u=4y/N\le C_2/R$。长柱在这里使斜率中没有 $\log R$ 损失。

给定谱质量 $E$ 后，$J$ 为参数 $e^{-E}$ 的双侧几何变量。对 $E\le1$ 及 $p\ge2$，取 $m=\lceil p/E\rceil$，则
$\Pr_E(|J|\ge m)=2e^{-mE}/(1+e^{-E})\ge e^{-p-1}$。从而
$$
 \left(\int_{E\le1} E^{-p}\,d\pi_h(E)\right)^{1/p}
 \le C d_p(h)/p\le C_3 R/D .                                         \tag{6}
$$
最后用了 $p\le(3\lambda+1)\log R$。因此 $\int E^{-2}\,d\pi_h\le C(1+R^2/D^2)$。对 $E\ge 2u$ 与[长平板 (10)](tail.md)之后同样求几何级数，(5) 期望中的这一部分至多
$$
 C u^2\int E^{-2}\,d\pi_h\le C_4/D^2 .
$$
慢速部分保留角截断，由 (6) 至多
$$
 e^y\pi_h\{E<2u\}\le R^{C_2}(2 C_2 C_3/D)^p\le R^{-2}.
$$
最后取 $D$ 足够大，用到 $p\ge2\lambda\log R$。代入 (5) 得 $T\le C Y^3$。若另有二阶矩体积上界，则快速部分用
$\mathbb E_E[\cosh(uJ)-1]\le C u^2\mathbb E_E[J^2]$，这由几何级数及 $1-e^{-E\pm u}\ge(1-e^{-E})/2$ 得到。积分后为 $O((D Y)^{-2})$，故此时 $T\le C Y$。这证明了两种对数幂次。

## 固定阶的插值

下面固定 $p>2$。仍在充分大的纪录上，有**不需要** (3) 的界
$$
 \boxed{\quad
 T\le C_p R\rho(h)\log^2(2R)+
         C_p\,\frac{T}{R^{p+1}}\chi_h d_p(h)^p
 \qquad(R^{-3}\le h\le1),
 \quad}                                                               \tag{7}
$$
其中 $\rho(h)=A(h)d_2(h)^2/2$。当 $h>h_*$ 时由[直接单频率估计](frequency.md)有 $T\le C R\rho(h)$。否则取[虚角放大 (5)](amplify.md)中 $a=1$，故 $1\le y\le C\log(2R)$，$h^2 e^y\le C T/R^4$。对 $0\le v\le1$ 用
$$
 \cosh(yv)-1\le C_p(yv)^2+C_p e^y v^p .
$$
事实上 $yv\le1$ 用第一项，否则在 $[1/y,1]$ 上 $yv-p\log v$ 为凸函数，最大值在端点，再用 $y^p\le C_p e^y$。取 $v=\min(1,C_1 |J|/R)$，代入即得 (7)。

假定 (3)。则 $A d_2^3$ 有界，由[严格降幂](exponent.md)可取 $\eta>0$ 使临界零场立方体点积和 $X_l\le C l^{2-\eta}$。若用[滑动红外](../infrared/scale.md)则直接取 $\eta=0$。令
$$
 r=c_0 R^{(p+1)/(p+2-\eta)},\qquad A(h)=r^{-3}.
$$
$c_0$ 固定且小，$R$ 充分大时 $R^{-3}\le A(h)\le h\le1$。由 (3)，$d_2\le d_p\le C_p r$。逐轴用二阶矩尾界，全格横向核至少一半质量在半径 $C'_p r$ 的立方体中。由[横向核的场单调](../lee/response.md)及零场旋转对称性，
$$
 \chi_h\le C_p r^{2-\eta},\qquad
 \rho(h)\le C_p/r .
$$
于是 (7) 第二项至多 $C'_p T r^{p+2-\eta}/R^{p+1}$，取 $c_0$ 小吸收。剩下 $T\le C_p (R/r)\log^2(2R)$，即 (4) 的刚度界。

## 返回所有尺度与整数荷

非纪录半径取此前的最大纪录即可。若所有纪录有界，上面的刚度结论本来就成立。由[主文 (7)](proof.md)左侧及 $g$ 的单调性得到两个压强上界。最后在
$$
 E_q(R)\ge |\mu q|-M_R g(|\mu|)
$$
中，写 $x=|q|/M_R\in(0,1]$。对形如 $C|\mu|^{3-\alpha}\log^\nu(2/|\mu|)$ 的压强界，选
$|\mu|=c\, x^{1/(2-\alpha)}\log^{-\nu/(2-\alpha)}(2/x)$，取 $c$ 充分小即得两个能量式。所有正场读数均在相应的固定场上先取热力学极限。这里使用临界输入的地方包括状态方程、零场红外界及有条件的严格降幂。没有把任意固定阶的矩界当成对数阶的一致估计。
