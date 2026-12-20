# 热核插入的第二个平方项

## 设定与结论

取 $N=d+1,\ d\ge3$，任意正强度路径的两端 $p,q$，加闭合键 $J C_{pq}$，$J>0$。记号与[热核插入](../../infrared/sharpness/heat-seam.md)相同，
$$
     m=G e_p,\quad g=m_q,\quad K=G-mm^\mathsf T,\quad A=-K',\qquad
     H=m',\quad T_i=\mathbb E Y_iY_q,\quad D=J(g-JT_q),
$$
$Y$ 是钉住 $p$ 后的一根横向分量，撇号对 $J$ 求导。

**命题。** 存在 $0<a<1$ 使得
$$
 \begin{aligned}
 A'+(d/J+2g)A
    &\succeq 2HH^\mathsf T+2dTT^\mathsf T
       + C^{-1}(H-aT)(H-aT)^\mathsf T,\\
 C&=\frac{2d D}{(d-2)M^2}+\frac{a(1-a)}{2d},\\
 M&=\max\{d+1,\ 2J-2,\ \sqrt{(d+3)^2+4J^2}-3\},\\
 a&\ge\frac{d}{\sqrt{d^2+4(d+2)D+4J^2}} .
 \end{aligned}                                                        \tag{1}
$$
此式保留热核插入的两个余量，再用 Bessel 比关于球谐次数的差商估计。它对角度响应 $H,T$ 的一个特定线性组合给出额外控制。

## 测量键的三个函数

沿用[非均匀单环的公共预解式](../../infrared/sharpness/discrete-loop.md)。暂把球谐次数 $\ell$ 视作固定，写
$$
   h=2\ell+d,\qquad z=h^2/4,\qquad
   b=b_h(J)=\frac{I_{(h+1)/2}(J)}{I_{(h-1)/2}(J)},\qquad u=b_{h+2}(J).
$$
定义
$$
       c_\ell=\frac{b+b^{-1}}2,\qquad
       v_h=\frac{J\partial_J b}{b},\qquad t_\ell=v_h/h .
$$
有
$$
 0<v_h<1,\qquad
    t_\ell\ge\frac1{\sqrt{h^2+4J^2}},\qquad
     0\le\frac{c_{\ell+1}-c_\ell}{z_{\ell+1}-z_\ell}\le \frac1{JM}.
                                                                         \tag{2}
$$

事实上 $b$ 是 $h+1$ 维单点球面均值，
$$
          b'=1-b^2-hb/J,\qquad
          1/b-u=(h+1)/J,\qquad v_h=1-J(b-u).
$$
第一式来自球面分部，第二式用 Bessel 递推。因 $b'>0,\ b>u$，即得 $v_h\in(0,1)$。求导得
$$
              Jv_h'=h+v_h-v_h\sqrt{(h+v_h)^2+4J^2}.
$$
在 $v_h=h/\sqrt{h^2+4J^2}$ 处，右端非负，因为
$\sqrt{(h+v_h)^2+4J^2}\le\sqrt{h^2+4J^2}+v_h$。下界函数严格递减，且原点附近
$v_h=1-2J^2/[(h+1)(h+3)]+O(J^4)$ 高于该下界，故不会首次穿过。


令 $r=b/u-1$。直接相减并求导，
$$
    \frac{c_{\ell+1}-c_\ell}{z_{\ell+1}-z_\ell}=\frac r{2J},\qquad
    Jr'=(1+r)(2-Br),\qquad B=h+1+2Ju .
$$
起点 $r(0)=2/(h+1)$。由 $B>h+1$ 及原点级数得 $r\le2/(h+1)$。又有 $u\ge1-(h+2)/(2J)$。确实在与右侧相等的正点，球面方程给 $u'=(h+2)^2/(4J^2)>(h+2)/(2J^2)$。故 $B\ge2J-1$，$1/(J-1)$ 在 $J>1$ 上是 $r$ 方程的上解。

再置 $S=\sqrt{(h+3)^2+4J^2}$。从 $1/u-b_{h+4}=(h+3)/J$ 和 $b_{h+4}<u$ 得 $B\ge S-2$。要使 $2/(S-3)$ 为上解，只须
$$
                  B\ge S-3+\frac{4J^2}{S(S-1)}.
$$
$S\le(h+3)^2$ 时由 $B\ge S-2$ 即得。否则用
$2J\ge S-(h+3)^2/S$ 及 $B\ge2J-1$，右式也成立。初始 $2/(S-3)=2/h>r(0)$。合并三个上解得到 (2)。

