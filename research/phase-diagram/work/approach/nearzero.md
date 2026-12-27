# 三、四分量各向同性零磁化点两侧及易面方向的联合上界

研究推导，待复核。三维最近邻，$N=3,4$，逆温在固定正紧区间。取任一各向同性点 $\beta$ 满足 $m_*(\beta)=0$。沿用[无被动场二点转移](../stream/displace.md)的 $G_{\gamma,\kappa}(x)$ 为两活动轴的点积核，允许任意零场偶周期聚点。令 $0\le\gamma-\kappa$，$\delta=|\beta-\kappa|+\gamma-\kappa$，$\mathcal M(\gamma,\kappa,0,0)$ 为易面活动磁化。则对每个 $d>135/7$，
$$
 \boxed{\begin{aligned}
    \mathcal M(\gamma,\kappa,0,0)
                       &\lesssim_d \delta^{1/(d-2)},\\
    \sup_x |G_{\gamma,\kappa}(x)-G_{\beta,\beta}(x)|
                       &\lesssim_d \delta^{2/(d-2)} .
 \end{aligned}}                                                     \tag{1}
$$
较用 $d-1$ 的指数，把分母减少一。特别地，若任一有序分支有有限退序右端 $\alpha$，则对每个 $p<7/121$ 有
$$
                 m_*(\kappa)=o\big((\alpha-\kappa)^p\big)
                                      \qquad (\kappa\uparrow\alpha).
$$
只需在 (1) 让 $\gamma=\kappa$，取 $\beta=\alpha$ 再选略大的容许指数。这是退序的必要条件，未排除退序。

## 使用含场的较强块

设场 $tX$ 置于第一活动轴，先在有限周期。按[主动场窗口](align.md)定义 $M,S,L_*$，均取在各向同性 $\beta$ 的场 $t$ 下。若 $\delta\sqrt{S L_*}\le c$，有
$$
 \begin{aligned}
    E_{\gamma,\kappa;t} X_0 &\le 2M,\\
    \sup_x |G_{\gamma,\kappa;0}(x)-G_{\beta,\beta;0}(x)|
       &\lesssim M^2+(\delta+\delta^2 S)(\sqrt S+S^2/V).
 \end{aligned}                                                      \tag{2}
$$
比较图较强块 $A$ 包含 $X$，较弱块 $B$ 始终为两根空轴。设 $l=\min(\kappa,\beta)$，四分量取 $u=\max(\gamma,\beta)$，三分量取 $u=\max(2\gamma-\kappa,\beta)$。$u-l\le2\delta$。在此图上记 $P(x,y)=E X_xX_y$，$K_B(x,y)$ 为一根弱空轴二点，$m=E X_0$。

四分量时两根活动轴正好是 $A$。易面图从无场到有场，随后把 $\gamma$ 增至 $u$、$\kappa$ 降至 $l$，$X$ 磁化和 $XX$ 二点均不减，任一弱轴的二点均不增。这由两块表序和条件角 Ginibre 直接得到。三分量时先在易面图加 $t X$，再把 $X,Y$ 键从 $\gamma,\gamma$ 分离到 $2\gamma-\kappa,\kappa$。给定 $X,Y$ 平方半径表后，角作用包含角差余弦、非负角和余弦和 $X$ 轴的非负余弦场，故[分离实轴](splitwidth.md#先将两活动轴分开)的比较保持。读 $X$、$XX$ 均不减，读剩下一根轴的二点不增。分离后改按 $X$ 为一块、其余为一块，再增减到 $u,l$，同一方向保持。

另一方面在两活动轴相等而没有场时，任一固定两点的单活动轴二点不小于单被动轴二点，由指定路逐步换色。故对两种分量，
$$
  E_{\gamma,\kappa;t} X_0\le m,\qquad
     K_B(0,x)\le G_{\gamma,\kappa;0}(x)/2\le P(0,x).
$$
同一夹逼也适用于 $\beta,\beta$ 的各向同性图。由[主动场窗口 (2)](align.md#齐次起点终点可以逐边改变)即得 (2)。只有 $P,K_B$ 在用实际非零场，(2) 核差的两端都已无场。

## 在原温度选取场强

先固定 $\delta,t>0$ 送偶周期，$M(t),A(t)$ 用 $\beta$ 的各向同性正场体极限。若
$$
                      \delta\le c_1\,t/\sqrt{A(t)},
$$
选 $c_1$ 足够小，充分大周期必可用 (2)。对 $\mathcal M$ 用有限周期同场磁化上估，理由是压强割线与凸性，先取零至 $t$ 的割线再用 $t$ 处有限图导数。又由[平均步数下界](../disorder/duration.md#从磁化率下降到平均步数)有 $S\lesssim\delta^{-28/23}$，因为 $L_*\gtrsim S^{9/14}$。故
$$
    (\delta+\delta^2 S)\sqrt S\lesssim\delta^{4/23}.
$$

只须对充分小的 $\delta>0$ 证明 (1)。若能在 $0<t\le1$ 选到 $\delta=c_1 t/\sqrt{A(t)}$，由[零磁化时的联合不等式 (1)](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)及 $A(t)\ge M(t)^4$，
$$
     \delta\gtrsim_d M(t) A(t)^{(d-3)/4}
                               \ge M(t)^{d-2}.
$$
若选不到等号，由连续性、$A(1)\le1$，可以任取 $t\downarrow0$，仍在窗口内。这时 $M(t)\to0$。代回 (2) 并用 $4/23>2/(d-2)$ 得 (1)。

这次选场与[易面临界斜率](slope.md)不同。通过含场的较强轴估计无场磁化，并未得到将等量场留在较弱轴时的实际无序。
