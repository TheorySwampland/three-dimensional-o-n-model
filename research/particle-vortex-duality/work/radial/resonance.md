# 荷曲率取等还要求一枚中性自旋一

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 的一条非高斯共形磁场子列，$1<q=2h<2$ 及 $B_J>0$，无应力、周期或谱离散的要求。延续[两个中性标量](../../../ising-to-o-n/work/xy-cft/surface/neutral.md)及[偶自旋整列](tower.md)，用同一个相邻三荷的取等。这里只用普通两磁腿可见的初级。能谱指闭谱，精确原子会另作说明。

## 结论

设某个整数荷 $k\ge1$ 有 $L_{k+1}+L_{k-1}=2L_k$。记 $y=L_2>q$。则有
$$
    y\le\beta\le b(q):=\max\{1+q/2,\ q(q+2)/3\}<8/3                 \tag{1}
$$
使以下每行在相应自旋子空间的初级能谱中。括号内是一组允许的自旋，只需其中一种。

| 能量 | 内部通道 | $\beta<2$ | $2\le\beta<5/2$ | $5/2\le\beta<8/3$ |
|---|---|---|---|---|
| $\beta$ | 荷二 | 0 | 0 | 0 |
| $2\beta-1$ | 中性偶 | 0 | 0 | $(0,2)$ |
| $2\beta$ | 中性偶 | 0 | $(0,2)$ | $(0,2,4)$ |
| $2\beta+1$ | 中性奇 | 1 | 1 | $(1,3,5)$ |

