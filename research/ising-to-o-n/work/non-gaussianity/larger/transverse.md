# 高斯窗加实场时的横向平方和与混合一访

**研究推导，待复核。** 任意有限零场铁磁球面图列，固定有限整数 $N\ge3$，允许各点确定半径不同。实轴 $X,Y,Z$ 含实际半径且乘 $\sqrt2$，$z=(Y+\mathrm iZ)/\sqrt2$。沿非负磁窗 $f$ 加纵向场 $tX_f$，以 $\langle\cdot\rangle_t$ 表归一期望，记
$$
    G_t(i,j)=\langle Y_iY_j\rangle_t,\qquad
    C_t(i,j)=\operatorname{Cov}_t(X_i,X_j),\qquad
    R_t=G_t-C_t,\qquad U_t=G_t+C_t .
$$
令 $v\ge0$，$D=\operatorname{diag}v$，置
$$
 \begin{gathered}
   H(t)=\|D^{1/2} G_t D^{1/2}\|_{\rm HS},\qquad
   K_t(v)=\Big\langle\Big|\sum_i v_i z_i^2\Big|^2\Big\rangle_t,\\
   B_v(f,F)=\tfrac12\big\langle
                    (\textstyle\sum_i v_i z_i^2)\bar z_f\bar z_F\big\rangle_0,
            \qquad
   \Delta=G_0(f,f)^2-\tfrac13\langle X_f^4\rangle_0 .
 \end{gathered}
$$

## 结论

任意 $t\ge0$，同时对所有非负窗 $g$，
$$
  \boxed{\begin{aligned}
        G_t(g,g)&\le U_t(g,g)
                  \le 2 e^{C t\Delta^{1/4}}G_0(g,g),\\
   \sqrt{K_t(v)/2}&\le H(t)\le 2 e^{C t\Delta^{1/4}} H(0).
  \end{aligned}}                                                      \tag{1}
