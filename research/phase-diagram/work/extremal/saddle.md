# 并联热核的 Abel 积分在整条虚角上的一致估计

研究推导，待复核。沿用[频移公式](abel.md)的 $a,m,b,P,\phi,c_t$。取固定 $p\ge2$，$p$ 条并联热核的时间 $\mathbf t=(t_1,\ldots,t_p)$，记
$$
         R=\left(\sum_{\ell=1}^p 1/t_\ell\right)^{-1},\quad
         T=\max t_\ell,\quad
         K(x)=\prod_\ell k_{t_\ell}(x),\quad
         C_{\mathbf t}=R^a\prod_\ell(c_{t_\ell} t_\ell^{-a}),\quad
         \sigma=(p-1)a .
$$
令 $T\downarrow0$，不限制时间比。以下 $z=u+\mathrm i v$，$u$ 对应角的虚移，$B_K=(\mathcal A K)(\cosh z)$。

## 结论

存在 $0<\delta<1$，在 $|v|\le2\delta$、**一切实数** $u$ 上一致有
$$
 \boxed{\qquad
       B_K(z)=C_{\mathbf t} e^{z^2/(4R)}
                      P(z)^\sigma(1+O(T)).
       \qquad}                                                       \tag{1}
$$
取实轴为正的支。另对任意固定 $0<\eta<\pi$ 有 $c_\eta>0$，在 $\eta\le|v|\le\pi+\eta/4$ 上
$$
       |B_K(u+\mathrm i v)|\le C_\eta C_{\mathbf t}
           P(u)^\sigma\exp\big(u^2/(4R)-c_\eta/R\big).
                                                                        \tag{2}
$$
后一估计只需 $T$ 充分小，可依赖 $\eta$。大虚移时仅用正系数取模会失去指数间隙，需保留高斯频移。

## 有界虚移

