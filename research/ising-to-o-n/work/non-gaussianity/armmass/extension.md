# 用少量附加磁源延伸横向平方和的结论

**研究推导，待复核。** 取任意固定有限整数 $N\ge4$，有限零场铁磁球面图序列，允许各点有不同的确定半径。沿用[高斯窗的普通行和一访行](../larger/line.md)和[大实场的二次部分](../larger/high.md)。下文只用初图的普通二点平方和。通过在速率支集上补入小磁源，再选出积分中实际需要的行，去掉[横向平方和估计](../larger/ward.md)对原来磁窗支撑的限制。

## 设定与结论

用 $X,Y,Z$ 记前三根实轴，均为实际自旋坐标的 $\sqrt2$ 倍，$z=(Y+\mathrm i Z)/\sqrt2$。窗及速率皆非负。定义
$$
  \begin{gathered}
   G(i,j)=\langle Y_i Y_j\rangle,\quad
   V(f,h)=f^{\mathsf T}G h,\quad \|f\|^2=V(f,f),\quad P_i(f)=V(i,f),\\
   B_i(f,h)=\tfrac12\langle z_i^2\bar z_f\bar z_h\rangle,\qquad
   B_v(f,h)=\sum_i v_i B_i(f,h),\quad
     H(v)=\|\sqrt D G\sqrt D\|_{\rm HS},\qquad D=\operatorname{diag} v .
  \end{gathered}
$$
给定
$$
     \|F\|=1,\qquad 1-\tfrac13\langle X_F^4\rangle\to0,\qquad H(v)\le C,
       \qquad g_i=\frac{v_i B_i(F,F)}{P_i(F)} ,