$$
常数为数值常数。固定 $t$，在 $\Delta\to0$、$G_0(f,f)$ 有界时，[单窗回归](../arrival/gaussian.md#结论)还将 $G_t(g,g)/G_0(g,g)$ 给到 $1+o_t(1)$，只须先将 $g$ 归一。下文给出 (1) 的微分形式，不要求 $t$ 固定。

若
$$
     G_0(f,f)+G_0(F,F)+H(0)\le C_0,\qquad
                  \Delta\to0,\qquad B_v(f,f)\to0
$$
且 $f,F$ 均非负，则
$$
                    \boxed{ B_v(f,F)\longrightarrow0 .}            \tag{2}
$$
这将[混合一访](../arrival/regress.md#结论)中 **$f$ 自己高斯** 的情形推广到更高分量，代价是以普通二点平方和 $H(0)^2$ 代替二荷 $K_0(v)$。若只要求后者有界，或只有 $F$ 高斯，这个结论没有直接推出。

## 第三阶符号的微分式

以下在有限图上计算。$D_h$ 记沿 $X_h$ 改场的微分，三阶累积量记 $\kappa_t$。由[正负独立荷源的符号 (2)](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，$R_t\succeq0$，对 $h\ge0$、任意实 $w$ 有
$$
     |D_h R_t(w,w)|\le -2\kappa_t(X_w,Y_w,Y_h) .                    \tag{3}
$$
确实取 $X+\mathrm iY$ 与共轭两源，用第一种源两次沿 $w$，再用第一种、第二种源分别沿 $h$，得到
$$
   -D_h R_t(w,w)-2\kappa_t(X_w,Y_w,Y_h)\ge0,\qquad
       -D_h R_t(w,w)+2\kappa_t(X_w,Y_w,Y_h)\le0.
$$
若 $t>0$，同时旋转两轴给
$$
                     t\kappa_t(X_g,Y_w,Y_f)=-R_t(g,w).              \tag{4}
$$
只需旋转协方差 $\operatorname{Cov}_t(X_g,Y_w)$，沿 $tY_f$ 的导数正是纵向与横向协方差之差。取 $h=f$ 于 (3) 得
$$
              |D_f R_t(g,g)|\le 2R_t(g,g)/t .                     \tag{5}
$$

转取 $h=g\ge0$，在 (3) 的二次型上用 Cauchy，
$$
      |D_g R_t(f,g)|\le
             2\sqrt{R_t(f,g)/t}\,
                            \sqrt{-\kappa_t(X_g,Y_g,Y_g)} .
$$
这里 (4) 给出 $w=f$ 的因子，另一因子用 $w=g$。这个 Cauchy 形式来自 $-B\preceq L\preceq B$ 时
$|L(a,b)|^2\le B(a,a)B(b,b)$，以 $B$ 作半正定内积即可。因 $Y$ 是空轴，$Y_g$ 的四阶矩至多为二阶矩平方的三倍，见[单轴实根](../../continuity/last-axis.md#实根处的权重)。所以
$$
  0\le-\kappa_t(X_g,Y_g,Y_g)
       \le \sqrt{2 C_t(g,g)}\,G_t(g,g)\le\sqrt2 G_t(g,g)^{3/2}.
$$
另一方面，
$$
        D_f C_t(g,g)=D_g C_t(f,g)
                   =-R_t(g,g)/t-D_g R_t(f,g)
$$
由 (4) 得到。加倍后与 (5) 相加，$R_t(g,g)/t$ 一项恰消掉。故
$$
          \frac d{dt} U_t(g,g)\le
                  C\sqrt{R_t(f,g)/t}\,G_t(g,g)^{3/4}
            \le C t^{-1/2} R_t(f,f)^{1/4} U_t(g,g).                  \tag{6}
$$
第二式用 $R_t$ 的 Cauchy 和 $0\preceq R_t\preceq G_t\preceq U_t$。

将[磁根乘积](high.md#沿一条射线的表示)写成 $\langle e^{tX_f}\rangle_0=e^{a t^2/2}\prod_j(1+\lambda_j t^2/2)$。则 $\sum_j\lambda_j^2=\Delta$，转角给 $G_t(f,f)=\langle X_f\rangle_t/t$，故
$$
           R_t(f,f)=t^2\sum_j\frac{\lambda_j^2}
                              {(1+\lambda_j t^2/2)^2}
                        \le t^2\Delta .                           \tag{7}
$$
将 (7) 代回 (6) 积分，得到 (1) 第一行。

## 用横向核自身作非负分解

设某个矩阵 $L$ 对所有非负 $g$ 满足 $G_t(g,g)\le L(g,g)$。给定除 $Y$ 符号以外的全部自旋，再在条件零场铁磁 Ising 上给出 Edwards–Sokal 边。每个开块 $B$ 取非负向量 $b_i=|Y_i|\mathbf1_{\{i\in B\}}$，有
$$
                   G_t=\mathbb E_t\sum_B b b^{\mathsf T}.
$$
因此即使 $L-G_t$ 不半正定，也有
$$
           H(t)^2=\mathbb E_t\sum_B G_t(D b,D b)
               \le\operatorname{Tr}(D G_t D L)
               \le H(t)\|D^{1/2}L D^{1/2}\|_{\rm HS}.
$$
取 $L=2e^{Ct\Delta^{1/4}}G_0$。再用 $Y,Z$ 平面的旋转和[一访矩阵](../traceaxis/active.md#一访的矩阵)，有
$$
    K_t(v)=2\sum_{ij}v_i v_j\langle Y_iZ_iY_jZ_j\rangle_t
               \le 2\sum_{ij}v_i v_j G_t(i,j)^2.
$$
确实该处同号源的证明允许正交实场 $tX_f$，亦可在任意实轴数下按[实场配对路](../../continuity/real-wick.md#被标记的一条路)在空轴作二次微分。由此完成 (1)。在固定 $t$ 的单窗回归情形，将 $g$ 按本身方差归一后，以上非负分解还给 $H(t)\le(1+o_t(1))H(0)$。

## 混合一访的消失

若 $G_0(f,f)$ 趋零，直接对 $B_v(f,F)$ 作 Cauchy 即可。否则取方差有正底的子列，$X_f$ 的任一极限均为高斯。置
$$
            D_1=\sum_i v_i X_i Y_i,\qquad
            D_2=\sum_i v_i Y_i Z_i .
$$
两者的零场二阶范数一致有界。取它们和全部所用磁窗的任一联合极限。沿用[二荷方向不变](divide.md#一访趋零时二荷的方向不变)的证明，该步不需 $g=T_v F$ 或窗之间的支配关系，只要求初图二荷及磁方差有界、$B_v(f,f)\to0$。故在任意固定 $t>0$ 的极限律中
$$
     \mathbb E_t D_1^2=\mathbb E_t D_2^2
                       \le\liminf_n K_t(v)/2\le 4 C_0^2 .
$$
(1) 也给 $\mathbb E_t Y_F^2\le 2 C_0$。因此 $t\mapsto\mathbb E_t[D_1 Y_F]$ 在整个实正半轴有界。

这个函数是次数至多三的多项式。事实上在 $X,Y$ 平面用 $z'=(X+\mathrm iY)/\sqrt2$，把 $D_1 Y_F$ 展开成 $\sum v_i(z'_i)^2$ 或其共轭与 $z'_F$ 或其共轭的乘积的线性组合。每个乘积的未归一磁源函数在 $t=1$ 处有统一界，因零场二荷二阶和磁指数矩有界。对每个 $i$ 单独按[有限磁阶](../tensor/flag.md#按固定标签逐次加一条腿)归一到在一处取值一。该引理的紧性及次数结论对逐图选择的任意 $i$ 都成立，故除去零场磁配分后，距次数至多三的多项式空间的距离在每个复紧集上一致趋零。对零值项直接略去，所有其余项在一处的系数非负且加权和有界。逐项相加便传到整份读数。也可以用零点处至三阶的 Taylor 截断作统一投影。含 $D_1$ 一次的乘积取限和磁微分均合法，由零场二阶界和磁矩上界即得。

因而这个有界的奇多项式恒为零。零点一次系数正是 $\lim_n\langle D_1 Y_F X_f\rangle_0=\lim_n B_v(f,F)$，得到 (2)。
