# 单窗亏损控制任意分量的全部受控横向二点

**研究推导，待复核。** 任意有限零场铁磁球面图，任意整数 $N\ge2$，允许任意半径。沿用[实场桥](../amplitude/transverse.md)的实际坐标。取非负 $f$，
$$
      V=\langle X_f^2\rangle,\qquad
      d=V^2-\langle X_f^4\rangle/3,\qquad
      L(t)=\langle X_f\rangle_{t f}/t,\quad t>0 .
$$
对所有实窗 $|g|,|h|\le f$，有绝对常数 $C$ 使
$$
 \boxed{\ \left|\langle Y_gY_h\rangle_{t f}-\langle Y_gY_h\rangle\right|
    \le C\sqrt{V(V-L(t))}
    \le C t\sqrt{Vd}.\ }                                           \tag{1}
$$
将横向二点换成纵向协方差也成立。甚至对 $f=\sum_j f_j$ 的任意非负分拆，可以先取 $g=f_j,h=f_k$ 对所有有序对的左侧之和，右侧仍不变。单看一个窗的亏损足够，不需假定其余探针的联合 Wick 极限。对 $N\le4$，[振幅法 (4)](change.md#横向读数本身的去场)还有 $t^2 d/2$ 的横向界。

## 一侧荷源

记 $z=X+\mathrm i Y$，
$$
      Z(p,q)=\langle e^{z_p+\bar z_q}\rangle,\qquad
      F=\log Z,\qquad G(g,h)=\langle z_g\bar z_h\rangle .
$$
在 $p,q\ge0$，有
$$
     F_{p_i p_j}\le0,\qquad
     0\le \partial_{p_i}F(p,q)\le G(i,q).
                                                                    \tag{2}
$$
说明逐项符号。用[两个独立荷源的逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，固定 $q\ge0$ 后关于 $p$ 是系数非负的实稳定多项式极限。确实两侧总次数配平，先将 $p,q$ 代成 $-\mathrm i p,\mathrm i q$，再由右半平面取边界即可。对稳定多项式在实点取 $p_i$ 对数偏导，单独把 $p_j$ 移到上半平面，所得函数虚部非正，这是把其余变量也先移入开半平面后作一元对数导数求和。故回到各变量正实时，对 $p_j$ 的导数非正；取极限得第一式。第二式的下界由非负系数，上界只需把 $p$ 降到零。$q$ 侧同理。

设 $u=t/2$，在 $p=q=u f$ 读导数。令 $F_{p_gp_h}$ 表两次分别沿 $g,h$ 的方向导数，混合导数类似。由镜映和共同旋转，
$$
 \begin{aligned}
      F_{p_g q_h}&=\operatorname{Cov}_{tf}(X_g,X_h)
                                      +\langle Y_gY_h\rangle_{tf},\\
      F_{p_g p_h}&=\operatorname{Cov}_{tf}(X_g,X_h)
                                      -\langle Y_gY_h\rangle_{tf}.
 \end{aligned}
$$
故
$$
    |F_{p_g p_h}|\le -F_{p_f p_f}
       =-tL'(t)\le 2(V-L(t)).
                                                                    \tag{3}
$$
末步按[单轴的零点乘积](../traceaxis/tilt.md#与普通源相同的交错)，$s=t^2/2$ 下 $L(t)=\sum_l\lambda_l/(1+s\lambda_l)$，$\sum\lambda_l=V,\ \sum\lambda_l^2=d$。这也给出 $V-L(t)\le s d$。允许线性指数项时直接计为 $L$ 的常数项。

## 反号荷只作一次差分

先取 $0\le g\le f$，定义
$$
    D(v)=G(g,f+v h)-\frac1u F_{p_g}\big(uf,u(f+v h)\big).
$$
对实 $|v|\le1/2$，由 (2) 得 $D(v)\ge0$。在 $v=0$，对 $g$ 放大到 $f$ 得
$$
       D(0)\le 2(V-L(t)).
$$
对 $|v|\le1/4$ 还有更局部的估计
$$
                       |D''(v)|\le C G(g,f).
$$
事实上 $v\mapsto F_{p_g}(uf,u(f+vh))$ 在 $|v|<1$ 全纯且实部非负。由两荷右半平面稳定性，在 $p$ 中另加 $w g$，对 $w$ 在零处用稳定逼近的对数导数即得。零窗位置可加趋零的正数再由 Hurwitz 去掉。该函数在零处为非负实数，不超过 $uG(g,f)$。在圆盘上用正实部函数估计，再用 Cauchy 估计，即得所需二阶导数界。

令 $G_*=G(g,f)$。在实区间比较 $D(0)$ 与 $D(\pm r)$，取 $r=\min(1/4,\sqrt{D(0)/G_*})$，零值取极限，利用 $0\le D(0)\le G_*$ 得
$$
   |G(g,h)-F_{p_g q_h}|=|D'(0)|\le C\sqrt{G_* D(0)} .
$$
对分拆中的每个 $g=f_j$，令 $h$ 为 $f_k$ 按各自误差符号作和，可将这一行全部误差绝对值相加。再对 $j$ 求和用 Cauchy–Schwarz，因 $\sum G_*=2V$，$\sum D(0)\le2(V-L(t))$，便有 $C\sqrt{V(V-L(t))}$。同号项 (3) 也是逐项同号，可直接相加。两式结合即得分拆结论。一般 $g$ 拆正负即可，$V=0$ 时按非负窗直接处理。


## 在首根以内的加强

若只取固定一对探针且 $t^2\sqrt d\le c$，则在所有分量上 (1) 右端可改为 $Ct^2d$。这里的常数绝对。设 $0\le g\le f$，$a=f+v h$，$|v|\le1/2$。置
$$
 D_g(x;a)=G(g,a)-F_{p_g}(xf,a).
$$
按总荷匹配，这在 $x=u^2$ 时就是前节的 $D(v)$。固定 $a\ge0$，在稳定多项式逼近中，$F_{p_g}(xf,a)$ 是关于 $x$ 有非负留数的对数偏导，极点均在负实轴。它在正轴非负且有界，故是非负常数加若干 $c_j/(1+x y_j)$，其中 $c_j,y_j\ge0$，且每个 $y_j$ 都是 $Z(xf,a)$ 一枚根的绝对值倒数。于是
$$
       D_g(x;a)=\sum_{n\ge1}(-1)^{n-1} b_n(a)x^n,\qquad
       0\le b_n(a)\le b_1(a)\left(\tfrac12 R_{ff;aa}\right)^{(n-1)/2}.
$$
这里 $R$ 用[弱外腿页](mixed.md#同号两腿的双线性型)的记号。确实有限逼近的第 $n$ 项为 $\sum c_j y_j^n$，最大 $y_j$ 受全部平方和开方控制，平方和为单变量负对数二阶导。先在有限逼近处比较导数，再逐项取极限即得所写式子，其中 $b_1(a)=R_{gf;aa}/2$。

因 $0\le a\le 2f$，按[两对依次放大](mixed.md#受控子窗)，$R_{gf;aa},R_{ff;aa}\le32d$。$b_n(a)$ 在 $a$ 上为次数 $n+1$ 的齐次多项式，由 $\log Z$ 在 $x=0$ 的 Taylor 展开及总荷匹配可见。对 $v\in[-1/2,1/2]$ 用一元多项式的 Markov 导数界，在 $v=0$ 的导数至多为
$$
            2(n+1)^2\,16d\,(4\sqrt d)^{n-1}.
$$
故在 $x=t^2/4$ 且 $t^2\sqrt d\le 1/2$ 时可逐项求导，得 $|D'(0)|\le C t^2 d$。再用 (3) 即得。此处不主张较强阶数在分拆后任意逐项求绝对值仍然成立。


## 磁端与辅助实场可以不同窗

上面的首根内估计对任意弱外腿也有相对形式。令 $w\ge0$，$W=V(w,f)=\langle X_w X_f\rangle>0$，另取 $0\le g\le f$。在 $t^2\sqrt d\le c$ 时，
$$
 \boxed{\quad
 \left|\frac{\langle X_w X_f\rangle_{tY_g}}W-1\right|
       +\left|\frac{\operatorname{Cov}_{tX_g}(X_w,X_f)}W-1\right|
              \le C t^2\sqrt d .
 \quad}                                                           \tag{5}
$$
这里 $tY_g,tX_g$ 指两个不同轴上的实场。第一项的比即
$\mathbb E_0\langle e^{tY_g}\rangle_{q_*}/\langle e^{tY_g}\rangle_{q_0}$，由给普通桥两端第一色并积分第二色的磁腿得到，主桥终点仍用 $f$。没有在 (5) 中假定 $W$ 有任何统一下界。

具体地，令 $0\le r,a\le 2f$，把前一节的函数改为
$$
               G(w,a)-F_{p_w}(x r,a).
$$
同一稳定逼近给第 $n$ 项绝对值上界
$$
        \tfrac12 R_{wr;aa}
                \left(\tfrac12 R_{rr;aa}\right)^{(n-1)/2}
             \le C W\sqrt d\,(8\sqrt d)^{n-1}.
$$
因 $R_{wr;aa}^2\le R_{ww;aa}R_{rr;aa}$，且 $R_{rr;aa}\le 128d$。分别取 $(r,a)=(g+v f,g),(g,g+v f)$，$0\le v\le1$，在端点零处用同一多项式导数界。$x=u^2$ 时求导，利用 $F_{p_w}(x r,a)=u^{-1}F_{p_w}(u r,u a)$，得
$$
     |F_{p_w p_f}|+|G(w,f)-F_{p_w q_f}|
         \le C t^2 W\sqrt d
$$
于 $p=q=u g$，可取 $t^2\sqrt d\le 1/4$。镜映及共同转角即给 (5)。
