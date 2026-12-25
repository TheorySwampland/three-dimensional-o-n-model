# 用交错根控制随图增大的场和二荷涨落

**研究推导，待复核。** 有限零场铁磁球面图列，固定 $N\ge3$，点半径可不同，记入自旋 $s_i$。用一根纵轴和一根横轴，$X_i=\sqrt2\,s_i^1$，$z_i=s_i^1+\mathrm i s_i^2$。非负窗 $f,v$ 均可随图变。记
$$
 M=X_f,\quad Q=\sum_i v_i z_i^2,\quad
 \langle M^2\rangle=1,\qquad
 d=1-\langle M^4\rangle/3=\eta^4\longrightarrow0,\qquad
 R(t)=\langle e^{tM}\rangle .
$$
$\langle\cdot\rangle_t$ 表用 $e^{tM}$ 倾斜归一。下文用 $x=t^2$，$[x]$ 取一次系数。定义
$$
 \langle z_i^2\rangle_t=x b_i(x)/2,\qquad
 B(x)=\sum_i v_i b_i(x),\qquad
 m(x)=\langle |Q|^2\rangle_t,\qquad K=m(0).
$$
这些量在零点解析，复变量处按商理解。假定 $K$ 有界，$B(0)\to B_*$，$[x]m(x)\to L_*$。在[临界应用](apply.md)中取 $B_*=1,L_*=2$。

## 结论

任取 $t\to\infty$ 且 $\eta t^2\to0$，则
$$
 \boxed{\begin{aligned}
    \langle Q\rangle_t/t^2&\to B_*/2,\\
    \operatorname{Cov}_t(\Re Q,M)/t&\to B_*,\qquad
                               \operatorname{Var}_t M\to1,\\
    \limsup t^{-2}\operatorname{Var}_t(\Re Q)&\le L_*/2.
 \end{aligned}}                                                     \tag{1}
$$
特别若 $L_*=2B_*^2$，有
$$
        t^{-1}(\Re Q-\langle\Re Q\rangle_t)
                    -B_*(M-\langle M\rangle_t)\to0
                              \quad\text{于带场均方}.                \tag{2}
