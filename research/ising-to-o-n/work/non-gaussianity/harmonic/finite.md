# 余空间只有有限多个边界模时的混合收缩

**研究推导，待复核。** 在[临界主空间的混合](schur.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录和同一共同子列上，继续用该页的 $m,r,Y,M,X,\mathcal B,C,D,S,A,L,R_0,A_*$。

## 结论

假定存在固定 $0<\delta<1$ 和整数 $J\ge0$，使余空间压缩 $S$ 满足
$$
               \boxed{\quad
                   \#\{j:|\lambda_j(S)|>1-\delta\}\le J .
                       \quad}                                      \tag{1}
$$
按重数计。则[临界混合的压强式 (2)](schur.md#条件和结论)仍然成立，误差在 (1) 的类内一致，不需要 $L+\tau I\succeq c(A+\tau I)$。特别地，$S$ 的范数与一保持固定距离时，可容许 $L=0$ 的方向同 $A$ 的各种不同尺度并存。

## 同一平移下拆成两份

写
$$
       d\nu_y=(2\pi\epsilon^2)^{-r/2}
                 e^{|M|^2/2-|M-y|^2/(2\epsilon^2)}\,d\mathbb P^{\otimes m},
   \qquad
       Q(B,l)=\int e^{X^{\mathsf T} B X/2 +l^{\mathsf T}X}\,d\nu_y .
$$
平滑宽度 $0<\epsilon\le1$ 固定。取 $a=(I-S)^\dagger Dy$。对任何层对角块为零的实对称收缩 $B$，[全纯平移 (3) 与逐点报告 (4)](schur.md#平移复高斯的收缩)给
$$
       Q(B,(I-B)a)\le
                   C_\epsilon e^{a^{\mathsf T}(I-B)a/2-c\tau|y|^2}.  \tag{2}
$$
若 $a$ 含有 $I-B$ 的核分量，两侧均不变。

以 $E$ 为 (1) 中至多 $J$ 个特征向量张成的空间。逐层把 $E$ 的各分量张成的子空间作正交直和，记所得投影为 $U$。于是 $\operatorname{rank}U\le mJ$ 且 $U|_E=I$。设
$$
         S_0=U S U,\qquad S_1=(S-t S_0)/(1-t),
                     \qquad 0<t\le\delta/2 .
$$
这两阵都保持层对角块为零。$S_0$ 是收缩，$S_1$ 在 $E$ 上等于 $S$，在 $E^\perp$ 上的范数至多 $(1-\delta+t)/(1-t)\le1$。令
$$
       d=a^{\mathsf T}(I-S)a,\quad
       d_j=a^{\mathsf T}(I-S_j)a,\quad l_j=(I-S_j)a\qquad(j=0,1).
$$
由于 $S_0$ 在 $E^\perp$ 上的范数至多 $1-\delta$，
$$
        t d_0+(1-t)d_1=d=y^{\mathsf T}(A-L)y,\qquad
           d_0\ge(\delta/2)d,\qquad \|l_0\|\le C_\delta |y| .
$$
最后一步在 $E$ 上用 $l_0=Dy$ 的对应分量，在 $E^\perp$ 上用 $a$ 的对应分量至多为 $\delta^{-1}\|Dy\|$。由 Hölder，
$$
              Q(S,Dy)\le Q(S_0,l_0)^t Q(S_1,l_1)^{1-t}.            \tag{3}
$$
两项的平移费用按原比例精确相加。下面只改善第一项，不要求 $a$ 自身有界。

## 有限秩部分

置 $b_\eta=\log(1/\eta)$。给定固定 $H$，对 $|\eta y|\le H\sqrt{b_\eta}$ 有
$$
    Q(S_0,l_0)
      \le C_\epsilon e^{d_0/2}
        \left(
          e^{-c d_0+C|\eta y|^4}+e^{-c b_\eta^4}
        \right).                                                    \tag{4}
$$
常数可依赖固定的 $\delta,J$。把 $S_0$ 谱分解为 $R-N_0$，$R,N_0\succeq0,\ R N_0=0$。负部分在 $a$ 处取切线，
$$
          -X^{\mathsf T}N_0 X/2
                  \le -a^{\mathsf T}N_0 X+a^{\mathsf T}N_0 a/2 .
$$
正部分用像空间上的标准实高斯 $g$ 写成线性场。记
$$
           b=(I-R)a,\qquad w=b+R^{1/2}g,\qquad
                          n=\operatorname{rank}R .
$$
有 $\|b\|\le \|l_0\|$。由于 $\epsilon\le1$，恒有
$|M|^2/2-|M-y|^2/(2\epsilon^2)\le y^{\mathsf T}M-|y|^2/2$。以 $p$ 表所有独立层的对数配分，$v y$ 表逐层主模场，得
$$
    Q(S_0,l_0)\le
       C_\epsilon \int_{\mathbb R^n}
        \exp\big\{a^{\mathsf T}N_0 a/2-\|g\|^2/2+
                            p(v y+w)-|y|^2/2\big\}\,\frac{dg}{(2\pi)^{n/2}} .
$$

当 $\eta\|g\|\le b_\eta^2$ 时用[任意空间方向的实场谱隙 (2)](residual.md#两个范围)。有某个 $\alpha<1$，使 $p(v y+w)-|y|^2/2\le\alpha\|w\|^2/2+C|\eta y|^4$。将所得上界放大到全空间积分。行列式因 $n\le mJ$ 一致有界，且
$$
       a^{\mathsf T}N_0 a +\alpha b^{\mathsf T}(I-\alpha R)^{-1} b
                          \le \frac{1+\alpha}{2}\,d_0 .
$$
逐个 $S_0$ 的特征值 $\lambda$ 检查，$\lambda\ge0$ 时左、右二次型中左式与 $d_0$ 的比至多 $\alpha$，因为 $\alpha(1-\lambda)/(1-\alpha\lambda)\le\alpha$，在 $\lambda=1$ 时二者同为零。负特征值时比为 $(-\lambda+\alpha)/(1-\lambda)\le(1+\alpha)/2$。得 (4) 第一项。

其余 $g$ 用[全实场上界 (1)](residual.md#两个范围)，并用
$$
 \begin{aligned}
     a^{\mathsf T}N_0 a+\|w\|^2-\|g\|^2
       &=d_0-\|(I-R)^{1/2}(g-R^{1/2}a)\|^2,\\
        g-R^{1/2}w&=(I-R)(g-R^{1/2}a).
 \end{aligned}
$$
故全实场界多出的 $-c\tau\|w\|^2$ 连同第一行扣除的平方，足以支付 $-c'\tau\|g\|^2$。在 $\eta\|g\|>b_\eta^2$ 积分得
$C\eta^{-n}e^{-c' b_\eta^4/2}$ 的因子。缩小常数即得 (4) 第二项。

## 主积分的无穷远

归一以后要积的函数是
$$
       F(u)=e^{-y^{\mathsf T}A y/2} Q(S,Dy),
                           \qquad y=R_0 u .
$$
由 (2) 有 $F\lesssim_\epsilon e^{-c|\eta y|^2}$。因 $du\le C\,dy$，在 $|\eta y|>H\sqrt{b_\eta}$ 上的积分至多 $C_\epsilon\eta^{-r}e^{-cH^2 b_\eta/2}$。先选固定 $H$ 充分大，令这一项趋零。

在余下区域取 $t=(\delta/2)/(1+|\eta y|^4)$。由 (2)–(4) 及 $L\succeq0$，
$$
 \begin{aligned}
      F(u)&\lesssim_\epsilon
           e^{-y^{\mathsf T}Ly/2-c|\eta y|^2}
            \left(e^{-c t d_0+C t|\eta y|^4}
                        +e^{-c t b_\eta^4}\right)\\
        &\lesssim_\epsilon
            \exp\left\{-c'|\eta y|^2-
                            \frac{c'|u|^2}{1+|\eta y|^4}\right\}
                             +e^{-c_H b_\eta^2}.
 \end{aligned}
$$
这里 $|u|^2=|\eta y|^2+y^{\mathsf T} L y+d$。在最后一行，首项在 $|u|\ge1$ 时至多 $e^{-c''|u|^{2/3}}$，按 $|\eta y|^2$ 是否超过 $|u|^{2/3}$ 即见。次项的积分趋零，因该区体积至多 $C_H\eta^{-r} b_\eta^{r/2}$。

到此得所需一致尾界。[紧集内的逐层替换](schur.md#在主磁参数上作固定宽度的平滑)只用 $d\le|u|^2$，替换后由夹心 Schur 补的谱隙有高斯包络。于是平滑配分有正确的极限式。最后照[撤去平滑](schur.md#去掉平滑)证明结论。

若 $S$ 同时有无界多个贴近收缩边界的模式，(4) 中的积分维数可能随图发散。此时本页的估计没有给出一致的尾界。
