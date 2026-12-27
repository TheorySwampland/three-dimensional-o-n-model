# 用两端各一份三加一亏损下控同号高荷

**研究推导，待复核。** 取有限零场球面铁磁图，固定整数 $N\ge2$，允许逐点确定半径。用实际两根实轴 $X,Y$，$z=(X+\mathrm iY)/\sqrt2$，$V(u,v)=\langle X_u X_v\rangle$。取非负窗 $f,w$，置
$$
 \begin{gathered}
   L=V(f,w)>0,\qquad
   d_{w|f}=V(f,f)-\frac{\langle X_w X_f^3\rangle}{3L},
      \qquad d_{f|w}=V(w,w)-\frac{\langle X_f X_w^3\rangle}{3L},\\
   P_*=\frac{d_{w|f}d_{f|w}}{L^2},\qquad
             \ell_j=\frac{\langle z_f^j\bar z_w^j\rangle}{j!\,L^j}.
 \end{gathered}
$$
这与[两份三比一亏损](../harmonic/bilateral.md#结论)的 $P_*$ 一致。两份 $d$ 都非负，亦可由下文的矩阵公式读出。

## 结论

有绝对常数 $c>0$ 使每个整数 $j\ge1$ 都满足
$$
 \boxed{\qquad
         \ell_j\ge j!\,c^{j^2}(1+P_*)^{-j(j-1)/2}.
       \qquad}                                                      \tag{1}
$$
特别地
$$
 \boxed{\qquad
    \langle z_f^2\bar z_w^2\rangle
           \ge c'\,\frac{L^4}{L^2+d_{w|f}d_{f|w}} .
       \qquad}                                                      \tag{2}
$$
这在[磁根的窗比较 (1)](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)中将另一窗的方差也改成了相应的三加一亏损。两个方差可以同时很大。另一个方向，$P_*$ 小时由[相对根谱 (1)](../harmonic/bilateral.md#结论)有 $1-\ell_2\lesssim P_*^{1/6}$。各式在固定支撑的局部极限保留。

## 两次实场各保留同号标签

令 $t,s>0$，$q=stL/2$，
$$
 \begin{aligned}
       A(\theta)
         &=\left\langle\exp\big(s X_w+
                        t\cos\theta\,X_f+t\sin\theta\,Y_f\big)\right\rangle
            =\sum_{j\in\mathbb Z} C_j e^{\mathrm i j\theta},\\
       b_j&=C_j/C_0 .
 \end{aligned}
$$
则 $C_{-j}=C_j\ge0$，并有
$$
              \boxed{\qquad
          b_1^{j^2}\le b_j\le q^j\ell_j/j!\qquad(j\ge1).
                    \qquad}                                       \tag{3}
$$
添加一个圆周点，$\xi=e^{\mathrm i\theta}$，与原图的作用为
$t\operatorname{Re}(\bar\xi\,\zeta_f)$，$\zeta=X+\mathrm iY$。在此图加 $s X_w$ 实场后 $b_j=\langle \xi^j\rangle$。给定原图每点的平面外分量，得有非负场的铁磁 XY。用[圆周上的二次幂下界 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)，再按带此场及圆周点的律取平均并用 Jensen，得左侧及非负性。

对原图或上述加点图，若 $P$ 是 $j$ 枚同号的 $\zeta$ 或 $\xi$ 标签的乘积，则对非负窗 $u$，
$$
       0\le\langle P\rangle_{h X_u}
          \le\frac{(h/2)^j}{j!}\langle P\bar\zeta_u^j\rangle_0 .
                                                                    \tag{4}
$$
指标零指这份图不加实场，圆周点的作用仍在。确实按共同转动求导，
$$
   h\partial_h\langle P\rangle_{h X_u}
       =j\langle P\rangle_{h X_u}
        +h\big(\langle P\zeta_u\rangle_{h X_u}
                     -\langle P\rangle_{h X_u}
                         \langle\zeta_u\rangle_{h X_u}\big).
$$
括号非正。逐个加入 $P$ 的同号标记后，每一步对 $\zeta_u$ 的一阶对数导数均不增，由[两荷源稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)及[同号符号](../../center-plane/charge.md#全图的二阶符号)得到。加点图可先在新点也取 $N$ 维球面，作用只用前两轴，再对其余轴加趋于无穷的负平方势，收敛到圆周先验。两荷源逼近容许该作用及势。有零分母先加小正场再取极限。因此 $h^{-j}\langle P\rangle_{h X_u}$ 不增，零处按荷平衡取首项即为 (4)。正性用条件角图展开。按非负系数求和允许 $P$ 为同号磁窗的幂。

先以 $P=\xi^j$ 用 (4)，在所得零场图中共同旋转使 $\xi=1$，再回原图用一次 (4)，得到
$$
       b_j\le \frac{(s/2)^j}{j!}\langle\bar\zeta_w^j\rangle_{t X_f}
             \le \frac{(st/4)^j}{(j!)^2}
                          \langle\bar\zeta_w^j\zeta_f^j\rangle .
$$
这正是 (3) 右侧。特别地 $b_j\le q^j/j!$，因[无碰撞概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)给 $\ell_j\le1$。

## 两端共线时的一阶项

写 $Z_f(t)=\langle e^{tX_f}\rangle$，$Z_w(s)$ 同理。对 $q\le1$，
$$
    \frac{\langle e^{s X_w\pm t X_f}\rangle}{Z_f(t)Z_w(s)}
      =1\pm 2q+O\big(q(s^2d_{f|w}+t^2 d_{w|f})+q^2\big).           \tag{5}
$$
在[两窗实对称矩阵](../duplicate/character.md#从行列式的模到谱计数)中取 $f,w$ 依次对应 $D,E$，过渡块为 $J$。对固定图先在稳定多项式逼近上算，分子为
$$
       \det\left(I+\mathrm i
              \begin{pmatrix}D&J^\top\\J&E\end{pmatrix}
                        \begin{pmatrix}\pm t I&0\\0&s I\end{pmatrix}
           \right).
$$
这里把逼近常数项取一。由二阶、四阶迹词即[三枚同窗的迹式](../duplicate/third.md#过渡矩阵的另一项求和)，
$$
    \|J\|_{\rm HS}^2\to L,\qquad
    \|J D\|_{\rm HS}^2\to Ld_{w|f}/2,\qquad
    \|E J\|_{\rm HS}^2\to Ld_{f|w}/2 .
$$
取 $R_s=(I+\mathrm i s E)^{-1}$、$S_{\pm t}=(I\pm\mathrm i t D)^{-1}$。两者范数至多一。由 Schur 补，分别除两个单窗因子后得
$$
           \det(I\pm st R_s J S_{\pm t}J^\top).
$$
增量的迹范数至多 $st\|J\|_{\rm HS}^2$，所以常数项及一次迹以后的和至多 $O(q^2)$，按逼近上极限读。沿 $E,D$ 各自的本征基写出一次迹。对实数 $a,b$，
$$
 \left|1-\operatorname{Re}\frac1{(1+\mathrm i a)(1+\mathrm i b)}\right|
                     \le 2(a^2+b^2).
$$
以矩阵元平方 $|J_{ij}|^2$ 加权即可，由极限为实数得到 (5)。

## 选择剂量

取小的绝对常数 $\epsilon>0$，令
$$
         q=\epsilon(1+P_*)^{-1/2},\qquad
                 s^2d_{f|w}+t^2d_{w|f}\le5\epsilon .
$$
两份亏损均正时把两项均取 $2q\sqrt{P_*}$；含零项时仍可满足上界。由 (5)，
$$
      \frac{A(0)-A(\pi)}{Z_f(t) Z_w(s)}
          =4q+O(q\epsilon),\qquad
      \frac{C_0}{Z_f(t)Z_w(s)}
          \le\frac{A(0)+A(\pi)}{2 Z_f(t)Z_w(s)}
          \le 1+C\epsilon .
$$
左式的分子恰为 $4 C_0\sum_{j\ge1,\ j\ {\rm 奇}} b_j$。由 (3) 其余奇次的和至多 $O(q^3)$，故 $b_1\ge q/2$。代回 (3) 即为 (1)。
