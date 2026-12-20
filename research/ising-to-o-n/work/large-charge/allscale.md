# 由带质量的内壳得到全尺度四阶亏损界

在[四阶亏损的衰减速度](slowdeficit.md)中，严格增长分支的指数改善适用于一列纪录。下面把它变成**全尺度**的改进，边界分支中则将 $A_R$ 的损失从 $32$ 降到 $11$，代价是次幂因子中多一个对数的平方根。证明只用三维临界 XY 的自由态。沿用该文 $G(x),g(r),X_R,a_R,D_R,A_R,s,d_R$，特别是
$$
 d_R=1-\frac{\langle|\sum_{x\in Q_R} z_x|^4\rangle}
 {2\langle|\sum_{x\in Q_R} z_x|^2\rangle^2},\qquad
 s=3-\limsup_R\frac{\log X_R}{\log R}.
$$

固定 $1<p\le3/2$。令
$$
 B=\max_{1\le j\le R} X_j/j^{3-p},\quad n=\log(2R),\qquad
 \rho(p)=3-\frac{2p}{(5-2p)(2-p)},\qquad
 \nu(p)=\frac4{2-p}+\frac{2p}{(5-2p)(2-p)} .
$$
本文 $B$ 是增长上界的常数，和平方泡图有区别。对 $R\ge2$ 有
$$
 \boxed{\qquad d_R\ge c_p R^{-\rho(p)}B^{-\nu(p)}\times
 \begin{cases}
 (1+n)^{-C_p},& p<3/2,\\
 \exp[-C\sqrt{n\log(2+n)}],&p=3/2 .
 \end{cases} \qquad}                                                \tag{1}
$$
常数只依赖 $p$ 和模型。特别 $p=3/2$ 时 $\rho=0,\ \nu=11,\ B=A_R$。无须假设存在任何指数，若 $1<s\le3/2$，则
$$
 \boxed{\displaystyle
 \limsup_{R\to\infty}\frac{-\log d_R}{\log R}
 \le\min\left\{3-\frac{2(3-s)}{5-2s},\
                   3-\frac{2s}{(5-2s)(2-s)}\right\}.}                \tag{2}
$$
第二项在 $s>3-\sqrt3$ 时严格改善第一项。与[纪录的上界 (3)](slowdeficit.md)相比，这里左侧取上极限。两式都没有排除 $d_R$ 缓慢趋零。

## 选择内壳

在 $j\le R$ 有 $g(j)\lesssim B(1+j)^{-p}$。设 $Y_R=\sum_{j=1}^R jg(j)$。由[临界反射估计 (2)](../os/reflection.md)有 $X_R Y_R\gtrsim R^2$，这是本页所需的临界性输入。由 $g(j)\lesssim X_j/j^3$，在 $j=(X_R/B)^{1/(3-p)}$ 处分段求和。此数在 $[1,R]$ 内，得到
$$
 Y_R\lesssim_p B^{1/(3-p)}X_R^{(2-p)/(3-p)},\qquad
 X_R\gtrsim_p R^{2(3-p)/(5-2p)} B^{-1/(5-2p)} .                       \tag{3}
$$
分成二进壳，壳的内半径取 $r=1,2,4,\ldots\le R$，最外一壳截在 $R$。由 $G(x)\le g(|x|_\infty)$，选一壳使
$$
 r^3g(r)\gtrsim X_R/n,\qquad X_r\gtrsim X_R/n,\qquad
 r\gtrsim_p (R/B)^{2/(5-2p)} n^{-1/(3-p)}.                            \tag{4}
$$
原点一项可并入第一壳，因为 $g(1)>0$。末式由 $X_r\le B r^{3-p}$ 及 (3) 得出。由临界红外界 $X_j\lesssim j^2$ 知 $B\lesssim R^{p-1}$，故半径 $r$ 随 $R$ 趋于无穷。

## 在内壳上用平均停止面

在 $Q_r$ 上取 $f$ 为正的常值，按点积方差一定标。记 $M=\sum f_i z_i$，$H_f(y)=\langle M^2\bar z_y^2\rangle$，$Z_f=\sum_{Q_{2r}}H_f$。在 $Q_r$ 中取各含 $\gtrsim r^3$ 个点的两小盒，使任意跨盒端点 $u,v$ 的无穷距离至少为 $r/4$，一范数距离至多为 $r$。例如沿第一轴在 $\pm (r/4)e_1$ 附近取半径 $r/32$。于是 $G(u-v)\ge g(r)\gtrsim a_r/n$，末步用 $X_r\le X_R$。

把[平均停止式 (4)–(5)](slowdeficit.md)中的停止半径区间改为 $[r/32,r/16]$，浅层深度取 $j<l$，$l\le r/256$。入步仍有距离为 $r$ 的固定比例的差分估计，停止点距 $v$ 至少 $3r/16$。故同一证明给出
$$
 g(r)\le C r a_r^2\sum_{j<l}(j+1)g(2j)
        +C a_r r^{-1}Z_f\sum_{j=l}^r g(2j) .
$$
两和均只计非负整数。上界 $g(2j)\lesssim B(1+j)^{-p}$ 对 $j\le r$ 仍成立，超出 $R$ 后用单调性。取
$$
 l=\left\lfloor c_p\left(\frac{r^{p-1}}{n B^2}\right)^{1/(2-p)}\right\rfloor.