固定任意 $W$。在 $|u|\le W$，(1) 用[单核估计 (4)](abel.md#实轴有界部分)于 $\mathcal A K$ 的积分。将积分在 $y_0<1$ 分开，先取 $y_0$ 足够靠近一，使每条热核的单核估计在 $y_0$ 至 $\cosh z$ 的一小复邻域上可用。实线段至 $y_0$ 用 $K$ 递增，按 $K(y_0)$ 估计。余段以 $\phi$ 的一次展开作 Gamma 积分，正如单核证明的末段。所有指数之和为 $\phi/R$，各单核给的相对误差共为 $O(T)$，积分主因子为 $(R/P(z))^a$。这就是 (1)。

对 (2)，由 $K$ 在 $-1$ 的非负展开，有
$$
      |B_K(u+\mathrm i v)|\le(\mathcal A K)(\cosh u+\cos v-1).
$$
右侧的实数自变量在 $[-1,\cosh u-c_\eta']$ 内。先固定足够小 $\tau>0$，将上界在 $u$ 靠近零时增至 $x=1-\tau$；在其它 $u$ 时也可把 $x$ 至少提高至此值。具体取 $x=\max(1-\tau,\cosh u+\cos v-1)$，仍有 $x\le\cosh u-\min(\tau,c_\eta')$。实积分由 $C_W K(x)$ 控制。取 $\tau$ 使上面单核估计覆盖该段，则 $\phi(x)\le u^2/4-c_{\eta,W}$，多余的 $R^{-a}$ 由指数吸收。

## 无界虚移时的线段

以下只写 $u\ge W$，负侧用偶性。$W$ 取充分大的常数。用
$$
          y=-1+e^{-s}(1+\cosh z),\qquad s\ge0 .
$$
在 $0\le s\le u/2,\ |v|\le \pi+1$，有连续的支 $y=\cosh z_s$，$z_0=z$，且
$$
 \begin{aligned}
     z_s&=z-s+O(e^{-u}(e^s-1)),\\
     \partial_s z_s&=-\coth(z_s/2)=-1+O(e^{s-u}),\\
     \Re(z_s^2-z^2)&\le -c u s .
 \end{aligned}                                                       \tag{3}
$$
可由 $\cosh(z_s/2)=e^{-s/2}\cosh(z/2)$ 及反双曲余弦在大模处取对数支得到，也可从第二式连续延拓。各支在上下两侧越过负实轴时按同一条路径延续。若 $\eta\le|v|\le\pi+\eta/4$，则 $\Im z_s$ 到 $2\pi\mathbb Z$ 的距离仍至少为 $c\eta$。这是因为在 $|v|\le1$ 时第一行的虚部误差还可多乘 $|v|$，由关于实轴的对称及解析性即得。

在 $s\ge u/2$ 时，$|1+y|\le C e^{u/2}$。对热核及 $F_t^{(m)}$ 的正展开分别取模，前者至多 $k_t(Y)$，后者至多
$$
                       |1+y|^{-b}(1+Y)^b F_t^{(m)}(Y),
                   \qquad Y=\cosh(3u/4).
$$
这些上界将用于截去线段的远端。具体 $k_t(Y)$ 也可先由 (3) 型的[单核反变换](abel.md#反变换)及 $F_t^{(m)}$ 的正系数上界估计，得
$k_t(Y)\le C(1+Y)^b F_t^{(m)}(Y)$，$b=0$ 时取等。故只需在大的正实位置控制 $F_t^{(m)}$，没有递归使用待证的 $k_t$ 渐近。

## 远处的单核

按[高斯频移 (2)](abel.md#热核的有限个缺频)，每次以 $x=\cosh z$ 求导即用 $(\sinh z)^{-1}\partial_z$。在 $u\ge W/3$ 及 $|v|\le1$ 时得
$$
       F_t^{(m)}(\cosh z)=c_t t^{-m} e^{z^2/(4t)}
                               P(z)^m(1+O(t/u)).
                                                                    \tag{4}
$$
事实上第 $j$ 个移位项求 $m$ 次导后的绝对值至多
$$
   C c_t t^{-m}e^{-mu}(u+1+|j|)^m
                \exp\left(\frac{u^2-(v+2\pi j)^2}{4t}\right).
$$
主项中导数未全落在指数上的项至多付相对 $C t/u$。缺频项的固定指数增长被 $e^{u^2/(4t)}$ 吸收。故当 $\eta\le|v|\le\pi+\eta/4$，另有将 (4) 中 $P(z)^m$ 换作 $P(u)^m$、指数实部换作 $u^2/(4t)-c_\eta/t$ 的模上界。该界同样适用于 $z_s$，用 (3) 所给的虚部间隔。

对 (4) 应用反变换，得到
$$
      k_t(\cosh z)=c_t t^{-a} e^{z^2/(4t)}
                            P(z)^a(1+O(t/u))\quad(|v|\le1/2).
                                                                    \tag{5}
$$
并且在 (2) 的角范围内，模至多为
$C_\eta c_t t^{-a} P(u)^a\exp(u^2/(4t)-c_\eta/t)$。
给出 $b>0$ 的积分细节。反变换的权为
$$
          (1+\cosh z)^b (1-e^{-s})^{b-1} e^{-s}\,ds/\Gamma(b).
$$
在 $s\ge u/2$ 用上节末的 $Y$ 及 (4)，$\int_{u/2}^\infty e^{-(1-b)s}ds$ 有界。相对 $c_t t^{-a}P(u)^a e^{u^2/(4t)}$，费用至多固定幂的 $u,1/t$ 乘
$\exp(Cu-c u^2/t)$，可忽略。在近段使用 (3)，有 $|P(z_s)/P(u)|\le C e^s$；在离开主角的区域，指数另有 $e^{-c_\eta/t}$，故按 $s$ 积分只付 $C(t/u)^b$ 乘上述权的常数因子。主角范围作一次展开，写
$$
             L(z)=(1+\cosh z)P(z)=\tfrac12 z\coth(z/2),
     \qquad z_s^2/4=z^2/4-sL(z)+O(s^2).
$$
这里 $\Re L\gtrsim u$，余项一致由 (3) 再求导得到。$\left|P(z_s)^m/P(z)^m-1\right|\le C s e^{Cs}$。故以 $e^{-sL/t}$ 作积分，误差按
$C(s+s^2/t+t/u)e^{Cs-cus/t}$ 积分，均为相对 $O(t/u)$。主因子为 $(1+\cosh z)^b(t/L)^b=(t/P(z))^b$，即得 (5)。

## 返回并联

现在将 (5) 相乘后应用 $\mathcal A$，积分权换成
$(1+\cosh z)^a(1-e^{-s})^{a-1}e^{-s}ds/\Gamma(a)$。先取 $|v|$ 足够小，使 $|\Im z_s|\le1/2$。在 $s\le u/2$，上节同一 Gamma 积分把 $t$ 换成 $R$，$m$ 换成 $pa$，$b$ 换成 $a$。近段积分给 $(R/P(z))^a$ 及相对 $O(T/u)$ 的误差。$s\ge u/2$ 时，在 $Y$ 用 (5) 给各单核上界，乘积中指数损失 $\exp(-c u^2/R)$ 足以吸收 $e^{Cu}$ 与 $R^{-a}$。于是 (1) 成立。主角以外在各因子用 (5) 后的指数上界和 (3)，完全相同的积分即给 (2)。最后固定 $W$ 并合有界段，取得统一的 $\delta$。
