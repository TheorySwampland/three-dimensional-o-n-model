# 一枚有旋测试的高斯尾到整数闭线的切换

**条件定理，研究推导待复核。** 在[长度阶大偏差](quantum.md)中固定一枚实光滑紧支测试 $F$，$\operatorname{curl}F\ne0$。写
$$
        q=Q(F)>0,\qquad d=d(F)>0,\qquad
                     Z_L=X(F(\cdot/L)).
$$
先用完整下界的输入。对任意 $x\ge0$，
$$
 \boxed{\quad
    \lim_L -L^{-1}\log\Pr(Z_L>Lx)
            = R(x):=\min_{N\in\mathcal I}
                \left\{\mu\|N\|_{\rm TV}
                         +\frac{(x-N(F))_+^2}{2q}\right\}.
       \quad}                                                       \tag{1}
$$
改成非严格不等号或反向一侧结论相同。最小值存在，因为可限在总变差有界处。事实上对定 $N$，在半空间最小化平方费用，由 Cauchy 取 $B$ 为 $\operatorname{curl}F$ 的非负倍数即得该式，严格半空间可以加任意小的正倍数。若只取[无磁场可见性要求的上界](quantum.md#真空长度阶的大偏差率保留整数闭流)，(1) 右边仍是左边下极限的下界，且下文的**整个高斯区间**仍取等。

## 有正长度的首个非高斯分支

对 $N\in\mathcal I$，记 $\ell=\|N\|_{\rm TV}$，$v=N(F)>0$。第一次有
$\mu\ell+(x-v)_+^2/(2q)=x^2/(2q)$ 的正 $x$ 为
$$
       t(N)=
       \begin{cases}
        \sqrt{2\mu q\ell}, & v\ge\sqrt{2\mu q\ell},\\
        \mu q\ell/v+v/2, & v<\sqrt{2\mu q\ell}.
       \end{cases}
$$
设 $x_*=\inf_{N(F)>0} t(N)$。则
$$
 \boxed{\qquad
       \mu q/d < x_* <\infty,\qquad
       R(x)=x^2/(2q)\ (0\le x\le x_*),\qquad
       R(x)<x^2/(2q)\ (x>x_*).
       \qquad}                                                       \tag{2}
$$
高斯区的右端严格超过[由磁隙内实倾斜直接得到的端点](../insertion/interior.md#长度阶的尾部)。区间 $[0,x_*]$ 的匹配下界只用[任意高斯平移](quantum.md#任意高斯平移)。

说明严格性。存在正环量的平面小矩形，故 $x_*<\infty$。同时
$$
                v\le d\,\ell,\qquad
                v\le \|\nabla F\|_\infty\ell^2.
$$
第一式用梯度，第二式在[总长度最小的表示](skeleton.md#以总长度为序的紧性)中逐圈减一个常值。若 $t(N)\le B$，则
$$
      \ell\le B^2/(2\mu q),\qquad
              \mu q\ell\le Bv .
$$
后一式因 $x^2-(x-v)_+^2\le2xv$。故 $\ell,v$ 都有依赖 $B$ 的正下界。取极小化列，按整数流紧性有极限 $N_*$，保留 $v>0$，由下半连续性它达到 $x_*$。两种分支均给 $t(N_*)>\mu q/d$，第一种甚至至少为 $2\mu q/d$。对固定 $v>0$，差 $x^2-(x-v)_+^2$ 严格递增，得到 (2)。

还可只在单条正向闭线上求 $x_*$。事实上对固定 $x$，函数 $b_x(v)=x^2-(x-v)_+^2$ 在 $v\ge0$ 非负、凹、在零为零，所以次可加。将达到的 $N_*$ 作保长度分解，丢掉非正环量项。若每条正向圈都严格不如高斯值，逐条相加仍严格不如，矛盾。至少有一条圈自身达到切换。$R$ 在 $x_*$ 不可微，因为左导数为 $x_*/q$，右侧差商上极限至多为 $(x_*-N_*(F))_+/q$，严格较小。

## 更远的尾

有
$$
                          \lim_{x\to\infty}\frac{R(x)}x=\frac\mu d .
$$
下界对 $v$ 放宽为非负实数，用 $\ell\ge v/d$ 即得，$x>\mu q/d$ 时为 $\mu x/d-\mu^2q/(2d^2)$。上界用[闭路刻画](dense.md#所有外区都有正的体积压强)，对任意 $0<b<d$ 可选一条闭折线 $\gamma$ 使 $[\gamma](F)>b\,\operatorname{length}(\gamma)$。以整数次重复覆盖 $x$，取最小足够次数，先送 $x$ 再送 $b\uparrow d$ 即可。这里不要求存在达到比值 $d$ 的有限闭路。
