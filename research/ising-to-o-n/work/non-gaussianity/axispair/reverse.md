# 单腿的两种场强与反向留数

**研究推导，待复核。** 沿用[圆周加点](ghost.md)的有限图、两窗 $f,w$、$L,d_{w|f},d_{f|w},\ell_j$。将 $Z_f(t)=\langle e^{t X_f}\rangle$ 写成单窗根表，$1+t^2\lambda/2$ 是其最大倒根的因子。两种实场响应按零场响应归一，
$$
               u(s)=\frac{\langle X_f\rangle_{s X_w}}{sL},
            \qquad
               v(t)=\frac{\langle X_w\rangle_{t X_f}}{tL}.
$$
两者在零处取一。固定任意 $s>0$，记 $a=sL u(s)$ 以及
$$
     K_s=sLa+\min\!\left\{\lambda,\frac{d_{w|f}}{u(s)}\right\}.
$$
这里只假定 $L>0$。由[单腿的正留数](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，$0<u(s),v(t)\le1$。

## 结论

任意正整数 $j$ 有
$$
   \boxed{\quad
       \langle (X_f+\mathrm i Y_f)^j\rangle_{s X_w}
            \ge c_j\,a^j
                       \left(\frac{a^2}{K_s}\right)^{j(j-1)/2} .
          \quad}                                                    \tag{1}
$$
特别地，按 $w$ 到 $f$ 的两条普通桥质量与独立乘积之比 $J_2=\ell_2$ 读，
$$
    \boxed{\begin{aligned}
           a^4&\le C J_2(sL)^2 K_s ,\\
           u(s)&\le C\left(J_2^{1/3}
                     +J_2^{1/4}\frac{\lambda^{1/4}}{\sqrt{sL}}\right).
    \end{aligned}}                                                   \tag{2}
$$
常数与两份方差、真实场强及分量数无关。若 $J_2\to0$，则所有 $sL\gtrsim\sqrt\lambda$ 的反向场响应与其线性预报之比都趋零。只知道反向留数的一次矩很大时，还不能由此一次矩断言固定区间的质量小。

## 保留一边的实场

取[共线的矩阵](ghost.md#两端共线时的一阶项) $D,E,J$，先在多项式逼近上算。为避免与桥比相混，$J$ 只指矩阵。写
$$
 \begin{aligned}
     M&=sJ^\top(I+\mathrm i s E)^{-1}J=A+\mathrm i B,\qquad
       T=(I+t^2D^2)^{-1},\quad S=t D T,\\
     R_\pm&=\det(I\pm t(T\mp\mathrm i S)M).
 \end{aligned}
$$
$A,B$ 是实对称阵，$A\succeq0$。$R_\pm$ 的极限是
$\langle e^{s X_w\pm t X_f}\rangle/(Z_w(s)Z_f(t))$。下列上下界凡涉及逼近均按极限或上极限读。对 $t=0$ 求一阶微分，再用 Schatten 的 Cauchy 不等式，有
$$
   \operatorname{tr} A\longrightarrow a,\qquad
   \|M\|_1\le s\|J\|_{\rm HS}\|(I+\mathrm i s E)^{-1}J\|_{\rm HS}
                  \longrightarrow \sqrt{sLa}=:b
$$
其中箭头用于右端，$\|\cdot\|_1$ 表迹范数。并且
$$
 \begin{aligned}
   \operatorname{tr}[(I-T)A]
     &\le t^2\operatorname{tr}(D^2 A)
      \le t^2\min\{\|D\|^2\operatorname{tr} A,\ s\|JD\|_{\rm HS}^2\}\\
     &\le \tfrac12 t^2\min\{\lambda a,\ s Ld_{w|f}\}+o(1).
 \end{aligned}                                                       \tag{3}
$$
这里 $\|D\|^2\to\lambda/2$ 由 $Z_f$ 的最近零点及紧集收敛。选 $t=\epsilon K_s^{-1/2}$，其中 $\epsilon$ 为小的绝对正数，则 $ta\le tb\le\epsilon$，(3) 给 $\operatorname{tr}(T A)\ge(1-\epsilon^2/2)a-o(1)$。

关键是把差的余项也保留一个 $a$。同时将 $M$ 换成 $\mathrm iB$ 后，两个行列式互为共轭，差的实部为零。恢复 $A$ 时，常数和一次迹以外的全部变化为 $O(t^2ab)$，因为 $\|T\mp\mathrm i S\|\le1$、$\|B\|_1\le\|M\|_1$。具体而言，两个迹范数至多 $r$ 的矩阵 $H_1,H_2$，行列式 $\det(I+H)$ 扣去常数和迹后的差至多 $(e^r-1)\|H_1-H_2\|_1$。沿线段求导，在第 $k$ 阶用奇异值分解展开 $k-1$ 枚原阵和一枚增量，秩一项的混合行列式用两组单位向量的外积内积上控，得到 $r^{k-1}\|H_1-H_2\|_1/(k-1)!$。因此
$$
       \operatorname{Re}(R_+-R_-)
                = 2t\operatorname{tr}(T A)+O(t^2 ab)+o(1).
$$
两份 $R_\pm$ 的模至多 $e^\epsilon+o(1)$。故按[圆周系数](ghost.md#两次实场各保留同号标签) $b_j=C_j/C_0$，
$$
                \sum_{j\ge1,\ j\ {\rm 奇}} b_j\gtrsim ta.
$$

## 同号的更高次项

这次先给 $w$ 加圆周点，再用 $f$ 的实场。只做[第一次同号比较 (4)](ghost.md#两次实场各保留同号标签)，便有
$$
          b_j\le \frac{(t/2)^j}{j!}
                         \langle(X_f+\mathrm iY_f)^j\rangle_{s X_w}
                \le \frac{(ta/2)^j}{j!}.
$$
后一步逐枚同号插入，每一枚的期望至多为未插入时的 $a$。因此三次起的和至多 $O((ta)^3)$，$b_1\gtrsim ta$。由 $b_j\ge b_1^{j^2}$ 得 (1)。在 $j=2$ 再用 $b_2\le (stL/2)^2 J_2/2$ 得 (2) 首行。以 $K_s\le sLa+\lambda$ 分两项读即得次行。

## 单个极点上的留数

设第一倒根简单，写
$$
    v(t)=\int\frac{d\nu(r)}{1+t^2r/2},\qquad
    u(s)=\int\frac{d\widehat\nu(r)}{1+s^2r/2},\qquad
          \delta=1-\nu\{\lambda\}.
$$
$\nu,\widehat\nu$ 均为概率。则
$$
 \boxed{\qquad
      J_2\le 2\delta,\qquad
     \widehat\nu[0,B L^2/\lambda]
              \le C\min\{1,(\delta B)^{1/4}\}\quad(B\ge1).
       \qquad}                                                      \tag{4}
$$
事实上，在[一侧实稳定表示 (2)](pencil.md#两个矩阵)中用非负方向 $f,w$，即
$$
       \langle e^{x z_f+y z_w+\bar z_f}\rangle
                \simeq\det(I+xH+yK),\qquad H,K\succeq0 ,
$$
符号 $\simeq$ 表先作多项式逼近。$v(t)$ 是
$L^{-1}\operatorname{tr}[(I+t^2H/2)^{-1}K]$ 的极限，由荷平衡或在 $y=0$ 的对数微分可见。令 $p$ 为 $H$ 最大本征值的单位本征向量。该简单本征值与其余的极限有间隔，故 $p^\top Kp\to L(1-\delta)$。因 $\operatorname{tr} K^2\to L^2(1-J_2)$，得到 (4) 首式。次式将 $s=\sqrt{\lambda/B}/L$ 代入 (2)，在所考察的集合上被积因子至少为 $2/3$。

按[首根上冲的普通桥](../spur/barrier.md#任意弱起端桥上的结论)，在当前图出现正额外根时已有 $J_2=o_{\Pr}(1)$，故可直接在 (2) 用活动点作 $w$，不需先查留数。若该活动点到终窗的响应 $L$ 很小，(2) 中保证反向衰减的场可大到 $1/L$。尚不能据此排除单点活动端。
