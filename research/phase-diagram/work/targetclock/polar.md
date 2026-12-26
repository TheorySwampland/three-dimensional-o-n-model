# 固定任意背景后，移动一枚标签的热响应

研究推导，待复核。有限铁磁单位球面图，零场，整数 $N\ge2$。本页用一槽给出[有号终点窗](quotient.md)的另一种二次型。它直接包含全分量真键的导数，不需要扣去可分离项。允许背景里有任意固定数量的正负荷。

取复坐标 $z=s^1+\mathrm i s^2$，记 $Z_D$ 为背景角腿的乘积，要求总荷 $-1$。以非负窗 $w$ 固定一处读数，令
$$
 \begin{gathered}
      F(u)=\langle Z_D z_u\rangle,\qquad
      T(u)=\langle Z_D z_u |s_w|^2\rangle,\qquad
      H(u,v)=\langle Z_D z_u z_v\bar z_w\rangle .
 \end{gathered}
$$
窗可取在单点，按实线性延拓，$u,v$ 可带号。若 $F(w)>0$，则
$$
 \boxed{\quad
  M(u,v)=F(u)T(v)+F(v)T(u)-F(w)H(u,v)
                            \quad\text{是半正定双线性型。}
 \quad}                                                           \tag{1}
$$

## 留一槽

考虑所有实变量 $a,r$ 及实表 $f$ 上的齐次二次式
$$
 \begin{aligned}
 Q(a,r,f)
    &=\left\langle Z_D e^{z_f}
           (a+\bar z_w+r|s_w|^2+ar z_w)\right\rangle\\
    &=a F(f)+\tfrac12H(f,f)+rT(f)+ar F(w).
 \end{aligned}
$$
等号用总荷配平。此式实稳定。具体用[两窗二次式 (4)](../doubling/twin.md#另加两个二次因子)的高斯构造，把两荷对调，旧点先留正负两组源。每个背景正标签通过在正源上微分一次插入，每个负标签通过在负源上微分一次插入，最后旧点只开正源 $f$，负源为零。单槽构造中旧点的正源在上半平面、负源在下半平面。可将负源取反得到同一上半平面，再逐枚微分，故即使有同点多枚标签也保留稳定性或恒零。这里先在有限槽逼近上求导，再过复紧集一致极限。旧点的高斯移位回到原图自旋时，外源只参与 $e^{z_f}$ 和相应的背景插入。新点高斯均值仍是 $s_w$、各轴方差为 $\epsilon$，故其因子只多一项 $r(v+N\epsilon)$。令 $\epsilon,v\downarrow0$ 得 $Q$，因 $ar$ 的系数正，排除恒零。

沿开正方向 $Q>0$，由实稳定二次式的惯性至多有一个正特征值。也可只取 $a,r>0$、$f$ 全正充分小的一个正值方向。在任意固定 $f$ 时取 $r=-F(f)/F(w)$ 消掉 $a$ 项，余下二次式必非正。确实 $a$ 轴为零向量方向，与这整个子空间关于极化式正交，而它与 $r$ 轴的配对非零。若子空间有正值，把 $r$ 轴减去该正向量的投影，余下与 $a$ 轴张成的二平面仍有正方向，矛盾。因此 $2F(f)T(f)-F(w)H(f,f)\ge0$。

## 键与点对

取 $w=\delta_i+\delta_j$，$e=ij$，假设 $J_e$ 位于正紧集。对 $F(u)>0$ 的非负窗写
$$
   \phi(u)=T(u)/F(u)=2+2\langle s_i\cdot s_j\rangle+
                               2\partial_{J_e}\log F(u),
   \qquad
   K(u,v)=\frac{F(w)H(u,v)}{F(u)F(v)}.
$$
则 $\phi(u)+\phi(v)-K(u,v)$ 为半正定核。$K$ 逐项非负，$\phi$ 一致有界，由[指定配对单边重数 (1)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)，常数只需取决于外腿数、键强区间及分量数。以此核作 Cauchy 得
$$
 \boxed{\qquad
 \left|\partial_{J_e}\log\frac{F(u)}{F(v)}\right|^2
              \le C_{N,|D|}\,\{ K(u,v)+K(u,u)+K(v,v)\}
              \le 3 C_{N,|D|}\, K(u,v).
 \qquad}                                                          \tag{2}
$$
具体地，取 $p=\delta_u-\delta_v$ 和 $q=(\delta_u+\delta_v)/2$，有 $0\le -K(p,p)=2K(u,v)-K(u,u)-K(v,v)$。半正定核在 $(p,q)$ 上的值为 $\phi(u)-\phi(v)-(K(u,u)-K(v,v))/2$，平方至多 $C[-K(p,p)]$。用对角界及半正定核的 Cauchy 知 $K(u,v)$ 也一致有界，即得 (2)。更一般地，对任意零和实权 $p$ 和概率权 $q$，相同证明给
$$
 \left|2\sum_u p_u\partial_{J_e}\log F(u)-K(p,q)\right|^2
                              \le C_{N,|D|}[-K(p,p)] .
$$

取 $D=-x$ 即直接得到[三格距 (3)](quotient.md#三个格距)。在该应用中 $K$ 已包含一份 $G(x,w)$。若改取 $u=x$ 作锚点，$F(u)$ 恒定，但 $H(u,v)$ 有相反号重合的局部腿，(2) 一般只回到两点响应的平方根界。
