# 把相对角的每个根分给另一端的各个场腿

研究推导，待复核。沿用[相对角根](pencil.md)，有限零场铁磁球面图，$N\ge3$。两组非负表记为 $a,h$，支撑允许重合。再把 $h$ 分成任意有限个非负子表。以下 $b$ 表示其中一张。第一组方向为 $c X+\sqrt{1-c^2}\,Y$，第二组为 $X$，$F(c)$ 是相应配分，$Z$ 为空轴。写
$$
     T_c(u,v)=\langle Z_u Z_v\rangle_c,\qquad
     M_b(c)=\langle X_b\rangle_c,\qquad
     K=T_1(a,h),\qquad K_b=T_1(a,b).
$$
记 $\partial_b$ 为仅把 $b$ 乘以 $e^s$ 后在 $s=0$ 求导。允许同一点有多条场腿。

## 子表和任意测试窗

令 $F(c)/F(1)=\prod_j d_j(c)$，$d_j(c)=1-(1-c)\lambda_j$，$0<\lambda_j<1/2$，$\sum_j\lambda_j=K$。则有实数 $t_{jb},u_{jb}$ 满足
$$
  \boxed{\begin{gathered}
   t_{jb}\ge0,\qquad \sum_b t_{jb}=\lambda_j,\qquad
       \sum_j t_{jb}=K_b,\qquad |u_{jb}|\le t_{jb}\sqrt{1-2\lambda_j},\\
   T_c(a,b)=\sum_j\frac{t_{jb}}{d_j(c)},\qquad
   M_b(1)-M_b(c)=(1-c)\sum_j\frac{u_{jb}}{d_j(c)} .
  \end{gathered}}                                                   \tag{1}
$$
在简单根处 $u_{jb}=\partial_b\lambda_j$。有重数时只规定相同根的合计，给出该根簇各 $\lambda$ 之和的导数。相同根的质量及有符号量均可平均分给各重数。

特别地
$$
    -\partial_c T_c(h,b)
          =\sum_j\frac{(1-\lambda_j)t_{jb}-u_{jb}}{d_j(c)^2}
              \ge\tfrac12\sum_j\frac{\lambda_j^2 t_{jb}}{d_j(c)^2}.
                                                                    \tag{2}
$$
因而 $T_c(a,b)$ 和 $T_c(h,b)$ 完全单调。实际上换成**任意非负测试表** $v$，即使它不在场上，$T_c(a,v),T_c(h,v)$ 都在 $-1<c<\infty$ 完全单调，且
$$
     T_1(a,v)\le T_c(a,v)\le \frac2{1+c} T_1(a,v)
                                      \qquad(-1<c\le1).             \tag{3}
$$
仍须有一个测试是整组场。没有给出 $T_c(v,w)$ 对两个任意窗的结论。

## 关闭角约束的灵敏度

取独立均匀球面方向与 $X$ 的夹角余弦为 $c$，记该平均为 $A$。另记 $M_\circ$ 为令 $c=\cos\theta$、$\theta$ 在一周均匀时的几何平均。则
$$
   \boxed{\begin{aligned}
     \left|\partial_b\log\frac{F(1)}{A F}\right|
                     &\le C_N\frac{K_b}{1+K},\\
     \left|\partial_b\log\frac{F(1)}{M_\circ F}\right|
                     &\le 2 K_b .
   \end{aligned}}                                                   \tag{4}
$$
第一式在 $K$ 很大时比直接逐角估计节省了整个 $K$ 因子。例如一张端面有几组场都同向，单独放开其中一组 $a$ 的公共方向使它均匀积分。对另一端场 $b$ 的响应，分子只付两端之间的横核，分母还包括 $a$ 和同一端其余各组的横核。当 $a$ 只在一个点时，放开其方向的效果恰是去掉这枚场腿再乘一个常数。

## 非负留数

