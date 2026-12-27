# 齐次小场与真实环带的定标

研究推导，待复核。沿用[三分量减轴带](../loading/triple.md#真实减轴带)和[四分量减平面带](../enhancement/interior.md#结论)。最近邻三维，$N=3,4$，活动平面 $P=X+\mathrm iY$ 的耦合为 $\beta$，其余轴为 $\beta-q$。假设
$$
      \beta\in\mathcal D_N,\qquad 0<q_*<\beta,\qquad
                    M(\beta,\beta-q_*,0)=0 .                       \tag{A}
$$
$M$ 指压强对活动场 $hX$ 的右导数。此处需要实际正减量的无序。单从 $\beta\in\mathcal D_N$ 及 $m_*(\beta)=0$ 还不能进入本页。

## 结论

使用[齐次场记号](../enhancement/spar.md)。在几乎每个 $q\in(0,q_*)$，$g_j,b_j^2$ 为零场沿轴的活动一、二荷二点，$a_j=\sqrt{g_j},\ h_j=(j^3 a_j)^{-1}$。写 $m(h),U(h)$ 为真场下的 $X_0,P_0^2$ 期望，上横线指先抽零场表，再在条件角图加同一齐次场。对全部充分小的 $h$、充分大的整数 $j$，
$$
 \boxed{\begin{aligned}
           h m(h) s(h)^3&\asymp1,\qquad
          s(h)=\max\{l:m(h)\le\epsilon a_l\},\\
            m(h_j)&\asymp\bar m(h_j)\asymp a_j,\qquad
            U(h_j)\asymp\bar U(h_j)\asymp b_j .
 \end{aligned}}                                                     \tag{1}
$$
$\epsilon$ 为上述原文的小常数。故[原表角图的环带及标准柱](../enhancement/beam.md#结论)在任一多项式区域内，除去任意幂小的表概率，曲率一致有界。

对**所有** $0\le q<q_*$，记 $H_q(R)$ 为 $Q_R,S_{4R}$ 两端分别硬钉活动方向、其余自旋按真实球面模型积分时的相对转角曲率。有
$$
                  \boxed{\quad \sup_R H_q(R)<\infty .\quad}         \tag{2}
$$
常数可在 $0\le q\le q_0<q_*$ 一致。特别包括原温零减量。对 (1) 的好参数，若 $W_R$ 为 $Q_R$ 内原点在全 $X$ 正外界下的真实活动磁化，$\theta_R$ 是[外端半径取一的原表读数均值](../enhancement/dock.md)，则
$$
             \boxed{\quad W_R\asymp\theta_R\asymp a_R,\qquad
                            H_q(R)\asymp1 .\quad}                    \tag{3}
$$
没有在 $q=0$ 使用带内几乎处处的相对幂。

## 一次和接场斜率

取[三分量的相对幂](../loading/ratio.md)或[四分量的二荷幂](../enhancement/valve.md)及相应好参数的共同满测集。反设有 $h\downarrow0$ 使 $\tau=hms^3\to0$。令 $\lambda=hm$，从无限格的真实有场表中取边长 $\lceil h^{-10}\rceil$ 的盒，只将给定表的角图截成自由盒。给定任意 $\varepsilon>0$，在[一次和的删点步骤](../rowfield/weight.md#删点)结束时，尚不作平移分块，直接取所得的 $A'$。以 $V$ 表体积，$L^\Lambda$ 为此有限角图的横向二荷核，则
$$
   E|\Lambda\setminus A'|\le\varepsilon V,\qquad
   \frac{\lambda}{VU^2} E\sum_{i,j\in A'} L^\Lambda_{ij}
       \le \frac1V E\sum_{i\in A'} K_\varepsilon
       \le K_\varepsilon .
$$
这正是[保留点的一次和 (1)](../distant/criterion.md#只需要一次和)。再删至多 $\varepsilon V$ 的平均个数，在 $|i-j|_\infty>s$ 得其 (2)。因 $U\asymp b_s$，已达到[有限自由盒检验 (R)](../enhancement/keel.md#只在截断角图上验证的充分条件)。该检验先在当前表固定选出的集合，再微分角期望。漏点费只按导数的二阶矩支付，最后才用[真实导数比较](slope.md#三种取表次序)。该处 (3) 排除反设，并给 (1) 的真实场结论。两份上横线由同一导数比较的零阶版本得到。

## 两种表与原温

式 (1) 给[原表标准柱的前提 (M)](../enhancement/beam.md#结论)。从而原表的平均环带曲率有统一上界，还可用该页在单表多项式区域内的结论。三分量的移用见[三分量相对幂的末项](../loading/ratio.md#逐环节移用)。固定 $q_0<q_*$，取一个 $q_0<q'<q_*$ 的上述好参数，按[原表扭转传到真实扭转 (1)](relay.md#结论)即得 (2)。该证明中被动耦合下界为 $\beta-q'$、减量差下界为 $q'-q_0$，可同时处理整个闭区间。这里只传了真实环带上界，未对真实自由侧壁柱作增边比较。

## 一臂

以下回到好参数。在原来的大周期图，以 $A=Q_R,\ B=S_{4R}$，把 $B$ 钉到 $X$，在 $A$ 施加 $tX$，$t>0$。由[正交代价 (1)–(2)](angle.md)及[源强比较](relay.md#曲率的分片和等分)，
$$
    t\sum_{x\in A} E[X_x\mid X_B]
       \le\log E[\exp(t\textstyle\sum_{x\in A} X_x)\mid X_B]
       \le\log E\exp(t\textstyle\sum_{x\in A} X_x)
                             +2\log(2)\,H_q(R).
$$
其中 $X_B$ 记全钉。第二步把 $A$ 场与 $B$ 端正交后的相对增权以上界一估计，在[两种钉扎](angle.md#三四分量下改变被钉的轴)末段允许 $A$ 是有限场。无钉的对数母函数至多 $t^2\sum_{x,y\in A}E[Y_xY_y]/2$，由 Ward 和横向核逐项递减。左端每个单点均至少 $W_{5R}$，把中心移到该点并比较嵌套的全钉外界即可。送周期到无穷，优化 $t$，用 $\sum_{|x|_\infty\le2R}G_q(x)\lesssim R^3g_R$，得
$$
                    W_{5R}^2\lesssim H_q(R)g_R .                    \tag{4}
$$

由表的极端界 $\theta_R\le W_R$。对反向下界先取二进 $R$，取两个边长 $R$ 的格盒 $I,J$，相距 $4R$。在零场表上给定全格半径后，对每个 $x\in I,y\in J$，再给定两座 $x+Q_R,y+Q_R$ 以外的角。两窗独立，角的单点均值模长分别至多 $B_R(x),B_R(y)$，由[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)和角边单调。可先在大自由角图操作，再按[原表二点](../enhancement/interior.md#结论)取极限。因此
$$
      c g_R\le\operatorname{av}_{x\in I,y\in J}G_q(y-x)
          \le \lambda_q\big[(\operatorname{av}_I B_R)
                                    (\operatorname{av}_J B_R)\big]
          \le (\theta_R+C R^{-c'}a_R)^2+O(R^{-10}).
$$
末步用[硬端小盒 (2)](../enhancement/dock.md#结论)，其中 $V_R\lesssim a_R$ 由 (4)、(2) 和相对幂。三分量同样使用[移用的第五项](../loading/ratio.md#逐环节移用)。故 $\theta_R\gtrsim a_R$。随半径的单调性和相对幂补全整数半径，再回代 (4) 即得 (3)。