$$
以下加强[逐点对判别式](../../larger/pair.md#两个二次因子的判别式)为相对于 $\eta$ 的误差估计。无需振幅格条件。

## 二荷插入的低次部分

在[独立正负荷的稳定多项式逼近](../../../continuity/cone-source.md#两个独立荷源及定向作用)上先计算。各源同取 $tf/\sqrt2$，归一化无插入多项式为
$\prod_j(1+\lambda_j x)$，参数降序，末尾补零。逼近阶数趋于无穷时
$$
              \sum\lambda_j\to1/2,\qquad
              \sum\lambda_j^2\to\eta^4/4 .
$$
所以每图可取充分好逼近使 $\lambda_1\le\eta^2$。有限图 $d>0$，由单窗有界非退化及 Lee–Yang 乘积即可。可先用严格正窗、连通图，再按连续性撤去。

按[两侧交错 (4)](../../../large-charge/uniformtilt.md#保留两侧的交错)，同号 $h$ 枚标签除去原点幂后的根参数满足 $\lambda_{j+h}\le\mu_j\le\lambda_j$，因而
$$
 \frac{\prod(1+\mu_j x)}{\prod(1+\lambda_j x)}
   =1+O_h(\eta^2|x|)\quad (|x|\eta^2\le1/4).
$$
确实两列差的总和至多 $h\eta^2$，逐因子取解析对数即可。正实轴上比值在 $(1+x\eta^2)^{-h}$ 与一之间。特别 $b_i(x)=b_i(0)(1+O(\eta^2|x|))$，小圆盘略缩后 $|b_i'(x)|\lesssim \eta^2 b_i(0)$。

对 $m_{ij}(x)=\langle z_i^2\bar z_j^2\rangle_t$，有两正两负，$\lambda_{l+2}\le\mu_l,\ \mu_{l+2}\le\lambda_l$。将分子最前两根连同常数项单独留下，其余逐个与分母相除，便有
$$
    m_{ij}(x)=(k_{ij}+q_{ij}x+p_{ij}x^2)H_{ij}(x),
    \qquad k_{ij},q_{ij},p_{ij}\ge0,\quad
    H_{ij}(x)=1+O(\eta^2|x|).                                      \tag{3}
$$
因余下参数夹在 $\lambda_{l+4}$ 与 $\lambda_l$ 之间，同一证明适用。取逼近极限可逐对抽取系数，因为在一处 $H_{ij}(1)\ge (1+\eta^2)^{-4}$，其余小圆盘上有正规族界。令
$$
        D_{ij}=m_{ij}(1)+b_i(0)b_j(0).
$$
三系数均为 $O(D_{ij})$，并有
$\sum v_i v_j D_{ij}=m(1)+B(0)^2=O(1)$，用[物理非负读数 (1)](../../armmass/imaginary.md#两种非负性)。$D_{ij}=0$ 项取零。

## 带误差的判别式

逐对有
$$
                  4p_{ij}\le b_i(0)b_j(0)+C\eta D_{ij}.             \tag{4}
$$
写 $D=D_{ij}>0$，$a=\sqrt{b_i(0)b_j(0)/D}$，$p=p_{ij}/D$。若 $p\le C_0\eta$ 则已足够，以下取 $p>C_0\eta$。若 $a^2\ge4p$ 也已足够。先设两个 $b$ 均正。取 $\lambda,\mu>0$ 使
$$
      \lambda\mu D=\eta^2/p,\qquad
              \lambda b_i(0)=\mu b_j(0)=\eta a/\sqrt p .
$$
函数
$$
  1+\lambda x b_i(x)/2+\mu x b_j(x)/2+\lambda\mu m_{ij}(x)
$$
在 $|x|\le 4/\eta$ 中只能有负实零点。事实上充分小 $\eta$ 时分母在该盘无零，分子由[两个二次因子的稳定性](../../larger/pair.md#两个二次因子的判别式)在 $\Re t>0$ 无零，并且关于 $t$ 偶。令 $x=y/\eta$。在 $|y|\le4$ 上，这个函数为
$$
                     1+(a/\sqrt p)y+y^2+O(\eta/p).
$$
这里 $a/\sqrt p<2$，$p$ 一致有界，(3) 中常数和一次项给 $O(\eta^2/p+\eta/p)$，尾部商给 $O(\eta)$。取 $C_0$ 足够大，圆周上误差严格小于二次式的模，因为该模至少 $16-8-1$。由 Rouché 定理盘内有两个零点，故至少有一个实零点。二次式在该点的值至多 $C\eta/p$，其实轴最小值为 $1-a^2/(4p)$，即得 (4)。若先把窗或耦合正则化，逐对取聚点即可，(3)、(4) 对同一组系数成立。

## 纵向方差

写 $q=\sum v_i v_j q_{ij}$，由 (3) 的零点导数，$q=[x]m+O(\eta^2)$。因此对 $x\to\infty,\ \eta x\to0$，
$$
      m(x)\le K+qx+\tfrac14 B(0)^2x^2
                 +O(\eta x^2+\eta^2 x(1+x)^2)
            \le \langle Q\rangle_t^2+L_*x+o(x).
$$
只用 $m$ 会损失一个二倍因子。固定负荷源，正荷源多项式有非负系数且实稳定，沿非负点逐次求导的异坐标对数二阶导数非正，同一坐标也由实根性成立。可参阅[同号抽对](../../traceaxis/direction.md#一条可用的多标签比较)。故沿一个标签表求导只会使下一枚正荷的对数导数下降，逐枚相乘给
$$
         0\le\langle Q^2\rangle_t\le\langle Q\rangle_t^2 .
$$
于是 $\operatorname{Var}_t(\Re Q)\le(m(x)-\langle Q\rangle_t^2)/2$。又 $\operatorname{Cov}_t(\Re Q,M)/t=B(x)+xB'(x)$，给出 (1) 的相应两项。单窗乘积直接给 $|\operatorname{Var}_t M-1|\lesssim t^2 d$，得其余结论。

这里真正的有限图输入是 (4)。只知道四次系数在固定场极限中取等，不足以把 $t$ 换为随图发散的量。
