# 两端转动的凸函数与两组边能量

研究推导，待复核。取任意有限正强度连通的零场 $O(4)$ 图，允许[两端旋转](../neutrality/window.md#记号)中的削弱表和合并场点。固定不同的 $x,y$，记 $m=\langle s_x\cdot s_y\rangle$，$q$ 为两点的归一二次球谐。沿用该页的 $r,G,H,X,Y,a_i,b_i$，$E$ 为两平面平方半径的平均，$K_{ij}$ 是边强。另记
$$
 \begin{gathered}
    A_i=G_{xi},\quad B_i=G_{yi},\quad C_i=H_{xi},\quad D_i=H_{yi},
      \qquad P_i=A_i+B_i,\qquad Q_i=C_i+D_i,\\
     \theta_i=A_i/P_i,\qquad \phi_i=C_i/Q_i .
 \end{gathered}
$$
本页 $A_i,B_i$ 都是一次二点。对 $t=\theta,\phi$ 定义
$$
    v_i(t)= t_i a_i+(1-t_i)b_i,\qquad
    \mathcal E_t=\frac12\sum_{\{i,j\}} K_{ij}
                 (P_iQ_j+P_jQ_i)(t_i-t_j)^2.
$$

## 正的边项

对每个有界光滑测试 $F$ 有
$$
  \boxed{\begin{aligned}
 E\sum_i v_i(\theta)\partial_i F
     &= E F\left[\mathcal E_\theta+
           (1+X+Y)\sum_{j=x,y}\frac{X^2}{P_j^2}-2Y\right],\\
 E\sum_i v_i(\phi)\partial_i F
     &= E F\left[\mathcal E_\phi+
           (1+X+Y)\sum_{j=x,y}\frac{Y^2}{Q_j^2}-2Y\right].
 \end{aligned}}                                                       \tag{1}
$$
特别对 $\mathcal E=\mathcal E_\theta+\mathcal E_\phi$，有绝对常数使
$$
  \boxed{\begin{aligned}
       2m-C\sqrt q\log(2/q)&\le E\mathcal E\le 2m,\\
              E[(X^2+Y^2)\mathcal E]&\le C q\log(2/q).
 \end{aligned}}                                                       \tag{2}
$$
所以在 $m\to0,\ q\lesssim m^4$ 时，几乎全部能量均值必须在两种一次二点都很小的记录上。对任何固定 $0<\epsilon<3/2$，
$$
        E[\mathbf1_{\{\max(X,Y)>m^{3/2-\epsilon}\}}\mathcal E]=o(m).
                                                                    \tag{3}
$$
这适用于四分量[真实高响应表](physical.md#同阶序列)中的每一份表。

## 凸函数的边差

写 $\lambda$ 为半径密度。先给出 (1) 的一般形式。取任意可微凸函数 $f$，令 $u_i=A_i/B_i$，定义
$$
             d_f(u,v)=f(u)-f(v)-f'(v)(u-v).
$$
在以下表达式可积且分部边界项为零时，
$$
 \begin{aligned}
 E\sum_i B_iD_i f(u_i)\,\partial_i F
    = E F \Big[ &(2r_y-1) f(u_y)+(1-r_y)u_y f'(u_y)-Y f'(u_x)\\
           &+\tfrac12\sum_{i,j} K_{ij}D_iB_j d_f(u_j,u_i)\Big].
 \end{aligned}                                                       \tag{4}
$$
末项取双向和。设第一平面的角配分为 $Z$。按[单点的级数](convex.md#一次微分)，有
$$
         2\partial_i(Z A_i)=Z\left(2\mathbf1_{i=x}
                                           +\sum_j K_{ij}A_j\right)
$$
及 $B$ 的同式。故
$$
          2 B_i\partial_i u_i
          =2(\mathbf1_{i=x}-u_i\mathbf1_{i=y})
                     +\sum_j K_{ij}B_j(u_j-u_i).
$$
被动平面则换导数符号。对 $B_iD_i f(u_i)$ 分部，代入上述式子，按每条边的两个方向合并，即得 (4)。它尤其对 $f(u)=u^2/(1+u)$ 成立，密度导数在固定有限图有界，端点比值取极限即可。更直接地，使用归一化的 $\theta_i$ 时，$A_i,B_i$ 在同一处同时趋零的问题只发生在若干半径同时趋零时，单坐标分部可先固定其它半径在开区间。下段的最终边项和端点项有界，因而允许积分。

## 同时使用两端

用[两端逐点转动](../neutrality/window.md#两个方向)，对 $b_i+\theta_i(a_i-b_i)$ 分部。令 $v_i=C_i/D_i$，$g(t)=t/(1+t)$，此处 $v_i$ 无括号表示比值。每个方向的边项在提出 $K_{ij}B_jD_i/2$ 后为
$$
 \begin{aligned}
  &(g(u_j)-g(u_i))(u_j-v_i)
                 -(u_i-v_i)g'(u_i)(u_j-u_i)\\
        &\qquad=d_{t g(t)}(u_j,u_i)-v_i d_g(u_j,u_i)
              =\frac{(1+v_i)(u_j-u_i)^2}{(1+u_j)(1+u_i)^2}.
 \end{aligned}
$$
乘回系数恰为 $K_{ij}P_jQ_i(\theta_i-\theta_j)^2/2$。在两个端点，未微分权重时给 $(1-\theta_x+\theta_y)(X+Y)-2Y$，权重的导数另给
$$
               \sum_{j=x,y}\frac{X[X(1-r_j)-r_jY]}{P_j^2}.
$$
相加得到 (1) 第一行。为逐项核对分部，可以先将 $P_i$ 换成 $P_i+\eta$，再令 $\eta\downarrow0$。含 $\partial_i\theta_i$ 的项乘 $|a_i-b_i|\le P_i$，由 $A_i,B_i$ 及其一阶导数在固定图上的界支配，且 $a_i,b_i$ 在两个端点都为零。交换两块把 $v(\theta)$ 变成 $a+b-v(\phi)$，偏导反号，再用两份相同的总转动式，即得第二行。

## 同号二次荷控制两套能量

首先取 $F=1$。由[共同旋转 (4)](../neutrality/window.md#两个方向)，$E(2Y)=m$，且 $E[X^4\mid r_j]\le q r_j^2$ 对 $j=x,y$ 都成立。因而
$$
               E\left[\frac{X^2}{P_j^2}\mid r_j\right]
                  \le\min(1,\sqrt q/r_j).
$$
$r_j$ 边缘均匀，积分并交换两平面给 (2) 第一行。

对每个 $i$，令
$$
          R_i=\langle z_x^2\bar z_y\bar z_i\rangle,\qquad
          S_i=\langle z_y^2\bar z_x\bar z_i\rangle ,
$$
仍是给定半径后的矩。双角 Gram 给 $R_i B_i\ge X^2 A_i^2$ 和 $S_i A_i\ge X^2 B_i^2$。先在单位角上使用，再乘回半径，因 $r_x,r_y\le1$ 不损方向。由 $a_i=A_iD_i,\ b_i=B_i C_i$，
$$
        X^2 v_i(\theta),\ X^2 v_i(\phi)
                      \le C(R_iD_i+S_i C_i).                         \tag{5}
$$
第一项用 $\theta_i\le u_i,\ 1-\theta_i\le1/u_i$。第二项提出 $B_iD_i$ 后只需 $v_i(1+u_i)/(1+v_i)\le 2(u_i^2+v_i/u_i)$，分 $u_i\le1$ 及 $u_i\ge1$ 即得。

在 (1) 取 $F=X^2$，丢去非负端点项。对两份 (5) 用 $2\partial_i X/X$，由 Ginibre 有非负性。对 $R_iD_i$ 和 $S_iC_i$ 分别用[二荷旋转 (2)](../neutrality/window.md#两个方向)，测试 $\log(X+\eta)$，再取 $\eta\downarrow0$。每份上界至多是 $2 E[XY\log(1/X)]$，在右侧可将同号二次荷乘不丢符号的非正测试 $\log((X+\eta)/(1+\eta))$ 后舍掉。由 $0\le XY\le1$，此量至多为 $2E[XY\log(1/(XY))]\lesssim q\log(2/q)$，最后用 Jensen 及 $E XY=q/6$。此外 $E YX^2\le E YX\lesssim q$。交换两块时 $\mathcal E$ 不变，得到 (2) 第二行。Markov 即给 (3)。

若有 $E\mathcal E\mathbf1_{\mathcal E>C_0(X+Y)}=o(m)$，其中 $C_0$ 与弱场无关，就可把 (3) 与 (2) 第一行矛盾起来。这里尚未得到该项控制。
