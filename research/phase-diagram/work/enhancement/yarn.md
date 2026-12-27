# 终点校正的统一下界与钉住图的四腿余量

研究推导，待复核。用[终点校正](pivot.md)的有限图、$w,\lambda,H$。记 $l=N-2$，$N=3,4$。下界完全不读度数、图大小或强度。

## 权的下界

有
$$
                      \boxed{\quad w(r)\ge \frac{G}{N}(1-r).\quad}   \tag{1}
$$
事实上由[两种单调性](pivot.md#系数的符号)，$P'(r)\ge P(r)/(2r)\ge G/2$。以 $K$ 为该文的两端有效核，置
$$
    Z(r)=\int K(\sqrt r\cos\theta)\,\frac{d\theta}{2\pi}
         =\sum_{j\ge0} a_j r^j,\qquad a_j\ge0,\qquad
    \rho(r)=Z(r)(1-r)^{\alpha-1},\quad \alpha=l/2 .
$$
$r$ 的密度 $m$ 是 $\rho$ 的归一化。由角矩
$\int\sin^2\theta\cos^{2j}\theta/\int\cos^{2j}\theta=1/(2j+2)$，
有
$$
                 2D(r) Z(r)=\int_0^r Z(s)\,ds .
$$
记 $\bar r=\int u\,m(u)\,du$。因 $P(u)-(G/2)u$ 不减，在 $[0,r]$ 和整段比较均值得
$$
 \int_0^r (G-P(u))\rho(u)\,du
             \ge \tfrac G2 \int_0^r(\bar r-u)\rho(u)\,du .
$$
对右端用各 $\rho_j(u)=u^j(1-u)^{\alpha-1}$ 分解。其归一总体均值为 $m_j=(j+1)/(j+1+\alpha)$。缩到 $[0,r]$ 时各项质量相对全段的比率随 $j$ 不增，故在截短的和中把 $\bar r$ 换成各个 $m_j$ 只会减小。逐项积分，
$$
 \int_0^r(\bar r-u)\rho(u)\,du
     \ \ge\ (1-r)^\alpha\sum_j\frac{a_j r^{j+1}}{j+1+\alpha}
     \ \ge\ \frac{(1-r)^\alpha}{1+\alpha}\int_0^r Z(u)\,du .
$$
代回[权的积分式 (4)](pivot.md#留住-x-方向的转动)即得 (1)。

## 任意活动点积多项式

仍钉 $s_a=e_X$，记
$$
       T_{ij}=X_iX_j+Y_iY_j,\qquad s_i=(X_i,Y_i,V_i).
$$
取 $T_{ij}$ 和 $X_i$ 的任意非负系数多项式 $F$，允许重复位置及包括 $b$。这里 $F$ 视为坐标的多项式，$\partial_{Y_i}$ 按环境实坐标微分。则
$$
 \boxed{\quad
    \operatorname{Cov}(X_b,F)\ \ge\
      \nu[\operatorname{Cov}(H,F\mid(r_i)_i)]
         +\frac GN\ E\sum_{i\ne a}
                   Y_b(V_b\cdot V_i)\partial_{Y_i}F ,
               \quad}                                                \tag{2}
$$
右侧两项非负。对第一项，用 (1) 中的角读数记号时须注意，给定表仍在角变量上取 $H$ 与 $F$ 的实际协方差。

证明如下。按[终点的角展开](pivot.md#结论)与圆周 Ginibre，第一项非负。$E[H\mid (r_i)_i]$ 固定 $r_b$ 后对其余半径不减，$E[F\mid (r_i)_i]$ 也如此，因 $F$ 的角展开是余弦荷词的非负线性组合，各系数随表不减。条件半径 FKG 和 $E[H\mid r_b]=G$ 使两份条件均值之间的协方差也非负。

将[横向转动](pivot.md#留住-x-方向的转动)的测试再乘 $F$，保留落在 $F$ 上的一阶项，得
$$
         E[(X_b-H)F]= E\left[
          \frac{w(r_b)}{1-r_b}\sum_{i\ne a}
                         Y_b(V_b\cdot V_i)\partial_{Y_i}F\right].
$$
给定表后每一项的角均值非负，因为两块独立，余块点积均值非负，活动块被积式是坐标的非负系数多项式。按普通铁磁幂展开逐点积分，非零项都非负，钉点也只给零或一。故可用 (1) 提出 $G/N$。这证明了 (2)。

例取 $F=T_{cd}$，令 $Z$ 是余块中的一根坐标。由余块的对称性，
$$
       \operatorname{Cov}(X_b,T_{cd})
               \ \ge\ \frac{2l G}N E[Y_b Z_b Y_c Z_d].
$$
原来的点积目标则为
$$
     \operatorname{Cov}(X_b,C_{cd})
       =(l+1)\operatorname{Cov}(X_b,T_{cd})
                              -l\operatorname{Cov}(X_b,X_cX_d),
$$
因垂直于 $X$ 的各轴对称。(2) 加强了第一项的下界，却还没有吸收后一项。