取[同向荷源的齐次稳定逼近](pencil.md#三个变量)。把 $a$ 的正荷乘 $w$、负荷乘 $w^{-1}$。对每张子表 $b$，正荷乘 $x_b$，负荷乘 $y_b^{-1}$。负荷次数分别用 $w^{d_a}$ 与 $y_b^{d_b}$ 清分母，得到非负系数实齐次稳定多项式 $P(w,x,y)$。逼近取在同时交换正负荷下不变。以下只在 $x=y=\mathbf1$ 看各导数。按
$$
        R_b(w)=(x_b\partial_{x_b}+y_b\partial_{y_b})\log P,\qquad
        S_b(w)=(x_b\partial_{x_b}-y_b\partial_{y_b})\log P
$$
记两种读数，$w=1$ 处的常数在用差时消去。

分别看 $x_b\partial_{x_b}\log P$ 与 $y_b\partial_{y_b}\log P$。由[固定一个变量的实稳定留数](../pressure/phase.md#齐次实稳定多项式的公式)，它们在 $w$ 的上半平面的虚部非正。实特化可从上方取极限，并且分母在 $w$ 的上半平面非零。两者在零和无穷都有界，因为对正系数表求导不会扩大 $w$ 次数范围。故除常数外都是 $\rho/(w+\gamma)$ 的和，$\gamma>0$，$\rho\ge0$。写两个留数为 $\rho_b^+,\rho_b^-$。若 $-\gamma$ 是重数 $m$ 的根，则齐次性给出
$$
            \sum_b(\rho_b^++\rho_b^-)=m\gamma ,
$$
因为 $\sum_b R_b=\deg P-w\partial_w\log P$。

正负荷互换后 $w$ 换成 $1/w$，$R_b(w)-R_b(1)$ 为反对称，$S_b(w)-S_b(1)$ 为对称。于是 $-1/\gamma$ 处 $R_b$ 的留数为 $(\rho_b^++\rho_b^-)/\gamma^2$，$S_b$ 的留数为 $-(\rho_b^+-\rho_b^-)/\gamma^2$。真实角配分在 $w=-1$ 严格正，故充分后的逼近不用考虑自反根。每对只取 $\gamma>1$。令
$$
     \lambda=\frac{2\gamma}{(1+\gamma)^2},\qquad
     t_b=\frac{2(\rho_b^++\rho_b^-)}{(1+\gamma)^2},\qquad
     u_b=\frac{2(1-\gamma)(\rho_b^+-\rho_b^-)}{(1+\gamma)^3}.
$$
这里 $t_b,u_b$ 是整对根簇的合计。显然 $\sum_b t_b=m\lambda$，$|u_b|\le t_b\sqrt{1-2\lambda}$。把上述两个简单极点配对，令 $c=(w+w^{-1})/2$，则该对对 $R_b(w)-R_b(1)$ 和 $S_b(w)-S_b(1)$ 的贡献分别为
$$
       \frac{w^{-1}-w}2\,\frac{t_b}{1-(1-c)\lambda},
            \qquad -\frac{(1-c)u_b}{1-(1-c)\lambda}.
$$

取 $w=e^{-\mathrm i\theta}$。因正荷用 $X+\mathrm iY$，第一差在极限中是 $\mathrm i\langle Y_b\rangle_c=\mathrm i\sin\theta\, T_c(a,b)$，第二差为 $M_b(c)-M_b(1)$。这里用空轴 $Z$ 与 $Y$ 的共同旋转。按序的有限根收敛见[广义本征值和逐根迁移](pencil.md#广义本征值和逐根迁移)。各逼近的 $\sum_j\lambda_j$ 也收敛到真实的和，因为它就是 $c=1$ 处的对数导数。故尾和一致小，两种留数都可逐项取子列极限。根簇合计的导数可在 $c$ 平面围住该簇，用对数导数的围道积分及参数求导读出，也即对乘积中该簇取对数强度导数后的极部。得到 (1)，在 $c=1$ 处读得 $\sum_j t_{jb}=K_b$。

另一组空轴旋转给 $M_b(c)=T_c(h,b)+c T_c(a,b)$，代入 (1) 得 (2)。这些展开在 $c>1$ 也给所有正阶导数的交替符号，零阶非负由[实配对展开](pencil.md#同一端的反应)得到。对任意 $v$，将 $h$ 改为 $h+\epsilon v$，在子表 $b=\epsilon v$ 的结论中除以 $\epsilon$，再令 $\epsilon\downarrow0$，各固定阶导数按解析性收敛。用 $d_j(c)\ge(1+c)/2$ 即得 (3)。

## 两种平均

由 (1)，球面平均的对数响应绝对值至多为
$$
       \sum_j t_{jb}\,
         \frac{A[(1-c)\prod_{l\ne j}d_l(c)]}{A\prod_l d_l(c)} .
$$
写 $p=(N-1)/2$。分母至少 $c_N(1+K)^{-p}$，只须积分 $0\le1-c\le(1+K)^{-1}$，其上 $\log d_l\ge-2(1-c)\lambda_l$。分子至多 $C_N(1+K)^{-p-1}$，因为积至多 $e^{-(1-c)(K-\lambda_j)}$，$\lambda_j\le1/2$，而球面平均密度正比于 $(1-c^2)^{p-1}$。这给 (4) 第一行。另一行直接用
$$
         \sqrt{1-2\lambda}\operatorname{Av}_\theta
             \frac{1-\cos\theta}{1-(1-\cos\theta)\lambda}
               =\frac2{1+\sqrt{1-2\lambda}} .
$$
