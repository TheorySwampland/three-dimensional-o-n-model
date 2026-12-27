# 主实场达到三次均值余项的门槛

**研究推导，待复核。** 取[稀疏磁窗](sparse.md)的三维最近邻零场球面、任意固定整数 $N\ge3$、偶周期磁化率端点原温度周期热力学极限、W 及 $1<\rho<3/2$ 的可积二荷纪录。保留主磁窗 $v$，用[高模矩](band.md#结论)的 $Y,K,\eta,\mu_h,P,F,D_0$。此处 $h$ 表实场色向量，$M=Y^\top v$，$d\mu_h\propto e^{h\cdot M}d\pi$，$D=\eta^4=1-\mathbb E(M^1)^4/3$。

## 结论

固定 $L<\infty$ 及 $2<\ell<4$。在整个
$$
                    |h|\le L\eta^{-4/3}                             \tag{1}
$$
上，逐胞投影尺度 $d=p^{-\theta}$，$\theta>0$ 固定充分小。对任意实色方向 $e$，偶数 $p$ 有
$$
 \boxed{\begin{aligned}
   \left\|\mathbb E_{\mu_h}(D_0Y^e)^{\otimes p}\right\|_{\rm HS}^2
                  &\le (C p^{1-c})^p &&(p\le\eta^{-\ell}),\\
   \left\|\mathbb E_{\mu_h}(P Y^e)^{\otimes p}\right\|_{\rm HS}^2
                  &\le (C p)^p &&(p\text{ 任意}).
 \end{aligned}}                                                     \tag{2}
$$
并且两份层独立，实场也可不同，允许任一层取匹配高斯。对任意确定空间及颜色收缩 $Q$，
$$
 \boxed{\qquad
       \mathbb E|\langle P Y,Q P Y'\rangle|^p
           \le C(1-c)^p p!\qquad(1\le p\le\eta^{-\ell})
                \quad(p\text{ 整数}).
    \qquad}                                                         \tag{3}
$$
如[严格系数](remainder.md#结论)所述，若 $Q$ 只作用于颜色，可在绝对值内对全部颜色收缩取上确界。常数 $C,c>0$ 可随式变化。次数上限允许乘任一固定倍数，只须略增 $\ell$。

因而[分色矩张量](integer.md#结论)、[实际端点](table.md#端点密度)、[同时读增长场和报告](carry.md#结论)及[追加费用](loss.md#两种追加)的全部相对比较，均可将 $\eta^{-2-c}$ 的总量上限改为
$$
                         o(\eta^{-8/3})=o(D^{-2/3}).                \tag{4}
$$
指任意给定此阶的上限。这里的 $o$ 对相对比较有用。在 (1) 上整张协方差误差有幂小量，但主实场均值与线性预报的差在整段只取有界。

## 空轴和内部符号簇

先取 $e\perp h$，记二点为 $T_h$。矩阵 $B$ 取[两种比较](sparse.md#同一个界在算子范数与迹中的用法)中的 $f=v$。有 $T_h(g,g)\lesssim K(g,g)$ 对每个非负列都成立。另有 $\|T_h\|_{\rm HS}\lesssim1$，由[大实场的平方范数 (3)](slope.md#全部颜色及中心矩)。因此[高模的格盒几何 (3)](band.md#空轴的格盒几何)逐项适用。为区别场强记 $s=1/p$。仍按该文取内部 FK 簇，非负列 $w_C=\sqrt s\,|(Y')^e|\mathbf1_C$，小簇阵 $W$ 只保留 $v^\top w_C<s$ 的列。下文的 $U_*$ 可逐次增大，具有任意固定倍 $p$ 阶的一致范数上界。

取 $\omega=3-\rho/2-\zeta$ 且 $\zeta>0$ 充分小，令
$$
       9/4<\tau<\omega,\qquad 2\omega-3>\rho .
$$
记 $E=I+F$。若 $g$ 是任意大簇列的和，或者 $g=Wz/\sqrt s$、$z\ge0,\ \|z\|_2=1$，则
$$
 \begin{aligned}
       U_r(Eg,Eg)&\lesssim U_* r^\omega ,\\
       \mathcal K_\tau(Eg,Eg)&\lesssim U_* ,\\
       \operatorname{tr}(W^\top E\mathcal K_\rho E W)
                                &\lesssim U_* s^{\kappa}
                                \qquad(\kappa>0).
 \end{aligned}                                                       \tag{5}
$$
首式由[大簇和小簇的行和](../harmonic/axis.md#两种列的二次型)及[逐胞摊平](collar.md#带边界权的空间列)。次式按 $r$ 求和，末式用该处迹上界，或直接把 $U_*\min(s,r^{2\omega-3})$ 按 $r^{-\rho}$ 求和。注意末式使用的是 $\rho$。

对任一非负列 $g$ 置
$$
     l(g)=\mathcal K_\rho(Eg,Eg),\qquad
     H(g)=T_h(D_0 g,D_0 g)+s^\alpha l(g).
$$
$\alpha>0$ 固定充分小。取 $\delta=s^\alpha$，应用[稀疏比较 (3)](sparse.md#同一个界在算子范数与迹中的用法)，用 $|D_0 g|\le Eg$ 及[零场的双差分](../duplicate/shell.md#盒质量与算子范数)，有
$$
 \begin{aligned}
        H(g)&\le g^\top A g,\\
        A&=C\big[\mathcal K_d^{\,*}
                   +s^\alpha E\mathcal K_\rho E
                   +s^{-3\alpha}D^{-2/3} E B E\big],\\
        \mathcal K_d^{\,*}
                   &=\sum_r r^{-\rho}\min(1,d^2/r^2) U_r .
 \end{aligned}
$$
$A$ 半正定且逐项非负。对 (5) 的两种 $g$，
$$
      g^\top A g\lesssim U_*
              \big(d^{\omega-\rho}+s^\alpha+s^{-3\alpha}D^{1/3}\big),
$$
这里用 $B(Eg)\lesssim D\mathcal K_\tau(Eg,Eg)$。而按列求迹时用
$B(Ew_C)\lesssim D^{2/3}K(Ew_C,Ew_C)$，因此
$$
    \Gamma=W^\top A W,\qquad
    \operatorname{tr}\Gamma\lesssim U_* s^{\kappa-3\alpha}.
$$
由于 $D\le s^{4/\ell}$，先选小的 $\theta,\alpha$，上两式分别给 $g^\top A g\lesssim U_* s^b$ 及
$\operatorname{tr}\Gamma\lesssim U_*s^b$，某个 $b>0$。因 $\Gamma$ 逐项非负，测算子范数只需非负单位列，故 $\|\Gamma\|_{\rm op}\lesssim U_*s^{1+b}$。

## 把矩的次数扩到接近四阶亏损的倒数

将[高模矩的磁窗估计](band.md#磁窗大矩)中的反正切差商换成[过渡矩阵的端点求和 (1)](../duplicate/hardy.md#过渡矩阵的端点求和与两份单窗的余量)。具体地，置
$$
      U=Y^e_g/\sqrt{l(g)},\qquad Z=Y^e_{Fg}/\sqrt{l(g)} .
$$
略去零列。上文给这两根非负磁窗的二阶矩有界。$Fg\lesssim d^{-3}(v^\top g)v$，故 $-\operatorname{cum}_4 Z\lesssim e_0^4$，$e_0=C\eta d^{-3}$，由[横向主窗的根参数及子窗比较](band.md#磁窗大矩)。取 $k$ 为 $p$ 的固定正整数倍，令
$$
           x^2=k l(g)/H(g)\lesssim s^{-1-\alpha} .
$$
则所引端点求和在 $x(U-Z)$ 上的余项至多
$$
           C x^2(e_0^4 x^2)^{1/3}
                     \lesssim s^{-1+(4/\ell-1-12\theta-4\alpha)/3}
                     \lesssim k .
$$
因 $\ell<4$ 可再缩小 $\theta,\alpha$。二次主项至多 $k/2$，取相反参数也是如此。读 $\cosh$ 的正项即得
$$
       \mathbb E_{\mu_h}(Y^e_{D_0g})^{2k}
                    \le(2k)!\big(C H(g)/k\big)^k .
$$
于是按[大、小簇合并](band.md#磁窗大矩)，大簇分两份正和使用 $g^\top A g$，小簇代入[非负极化 (4)](../harmonic/aggregate.md#从正组合恢复全部平方)，平方和的 $k$ 阶范数至多 $C(\operatorname{tr}\Gamma+k\|\Gamma\|_{\rm op})\lesssim U_*s^b$。对小簇独立符号取矩，再读 $U_*$ 的高矩，即得 (2) 的空轴高模项。

## 在环域中保留实际中心

按[纵轴和横轴的插值](../harmonic/longitudinal.md#同号与异号的区别)，在包含 $h$ 及所选轴的二维平面写
$$
              h=t e_1,\qquad
           V(w)=\frac{w z-w^{-1}\bar z}{\mathrm i\sqrt2},
                   \qquad z=(Y^1+\mathrm iY^2)/\sqrt2 .
$$
记 $V^\circ(w)$ 为在 $\mu_h$ 下扣去实际均值。由[整张协方差 (3)](slope.md#全部颜色及中心矩)，
$$
   \|T_h\|_{\rm HS}\lesssim1,\qquad
   \|T_h-C_h\|_{\rm HS}\lesssim\eta^\beta,\qquad
         \|\mathbb E_{\mu_h}Y-v h^\top\|_2\lesssim 1
$$
有某个 $\beta>0$。因此该插值页在 $1/r_0\le |w|\le r_0,\ r_0=\eta^{-\beta/4}$ 的估计给
$$
   \left\|\mathbb E_{\mu_h}(V^\circ(w))^{\otimes j}\right\|_{\rm HS}
                                         \le(C\sqrt j)^j .
$$
先不恢复被扣掉的均值。在实角短弧 $|\arg w|\le\eta^2$ 上用[短弧换场](../harmonic/longitudinal.md#在短弧上改变实场)。场改变量至多 $L\eta^{2/3}$，新场仍在 (1)，且 $V(w)$ 在新场中是空轴。确定偏移 $\|\mathbb E_{\mu_h}V(w)\|_2$ 在短弧上至多 $O(1)$，用上面第三式及 $t|\sin(\arg w)|\lesssim1$。故
$$
    \left\|\mathbb E_{\mu_h}(D_0 V^\circ(w))^{\otimes p}
                     \right\|_{\rm HS}^2\le (C p^{1-c})^p
                                     \quad(|\arg w|\le\eta^2,\ |w|=1).
$$
具体在两份独立层用密度的二阶矩及 Cauchy，转到新场下对重叠取 $2p$ 阶矩。除已经估计的空轴重叠，另有两项与确定列的内积和一常数项。线性项的 $2p$ 阶范数至多 $C\sqrt p$，直接用新场空轴的[中心张量界](deep.md#高阶张量)与该列的张量幂相配。把 $c$ 缩小到小于 $1/2$ 即可。

最后用[环域内插值](../harmonic/longitudinal.md#环域内的插值)，得整个单位圆上同一结论，容许缩小 $c$。沿实角恢复余空间的均值，其范数至多常数。在重叠上再展开一次如上的两项线性项，仍至多 $C\sqrt p$。得到 (2) 首行。次行直接用单位圆上的中心张量界和有界的余空间均值。

## 低模的谱隙

现在证明 (3)。沿用[低模的一根任意有号窗](remainder.md#低模的一根任意有号窗)的 $u\in FP$ 像空间，实单位列可混色，
$$
             L(u)\lesssim p^{3\theta/2},\qquad
            q=1-\gamma/(2N),\qquad x=\sqrt{p/q}.
$$
$\gamma>0$ 为零场 $v^\perp$ 上的统一磁谱隙。仍有
$$
             \log\mathbb E_{\mu_h} e^{x\langle Y,u\rangle}
                                  \le qx^2/2                       \tag{6}
$$
对 $p\to\infty$ 一致成立。

* 若 $p\ge\eta^{-3/2}$，按该文的[实场谱隙估计](../continuation/response/ising.md#保留任一分量的空间谱隙)及单窗乘积，左端至多
  $$
        \tfrac12(1-\gamma/N)x^2+
                      C\eta^4(|h|^4+x^4p^{6\theta}).
  $$
  第一份误差 $O(\eta^{-4/3})=o(p)$，第二份为 $o(p)$，取 $\ell(1+6\theta)<4$。
* 若 $p<\eta^{-3/2}$，用[真实主场内的累积量 (1)](../continuation/response/ising.md#单层与实场)，置 $y=x L(u)$，则 $\eta y\to0$。上界为
  $$
       \tfrac12(1-\gamma)x^2+
             C\eta^4(y |h|^3+y^2|h|^2+y^3|h|+y^4).
  $$
  括号中的首项乘 $\eta^4$ 为 $O(\sqrt p\,p^{3\theta/2})=o(p)$，末项已如上。中间项用这两项的加权几何平均。

由此得到 (6)。高斯层也显然满足。按[低模网与高模重叠](remainder.md#含有一个高模的项)，低模网点数为 $\exp(o(p))$，两份独立低模给出严格小于一的阶乘系数。含一根高模的项用 (2) 及张量 Cauchy，矩范数均为 $o(p)$。高斯高模仍用零场磁核的平方紧性。奇次取邻接偶次，颜色收缩取固定网，得到 (3)。

## 追加的次数范围

沿 (4) 取任意次数列。对[径向因子](integer.md#单层的径向因子)和[同时移动的实鞍点](carry.md#同时移动的实鞍点)中的每个辅助实场 $h_*$，均有 $|h_*|=o(\eta^{-4/3})$。由[线性预报中心 (3)](slope.md#全部颜色及中心矩)，整张中心矩比较仍可用该预报。各组正部幂相对实场的余因子有界，归一常数相对高斯值趋一。并且 $\eta^4 m=o(1)$，因而[余腿数求和](integer.md#余腿数求和)中的指数比值仍为 $e^{o(1)j}$ 级。取 $8/3<\ell<4$，(3) 包含实际需要的全部余腿数及固定倍数，故几何尾与该处相同。余轴报告所需的任意阶粗界由 (2) 次行及实际中心的指数矩给出。这证明[分色矩](integer.md#结论)及[联合报告](carry.md#含报告的平方积分)在新范围内的结论。[指定追加轴的投影](table.md#只把追加轴投到主模)与[条件换权](loss.md#证明)只涉及同范围内的次数及主场，故也得 (4)。