内部偶、奇按 $Z\leftrightarrow\bar Z$，$Z=(\Phi^1+\mathrm i\Phi^2)/\sqrt2$。特别若 $q\le3/2$，则**必有维数 $2\beta+1$ 的中性自旋一初级谱**，与[标量条件](../../../ising-to-o-n/work/xy-cft/surface/neutral.md)中的 $\beta$ 完全相同。自旋一的这项在 $\beta<5/2$ 时有定量读数，见下文 (6)。若第一行对相邻三荷的转移在能量 $\beta$ 处有首项原子，则另外三行也都要求真正的原子。特别可以在第一行附近的能量带有限秩时如此读。若不存在同一个 $\beta$ 满足表中各行，即得[全荷严格凸性及各荷谱隙](gap.md#结论)。

## 归一的一阶形式

取第一次曲率等号。沿用[对称短边的一阶形式 (2)](../../../ising-to-o-n/work/xy-cft/surface/single.md#对称短边的读数)，记端态 $P,M,T$ 的能量公差为 $d>0$，取
$$
  z=e+\rho n,\quad w=e-\rho n,\quad |e|=|n|=1,\quad
  c=n\cdot e,\quad l=-\log\rho,\qquad \tau=\log(|z|/|w|).
$$
采用其中 $b=(f_M+u)/2,\ s=f_M-u,\ v=(f_P-f_T)/2,\ A$，下标 $\mathrm e,\mathrm o$ 表相对 $c$ 的偶奇部。将所有函数除以 $b_{\rm e}=1+O(\rho^y)$，写
$$
  x=A/b_{\rm e},\qquad
  \gamma=v_{\rm e}/b_{\rm e},\qquad V=v_{\rm o}/b_{\rm e},\qquad
  U=b_{\rm o}/b_{\rm e},\qquad
  w_0=s_{\rm e}/b_{\rm e},\qquad S=s_{\rm o}/b_{\rm e}.
$$
归一时分母的导数分别抵消。于是
$$
 \begin{aligned}
      2w_0-2US+\gamma^2-V^2 &= x^2,\
      \mathrm dS+w_0\,\mathrm dU-U\,\mathrm dw_0
                +\gamma\,\mathrm dV-V\,\mathrm d\gamma
                  &=d x^2\,\mathrm d\tau,\
          \mathrm dw_0\wedge\mathrm dU
            +\mathrm d\gamma\wedge\mathrm dV
                  &=d x\,\mathrm dx\wedge\mathrm d\tau .
 \end{aligned}                                                       \tag{2}
$$
这里 $d x^2$ 表示常数公差 $d$ 乘 $x^2$。由实色正性 $|S|\le w_0$。取 $a(l)=x(l,0)$，则 $a>0$ 于所有充分大 $l$。置 $\beta=\liminf_{l\to\infty} -l^{-1}\log a(l)$，由[托勒密比较](../../../ising-to-o-n/work/xy-cft/surface/ptolemy.md)有 $y\le\beta\le q+1$。

说明 (1) 的上界。照[等半径的二阶消去](../../../ising-to-o-n/work/xy-cft/surface/neutral.md#等半径上不能过平)，相距 $r$ 的等半径两点给 $\mathcal N(B_\pm(z)\bar B_\pm(w))=O_*(r^{2\beta-q})$。这里及下文 $O_*$ 允许损失任意小的正幂。对 $q>3/2$，按[开迹尾界 (3)](../../../ising-to-o-n/work/xy-cft/surface/tail.md)，一枚远处重叠窗的代价是
$$
            O_*(r^{2\beta(1-1/p)-q}),\qquad 2<p<2q/(2q-3).
$$
若 $\beta>q(q+2)/3$ 可使指数严格大于二。该页等半径论证的后半遂原样成立，即单位球面上的核在对角有二阶零，两个实解析坐标 $r_\pm$ 之一必须为零，$s\ge0$ 和 (2) 第二式将给 $V_c(l,0)=o(\rho^2)$，与 $B_J>0$ 冲突。$q\le3/2$ 时可取任意有限 $p$，即该页所得 $\beta\le1+q/2$。这只更换了尾界的次数。

## 等半径上的精确一阶读数

暂将 (2) 全部限在 $c=0$，撇号为 $\partial_l$。由[单位通量](gap.md#取等时的近对)，
$$
    V_c=(-4B_J+o(1))\rho^2,\qquad U_c=(4kB_J+o(1))\rho^2,
       \qquad \tau_c=2\rho/(1+\rho^2).
$$
这些余项允许固定阶 $\partial_l$。由 (2) 有
$$
 \begin{aligned}
    w_0&=(a^2-\gamma^2)/2,\
    S_c&=d\tau_c a^2-w_0 U_c-\gamma V_c,\
    \gamma'&=-D(l) a a',\qquad
       D(l)=\frac{d\tau_c-U_c}{\gamma U_c-V_c}
             \sim\frac d{2B_J}\rho^{-1},\qquad D'/D\longrightarrow1 .
 \end{aligned}                                                       \tag{3}
$$
确实最后一式由 $w_0' U_c+\gamma' V_c=d a a'\tau_c$ 消去 $w_0'$。分母的微分只用 $\gamma,\gamma'=O(\rho^y)$。积分分部给**不选列的负号公式**
$$
       -\gamma(l,0)=\frac12 D(l)a(l)^2+
                    \frac12\int_l^\infty D'(s)a(s)^2\,ds .         \tag{4}
$$
两项均正。由此有
$$
         \gamma(l,0)=O_*(\rho^{2\beta-1}),\qquad
         w_0(l,0)=O_*(\rho^{2\beta}),\qquad
         S_c(l,0)=O_*(\rho^{2\beta+1}) .
$$
第一项的一阶导数同界，由 (3) 及[实段插值](../../../ising-to-o-n/work/xy-cft/surface/ptolemy.md#共同的对数尺度)即可。这里未假设 $a$ 单调。

以[同一最优列](../../../ising-to-o-n/work/xy-cft/surface/ptolemy.md#共同的对数尺度)记 $l_i,\rho_i,a_i$，先对未归一化的 $A(\rho,0)$ 选，除以 $b_{\rm e}$ 只改变 $1+o(1)$ 的因子。于是 $a_i=\rho_i^{\beta+o(1)}$，且
$$
      \limsup_i a(l_i+s)/a_i\le e^{-\beta s}\qquad(s\ge0).
$$
最后一式直接用带二次权的极大点性质，固定 $s$ 时二次权之比趋一。代入 (4) 得
$$
    1\le\liminf_i\frac{-2\gamma(l_i,0)}{D(l_i)a_i^2}
      \le\limsup_i\frac{-2\gamma(l_i,0)}{D(l_i)a_i^2}
         \le 1+\frac1{2\beta-1}.
$$
事实上 $0\le s\le\kappa l_i$ 上比值的被积项受 $C e^{-(2\eta-1)s}$ 控制，其中 $1<\eta<\beta$。其余尾段用 $O_*(\rho^{2\beta-1})$ 及 $a_i$ 的下界。由 (3) 于是
$$
    w_0(l_i,0)\sim a_i^2/2,\qquad
    \frac{2d(\beta-1)}{2\beta-1}
       \le \liminf_i\frac{S_c(l_i,0)}{\rho_i a_i^2}
       \le \limsup_i\frac{S_c(l_i,0)}{\rho_i a_i^2}\le d .          \tag{5}
$$
若 $a(l)\sim C\rho^\beta$，$C>0$，则 (4) 的比值达到上端，(5) 的比值达到下端，此时沿全部小尺度成立。

## 角余项

先给出 $\beta<5/2$ 时的改进，后面另列更高 $\beta$ 的粗界。以下 $\partial_l,\partial_c$ 可取固定阶。球谐谱展开及有缓冲外向量见[短边的外向量](../../../ising-to-o-n/work/xy-cft/surface/curvature.md#对称短边与有界外向量)，与 $b_{\rm e}$ 的除法只用其一致近于一。球谐导数包括端点在内只有自旋的固定幂次损失，可由递推或多项式导数界吸收。故
$$
 \begin{aligned}
   x(l,c)&=a(l)+O(\rho^3),\
   V&=-4B_J\rho^2 c+o(\rho^2),\
   U&=4kB_J\rho^2 c+o(\rho^2),\
   \gamma(l,c)&=\gamma(l,0)+g(l)c^2+O(\rho^5),\
        g,g'&=O(\rho^3).
 \end{aligned}
$$
最后一行用自旋四最低能量五。除以 $b_{\rm e}$ 后产生的两个非标量乘积至少六阶。$g$ 可取 $c=0$ 的二阶 Taylor 系数。由 (2) 第一式和 $|S|\le w_0$，
$$
                 w_0,S=O_*(\rho^{\min(2\beta,4)}),
$$
也可对定阶导数使用，由多项式及空带给高阶一致界后作实段插值。

断言 $\gamma(l,c)-\gamma(l,0)=O_*(\rho^{\alpha})$，某个 $\alpha>2\beta-1$。在 $\beta<2$ 已知。若 $2\le\beta<5/2$，对 (2) 最后一式取 $\mathrm dl\wedge\mathrm dc$ 的系数在两个固定角 $c\ne0$ 及零处的差。$\mathrm dw_0\wedge\mathrm dU=O_*(\rho^6)$，$x\,\mathrm dx\wedge\mathrm d\tau$ 的角差为 $O_*(\rho^{\beta+4}+\rho^{2\beta+3})$，因为 $\tau=2\rho c+O(\rho^3)$。对 $\mathrm d\gamma\wedge\mathrm dV$，在 $V$ 中把一次项取全，余项是 $O(\rho^4)$，用自旋三最低能量四。故 $\gamma(l,0)'$ 乘 $V_c$ 的角差至多 $O_*(\rho^{2\beta+3})$。余下的主要项是
$$
      c^2\{g' F-2g F'\},\qquad F=V_c(l,0),
$$
误差 $O(\rho^7)$。因此 $g'-2(F'/F)g=O_*(\rho^4)$。因 $F\asymp\rho^2$ 以绝对值计，从一处固定 $l$ 积分 $(g/F^2)'$ 得 $g=O_*(\rho^4)$，导数也如此。这证明断言。

回到 (2) 第二式的 $\mathrm dc$ 分量。$w_0 U_c-U\partial_c w_0$ 的阶至少为 $\min(2\beta,4)+2$，严格超过 $2\beta+1$。$V\partial_c\gamma$ 也有严格余量。$\gamma V_c$ 和 $d x^2\tau_c$ 的角差各有严格余量，由刚证的估计及 $V_c(l,c)-V_c(l,0)=O(\rho^4)$。故存在 $\epsilon>0$，
$$
    s_{\rm o}(l,c)
        = c\,\partial_c s_{\rm o}(l,0)+O(\rho^{2\beta+1+\epsilon}),
           \qquad \beta<5/2 .                                      \tag{6}
$$
这里已乘回 $b_{\rm e}$，其角差为 $O(\rho^3)$。结合 (5) 即得到正的自旋一首项下界。$v_{\rm e}$ 此时也有比 $2\beta-1$ 更高阶的角差。若 $\beta<2$，(2) 第一式给 $s_{\rm e}$ 比 $2\beta$ 更高阶的角差，因 $V^2=O(\rho^4)$，$\gamma^2=O_*(\rho^{4\beta-2})$。

若 $5/2\le\beta<8/3$，只用初始的角余项即可。此时 $\gamma=O(\rho^3)$，$w_0,S=O_*(\rho^4)$，由 (2) 第二式的 $\mathrm dc$ 分量得 $S=O_*(\rho^5)$。故在所有 $\beta$ 下，任意方向的 $v_{\rm e},s_{\rm e},s_{\rm o}$ 分别有指数至少
$$
             \min(2\beta-1,3),\quad \min(2\beta,4),
                    \quad \min(2\beta+1,5).
$$

## 从读数到初级谱

按[实谱测度的支撑](gap.md#四次的角差)，$A,v_{\rm e},s_{\rm e}$ 在 $c=0$ 及 $\partial_c s_{\rm o}$ 在 $c=0$ 的配对测度，其支撑下端依次为 $\beta,2\beta-1,2\beta,2\beta+1$。$A$ 要先乘回几何权 $(|z||w|)^d$，在 $c=0$ 只差 $1+O(\rho^2)$。关于角导的测度，可先用固定一段空带将角导数给内向量。端点不能被严格提高正因 (4)–(5)。若 $a(l)\sim C\rho^\beta$，则每项在其下端的原子均非零。用 (6) 等角改进时，可以直接先投影所需球谐。其余情形按球谐最低能量及角奇偶，只可能出现表列的自旋。

说明如何剔除低能后裔。初级与后裔按[逐带分解](casimir.md#非负算子和零空间)使用，端态差可按同一张谱测度的有限线性组合读取。中心对称点裂可见初级在一次平移下变换空间反演奇偶，故第一次非零后裔至少升二。荷二首项低于三，仅可来自标量初级，非零后裔至少有能量 $y+2>3$。其余三行所有可能的初级祖先的维数，各至多为该行目标能量减二，均**严格低于上节最后所给该行的全角下界**。因此这些祖先的相应配对测度及全部后裔配对测度都为零。

详言之，对每个等维标量端 $R,R$，在给定自旋 $j$ 及初级维数 $D$ 处，初级在 $z$ 的位置律为某个系数乘
$|z|^{-D}\operatorname{STF}((z/|z|)^{\otimes j})$，所有平移后裔只须位置微分。普通两腿投出的方向仅一份，各级系数由[后裔微分及 Gram 逆](harmonic.md#形式点裂为什么可随维数变化)决定。因此对 $v$ 或 $s$ 的固定线性组合，若对应初级配对测度在一个维数区间为零，后裔配对在平移后的区间也为零。可在 Gram 可逆的紧子带上逐带使用，短表示端点单独在非零范数商上使用。逐个半开单位带归纳，由全角下界和 Legendre 系数唯一性，先得低祖先的测度为零，再排除其后裔。该归纳只需有限多步，且全角下界与可能祖先之间有严格余量，所以还适用于目标能量的小开邻域。于是表中得到的是初级闭谱。没有将有符号配对的支撑端点自动视作原子。