$$
因为 $(p-1)/(2-p)\le1$ 且 $B\ge1$，上式满足几何限制。第一项至多 $C_p a_r B^2 r^{1-p} l^{2-p}$，取 $c_p$ 足够小便至多为 $g(r)/2$。若 $l=0$ 直接全用深层界。故
$$
 Z_f\gtrsim_p \frac{r(1+l)^{p-1}}{nB},\qquad
 \sum_{Q_{2r}}H_f^2\gtrsim_p n^{-C_p} B^{-2p/(2-p)}
                         r^{-1+2(p-1)^2/(2-p)}.                     \tag{5}
$$

## 共同访问的上界

写 $D_*=B^2 r^{3-2p}\ge1$。在 [奇数共同标记](jointgate.md)的式 (1) 中取尺度 $r$，窗口 $Q_{2r}$，二点参数 $B r^{-p}$。该式对 $Gf$ 的要求由 $(Gf)_i\lesssim\sqrt{a_r}$ 得到。若 $p<3/2$，由该文式 (2) 立即有
$$
 \sum_{Q_{2r}} H_f^2 \le C_p D_* d_r\, n^{C_p}.                       \tag{6}
$$
这里用 $d_r\gtrsim a_r\ge r^{-3}$，由[三条同窗腿下界](../dimer-hit/rigidity.md#三条同窗腿的增强)给出。

若 $p=3/2$，用增长的矩阶代替二矩。对任意整数 $q\ge2$ 取奇数 $m=2q+1$，$H=m^2$，分格比例 $L$ 为至少二的二次幂。沿用[二进分格证明](jointgate.md#二进分格与全阶矩)的 $N_D$，它只在同号配对事件上计入共同访问门。若 $D$ 边长为 $t\ge L$，按该文逐样本二择及奇数标记计数，
$$
 \mathbb E N_D^q
 \le (54H^2)^q \sum_i \mathbb E N_{D_i}^q
      +(C m^4 L^3)^m (t/r)^3 D_*^q .                                  \tag{7}
$$
具体地，远点元组数期望至多 $(C m^2 L^3)^m(t/r)^3D_*^m$，在 $N_D>D_*$ 的远点情形乘 $2H^m D_*^{q-m}$，小值用 $D_*^{q-1}\mathbb E N_D\lesssim(t/r)^3 D_*^q$。近点情形用 $N_D\le54H^2\max_i N_{D_i}$。在末盒 $t<L$ 用 $N_D^q\le L^{3(q-1)}N_D$。以上先在固定 $R,r,q,L$ 的充分大有限自由盒中，用盒内方差一定标，常数一致。

由 (7) 逐层迭代，每层体积和不变，层数至多 $C(1+n/\log L)$。取 $q$ 次根得
$$
 \|N_{Q_{2r}}\|_q\le C D_*
   \exp\big(C[\log L+(1+n/\log L)\log(2q)]\big).
$$
取 $q=\max(2,\lceil\sqrt n\rceil)$ 和 $\log L\asymp\sqrt{n\log(2+n)}$。用 Hölder 和事件支撑，再送自由盒到无穷，得
$$
 \sum_{Q_{2r}} H_f^2
 \le C D_* \exp(C\sqrt{n\log(2+n)})d_r^{1-1/q}
 \le C D_* \exp(C'\sqrt{n\log(2+n)})d_r .
$$
末步仍用 $d_r\gtrsim r^{-3}$。这就给出 (6) 在边界时的相应替换。

## 合并不交小窗

用 $E_p(R)$ 表示 (1) 分段中的损失因子，常数允许在各步调整。由 (5) 和 (6) 或其边界替换，
$$
 d_r\gtrsim_p B^{-4/(2-p)} r^{-b(p)} E_p(R),\qquad
 b(p)=\frac{2(3-2p)}{2-p}.
$$
现在在 $Q_R$ 内放置 $\gtrsim(R/r)^3$ 个不交的半径 $r$ 平移盒。[荷四点缺损](../switch/identity.md)逐项非负，未定标四阶亏损至少是各盒未定标亏损之和。因方差 $S_t\asymp t^3 X_t$，
$$
 d_R\gtrsim (R/r)^3 (S_r/S_R)^2 d_r
      \gtrsim (r/R)^3 n^{-2} d_r .
$$
此处无独立性要求。把 $3-b(p)=p/(2-p)>0$ 和 (4) 代入，吸收对数损失即得 (1)。有限多个小半径由单点下界补齐。让 $p$ 从下方趋于 $s$，其间对每个固定 $p<s$ 有 $B=O_p(1)$。由 (3) 与 $d_R\gtrsim a_R$ 得 (2) 第一项，由 (1) 得第二项。全程先作固定参数下的尺度极限。

同样的 (1)、(2) 适用于每个固定非负非零光滑紧支撑测试 $\varphi(x/R)$ 的归一化亏损，常数可依赖测试。取测试严格大于一个正常数的小立方体，在其内部放半径 $\lfloor c_\varphi R\rfloor$ 的平移盒，$0<c_\varphi<1$。未定标四阶亏损由该盒从下控制，方差由外包盒从上控制，粗倍增给内外方差可比。缩小尺度也只会减小 $B$。此处的结论取充分大的 $R$，以保证测试在格点上不恒为零。

(1) 在 $p=3/2$ 时仍允许 $\exp(-c\sqrt{\log R})$ 的亏损。要由这条路线证明非高斯子列，需要进一步控制共同访问的集中，或使普通开迹的访问下界有相应的增强。