## 精确的二阶矩

同上述非均匀单环的记号，记 $\pi_\ell$ 为闭环球谐次数分布，$a_\ell$ 为完整一圈路径的相邻特征值比的乘积，$b_\ell^{\rm up}=\pi_\ell\gamma_\ell$。以下 $E$ 表示对
$$
     \nu_\ell=h b_\ell^{\rm up}(1-a_\ell)/d,\qquad
                  \kappa_\ell=\frac h2\frac{1+a_\ell}{1-a_\ell}
$$
中的概率 $\nu$ 取均值。则
$$
                E\kappa=d/2+2D,\qquad Ez=d^2/4+(d+2)D.               \tag{3}
$$
为证，$C_\ell=\ell(\ell+d-1)$ 满足 $\sum\pi_\ell C_\ell=dD$。在闭环的 $p$ 点拆开两条作用边，把 $J$ 所接的方向与另一方向内积记为 $u$。按[拆点的次数公式](../../infrared/sharpness/cycle.md#圈上的非交错读数)，对数配分在 $u=1$ 的导数是 $\sum\pi C_\ell/d$。直接旋转 $J$ 所接的方向后取二阶角导，得到同一导数为 $Jg-J^2 T_q$。又
$$
      2dE\kappa=\sum_\ell\pi_\ell[\gamma_\ell h^2+\mu_\ell(h-2)^2]
                      =\sum_\ell\pi_\ell[4C_\ell+d^2] ,
$$
其中 $\mu_\ell$ 是降次权。第二条 (3) 随即由[热核系数的均值公式 (3)](../../infrared/sharpness/discrete-loop.md#闭合与无穷小时间)得到。

特别地设 $P_\ell$ 为该文的周期矩阵，$p_\ell=P_\ell e_p$，有
$$
           -\operatorname{Cov}_\nu(p_\ell(p),z_\ell)=\frac{2D}{d}.     \tag{4}
$$
因为 $p_\ell(p)=\kappa_\ell/(2z_\ell)$ 且 $E p_\ell(p)=1/d$。


## 两项余量

任意测试列 $w$ 可减去 $w^\mathsf T m$ 倍的 $e_p$，因 (1) 所有矩阵及向量在 $p$ 的行全为零。以下 $w^\mathsf T m=0$。将 $p$ 拆开，在对应路径中先经过强度 $J$ 的边到 $q$，再经过其余路径返回 $p$。记 $q_\ell$ 为[反周期矩阵的起点列](../../infrared/sharpness/discrete-loop.md#闭合与无穷小时间)，$w$ 在 $p$ 的系数放在返回的末点。置
$$
            X_\ell=w^\mathsf T p_\ell,\qquad
            Y_\ell=\kappa_\ell w^\mathsf T q_\ell.
$$
由周期和反周期公式，
$$
 \begin{aligned}
    E X&=0,\qquad E Y=J T_w,\qquad
    w^\mathsf T P_\ell e_q=c_\ell X_\ell+\frac{1+t_\ell}{J}Y_\ell,\\
    H_w&=d E[cX]+(d/J) E[tY].
 \end{aligned}                                                        \tag{5}
$$
第二个均值用[插入热核时的差列](../../infrared/sharpness/heat-seam.md#热核导数给出微分不等式)。第三式在单个顶点处只需把从起点到该点的路径积除以 $b$，从末端到该点的路径积乘以 $b$，并用
$(1-b^2)/(hb)=(1+t_\ell)/J$。最后一式因为 $w^\mathsf T G e_q=H_w+dT_w$。

用[矩阵值谱](../../infrared/sharpness/discrete-loop.md#端点相识别后的预解式)
$P_\ell=\int r_\ell(\lambda)\,dM(\lambda)$，$r_\ell(\lambda)=(z_\ell+\lambda)^{-1}$，定义
$$
       B_w=\int-\operatorname{Cov}_\nu(r_\ell(\lambda),z_\ell)
                             \ w^\mathsf T dM(\lambda)w .
$$
由 (2) 和双份协方差公式，
$$
 \left|\operatorname{Cov}_\nu(r_\ell(\lambda),c_\ell)\right|
     \le-\frac1{JM}\operatorname{Cov}_\nu(r_\ell(\lambda),z_\ell).
$$
在矩阵值测度上用 Cauchy 不等式和 (4) 得
$$
                 |E[cX]|^2\le\frac{2D}{dJ^2M^2} B_w .                \tag{6}
$$
这里 (1) 的常数 $M$ 和测度 $dM(\lambda)$ 按有无微分记号区分。

在[热核行和 (6)–(8)](../../infrared/sharpness/discrete-loop.md#一条矩阵值谱的行和)中，保留行和余量 $(1-2/d)B_w$ 以及 $E Y^2$ 的方差部分。若 $F$ 表示热核导数，则
$$
              \frac2d F[w,w]\ge (1-2/d)B_w+2E Y^2 .
$$
因此[热缝微分不等式](../../infrared/sharpness/heat-seam.md#热核导数给出微分不等式)可加强为
$$
     w^\mathsf T[A'+(d/J+2g)A]w
       \ge 2H_w^2+2dT_w^2+
                 \frac{d-2}{J^2}B_w+\frac{2d}{J^2}\operatorname{Var}_\nu Y .
$$
取 $a=d E t_\ell$。由 (2)、(3) 及 Jensen 不等式有 (1) 中的下界，且 $0<dt_\ell<1$，故
$\operatorname{Var}_\nu t_\ell\le a(1-a)/d^2$。由 (5)、(6) 和 Cauchy 不等式，
$$
        |H_w-a T_w|^2\le
       \left(\frac{2dD}{(d-2)M^2}+\frac{a(1-a)}{2d}\right)
       \left(\frac{d-2}{J^2}B_w+
                   \frac{2d}{J^2}\operatorname{Var}_\nu Y\right).
$$
这就得到 (1)。


## 消去公共分量

令 $R=d(T-H)$。作为 (1) 的一个直接推论，
$$
                   A'+(d/J+2g)A\succeq\frac1{d+1} RR^\mathsf T .      \tag{7}
$$
对给定 $T_w-H_w$，将 (1) 右侧在另一个实变量上取下确界，得到
$$
           \frac{2[2dC+d+a^2]}{2(d+1)C+(1-a)^2}
                                  (T_w-H_w)^2 .
$$
要使前方系数至少为 $d^2/(d+1)$，代入 (1) 后只须
$$
   \frac{4(d+1)D}{M^2}
       \le 1+\frac2d+
         \left(1+\frac1d+\frac2{d^2}\right)a+\frac{a^2}d .            \tag{8}
$$
有 $D\le J$ 及
$$
 M^2\ge d^2+4J^2\frac d{d+3}.
$$
后一条只须在 $M$ 的第三个候选值平方中，用
$\sqrt{(d+3)^2+4J^2}-(d+3)\le2J^2/(d+3)$。

若 $2J\le3d$，由算术几何平均，(8) 左侧至多
$(1+1/d)\sqrt{1+3/d}\le1+3/d$。而 $a\ge d/(d+2+2J)\ge d/(4d+2)$，右侧至少为 $1+3/d$，这里用 $d^2+d+2\ge4d+2$。若 $2J\ge3d$，则
$4(d+1)J/(d^2+4J^2d/(d+3))$ 递减，代入 $2J=3d$ 得上界
$6(d+1)(d+3)/[d(10d+3)]<1+2/d$。这证明 (8) 从而证明 (7)。

## 增广条件的单点写法

对任意有限图的指定点对 $p,q$，仍用开头的记号和在 $J$ 上的导数。设 $0<g<1$。则[增广条件](cycle-matrix.md#端点修正)等价于
$$
          A\succeq \frac1{dg} RR^\mathsf T+
                            \frac{g(d+2)}{1-g^2} HH^\mathsf T .        \tag{9}
$$
事实上对 $w^\mathsf T m=0$ 写 $k=w^\mathsf T G e_q=H_w+dT_w$，故
$R_w=k-(d+1)H_w$。在增广条件中以 $w+y e_p$ 作测试，得到应非负的二次式
$$
     w^\mathsf T A w-2yH_w+
      \frac{1-g}{2(N+g)}[(1+g)y+k]^2
      -\frac{1+g}{2(N-g)}[(1-g)y-k]^2 .
$$
$y^2$ 系数为 $dg(1-g^2)/(N^2-g^2)>0$。取 $y$ 的下确界就得到 (9)，而 (9) 中两边在 $p$ 行列都为零，不再需要 $w^\mathsf T m=0$ 的约束。(7) 是微分不等式，单独并不证明 (9)。