$$
零分母处取零。由[一访的矩阵](../traceaxis/active.md#一访的矩阵)，$g\le DGF$，
$$
     \|g\|\le C,\quad \sum_i v_iP_i(h)^2\le C\|h\|^2,\qquad
      K(v)=\left\langle\left|\sum_i v_i z_i^2\right|^2\right\rangle
                \le 2H(v)^2 .
$$
前两项用 $G^{1/2}D G^{1/2}$ 的算子范数不超过 $H(v)$。

固定 $M<\infty$。给一列集合 $J$，记 $b=g\mathbf1_J,\ u=v\mathbf1_J$。要求
$$
                    v_iP_i(g)\le M g_i\qquad(i\in J).              \tag{1}
$$
可先把 $g_i=0$ 的点从 $J$ 删去，因这不改变 $b$ 且只减小下面的一访。取任意一列 $0\le h\le g$，允许 $\operatorname{supp}h$ 与 $J$ 不交。若
$$
                            B_u(h,h)\longrightarrow0 ,
$$
则在任意联合弱极限的大实场二次型 $A$ 中，
$$
                            \boxed{A(h,b)=0.}                       \tag{2}
$$
这正是[按大实场二分](../larger/divide.md#二分过程中只需大实场的正交)中所需的消失结论。未要求 $h$ 是高斯窗。

## 一条带场桥的两次读数

取任一 $f\ge0$，沿 $tX_f$ 加场，$t>0$，以 $G_t,V_t,B_i^t,K_t,H_t$ 等记横向读数。对 $u'\ge0$，置
$$
                  D_1=\sum_i u'_i X_iY_i,\qquad
                  D_2=\sum_i u'_i Y_iZ_i .
$$
用 $\mu^t_{f,f}$ 记加场图里一条指定普通桥，质量 $V_t(f,f)$，不接入实场腿，$x'=T(u')$。有恒等式
$$
  \begin{aligned}
      \langle D_1Y_F\rangle_t &= t B^t_{u'}(f,F),\\
      \langle D_1^2\rangle_t &=\langle D_2^2\rangle_t
                            +\frac{t^2}2\int (x')^2\,d\mu^t_{f,f},\\
      \int x'\,d\mu^t_{f,f} &=B^t_{u'}(f,f)\le B_{u'}(f,f).
  \end{aligned}                                                     \tag{3}
$$
第一式按实场的正配对展开，$X_i$ 接一枚场腿，$Y_i$ 接 $Y_F$，正好是从 $f$ 到 $F$ 在 $i$ 切一次的指定质量。

第二式使用[场路的独立染色](../larger/divide.md#一访趋零时二荷的方向不变)。将 $X,Y$ 旋到 $X'=(X+Y)/\sqrt2,\ Y'=(X-Y)/\sqrt2$。读 $e^{tX_f}$ 中的全部场路，每条独立公平分给 $X'$ 或 $Y'$。在末图重抽真实自旋后，用各轴实际平方半径加回分到该轴的完整时间。因此 $D_1$ 等于末图该方向的读数加上 $\sum_\gamma\epsilon_\gamma T^\gamma(u')$，符号独立公平。末图的读数分布也可从 $D_2$ 得到，只须将所有场路分到 $X$ 轴，另在 $Y,Z$ 内作相同旋转。每次按场路配对展开后，末图总分布相同。两者二阶矩相减只余各时间的平方和。将一条场路选出，$j$ 条场路的系数 $(t^2/2)^j/j!$ 乘 $j$，其余 $j-1$ 条还原带场配分，得到所述积分。

第三式先在 $Y,Z$ 平面作一次真实时间切口。另将实场路中的一条取出，或将 $(X_i+\mathrm iY_i)^2$ 的两腿接到两枚场腿，有
$$
      t^2 B_i^t(f,f)=\langle(X_i+\mathrm iY_i)^2\rangle_t .
$$
按[同号插入的交错上界 (3)](../../large-charge/uniformtilt.md#有限图估计)，该值不超过 $t^2 B_i(f,f)$。只需在所引证明中用[任意分量两类荷源的逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，与[高斯行传递](../larger/line.md#依次插入零向量)中同样。实场的零窗可直接略过。于是第三式成立。还由两根空轴的平面旋转及一访矩阵有
$$
           \langle D_2^2\rangle_t=K_t(u')/2\le H_t(u')^2 .
$$

## 先固定补入的磁源

取 $0<\delta<1$，令 $f=h+\delta b$，先按所取联合弱极限沿图列送 $n\to\infty$，再令 $t\to\infty$。有
$$
     u_i P_i(f)\le 2M b_i\le(2M/\delta) f_i .
$$
因此[横向平方和的次线性增长 (2)](../larger/ward.md#结论)给出
$$
                   \lim_{t\to\infty}\limsup_n H_t(u)/t=0.           \tag{4}
$$
这里的收敛速度允许完全依赖 $\delta$。另一方面，
$$
                \lim_{t\to\infty}\lim_n V_t(b,b)
                      = A(b,b)\le V(b,b)\le C^2 .                   \tag{5}
$$
最后的 $V$ 取初图极限。为证，在[大实场二次型的正域收敛](../larger/high.md#一次齐次的对数导数是线性的)中取两个窗 $h,b$，正负荷分别在 $h+(\delta-\mathrm i s)b$ 和 $h+(\delta+\mathrm i s)b$ 上，平面用 $X,Y$，共同的强度为 $t/\sqrt2$。在 $|s|<\delta$ 内归一对数连同固定导数在紧集收敛，且
$$
       t^{-2}\log\mathbb E\exp(tX_f+tsY_b)
                     \longrightarrow \tfrac12[A(f,f)+s^2 A(b,b)].
$$
在零取二次导得到 (5)。固定 $t$ 时，磁指数矩允许先将图列传到极限。注意 (5) 右边的上界与 $\delta$ 无关。

## 另行剔除大横向行

固定 $L>0$，逐图按 $t$ 选择
$$
           I=\{i\in J:v_i G_t(i,b)\le L b_i\},\qquad
           u'=v\mathbf1_I,\qquad D'=\operatorname{diag}u'.
$$
在 $J$ 上可设 $b_i>0$，因而 $v_i>0$。则
$$
       \sum_{i\in J\setminus I} b_i^2/v_i\le L^{-1}V_t(b,b).
$$
由[单腿交错](../larger/ward.md#横向平方和的微分)知 $G_t(i,f)=\langle X_i\rangle_t/t\le P_i(f)$，所以
$$
      V_t(f,b\mathbf1_{J\setminus I})\le
          \left(\sum_i v_i P_i(f)^2\right)^{1/2}
                          \sqrt{V_t(b,b)/L}.
$$
由 (5)，此项的两次上极限至多 $C_1/\sqrt L$。留下的行则有
$$
        \|\sqrt{D'}G_t\sqrt{D'}\|_{\rm op}\le L.
$$
确实 $G_t$ 逐项非负，在 $I$ 上用 $b_i/\sqrt{v_i}$ 作正 Schur 试向量。与直接用 $f$ 不同，此界不含 $1/\delta$。

由[带场的单路三访 (1)](cycle.md#记号与结论)及 $V_t(f,f)\le V(f,f)$，
$$
   \int (x')^3\,d\mu^t_{f,f}\le C_2 L^3.
$$
又由 (3)，
$$
   \int x'\,d\mu^t_{f,f}\le B_u(f,f)
                   \le B_u(h,h)+C_3\delta .
$$
最后一步在初图用 $B_v(k,l)\le C' \sqrt{K(v)}\|k\|\|l\|$。用 Cauchy 插值，得到
$$
      \limsup_n \int (x')^2\,d\mu^t_{f,f}
                    \le C_4 L^{3/2}\sqrt\delta .                    \tag{6}
$$
这个上界对 $t$ 一致。$C_j$ 均可只依赖 $N,C$。

## 收束

由[高斯行传递 (2)](../larger/line.md#结论)，对每个固定 $t$，即使 $I$ 逐图改变也有
$$
      V_t(f,b\mathbf1_I)\le 2B_{u'}^t(f,F)+o_t(1),
                       \qquad V_t(F,F)\to1 .
$$
后一式由[高斯回归](../arrival/gaussian.md#结论)。根据 (3) 和 Cauchy，
$$
       B_{u'}^t(f,F)^2\le V_t(F,F)
            \left[\frac{H_t(u)^2}{t^2}
                         +\tfrac12\int(x')^2\,d\mu^t_{f,f}\right].
$$
先用 (6)，再用 (4)，并计入先前剔除的行。由[二次型的边界导数](../larger/high.md#边界的一阶导数)，
$$
      0\le A(h,b)\le A(f,b)=\lim_{t\to\infty}\lim_n V_t(f,b)
                       \le C_1 L^{-1/2}+C_5 L^{3/4}\delta^{1/4}.
$$
固定 $L$ 先令 $\delta\downarrow0$，再令 $L\to\infty$，即得 (2)。这里所有联合极限都只需在非负窗 $F,g,h,b$ 上取，$h$ 与 $b$ 的相对位置不限。
