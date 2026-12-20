# Q1　低温边界与自由格林值之间的严格间隔

沿用[固定原点](window.md)的假设和记号。以下给出绝对常数 $c>0$，使所有有限整数 $N\ge3$ 都满足
$$
       \beta\ge NG(0)-c\quad\Longrightarrow\quad m_*(\beta)>0 .        \tag{1}
$$
证明给出随实际最近邻读数变化的更强判据。所用输入为[轴向及平面场的协方差支配](../ising-ii/lorentz.md)、[两块半径的格条件](../continuity/permanent.md#对较高维度的推论)和[遍历分量高斯支配](../continuity/ergodic.md)。研究推导尚待复核。

## 一个邻点就足够

记 $z=e_1$，$u=g(z)$，$\delta=N-6\beta(1-u)$。仍将原点固定为纵轴，把它删去并加上邻点外场。$H,K$ 为此时的纵向协方差和横向二点。原图的谱在零动量以外有密度 $S$。置 $D=N-\beta\lambda S\ge0$，$\int D=\delta$，如[窗口式 (6)](window.md)。由
$$
 -\delta\le\int D(k)\cos k_1\,dk=-\beta(Lg)(z)
$$
和窗口式 (4)，有
$$
        (1+u)\delta\ \ge\
        \beta\sum_{w\sim0}(K_{zw}-H_{zw}) .                            \tag{2}
$$
各项非负。以下分别估计右端。涉及固定点条件律的运算均先在有限偶环面上做，再对有限个读数取极限。

## 至少四分量的夹角凹性

在任意有限零场铁磁图上固定两点的方向为 $a,b$，内积为 $x$。用 $F(x)$ 表示余下自旋的配分函数，含两点间可能的直接边。则
$$
                          (\log F)''(x)\le0\qquad(-1<x<1).             \tag{3}
$$
确实，固定 $a$，让 $b$ 分别沿大圆以单位速率向
$p=(a-xb)/\sqrt{1-x^2}$ 和垂直于 $a,b$ 的单位向量 $q$ 运动。两条路径的加速度都是 $-b$。令 $l_i$ 为 $b$ 端到内点 $i$ 的强度。两次对数配分二阶导之差为
$$
 (1-x^2)(\log F)''(x)
   =\operatorname{Var}\Big(\sum_i l_i p\cdot s_i\Big)
    -\operatorname{Var}\Big(\sum_i l_i q\cdot s_i\Big).
$$
直接边的二阶项相消。全部内场在 $a,b$ 张成的平面中，正交补至少二维。由[平面场逐对支配 (6)](../ising-ii/lorentz.md)，右端非正，这里用到 $l_i\ge0$。

于是任意两点内积的密度是 $F(x)d\omega_N(x)$ 归一化，$d\omega_N$ 为球面的一个坐标边缘。其均值为 $u\in(0,1)$ 时，取唯一 $s>0$ 使得
$$
 \Phi_N(s)=\int e^{sx}d\omega_N(x),\qquad f_N(s)=(\log\Phi_N)'(s)=u .
$$
存在唯一性来自正方差及 $s\to\infty$ 时的北极集中。与同均值的 $e^{sx}d\omega_N(x)/\Phi_N(s)$ 比较，原密度与后者之比对数凹，故原律方差不超过 $f_N'(s)$。具体而言，若两律不同，则密度差正集为区间，两侧均须有负集，否则零阶或一阶矩不可能相同。以区间两端为根的首一二次式与密度差相乘非正。积分消去常数和一次项，即得方差上界。

应用到 $(0,z)$。固定原点后 $X_z$ 就有此内积律，且 $(N-1)K_{zz}=1-u^2-H_{zz}$。因此
$$
 K_{zz}-H_{zz}\ge u/s-f_N'(s)
        =u\,(f_N(s)-f_{N+2}(s))\ge \frac{u^2(1-u^2)}{N+2}.             \tag{4}
$$
给出最后两步。由[单自旋级数](../ising-ii/annulus/transverse.md)，
$$
 f_n(s)=\frac{s}{n+s f_{n+2}(s)},\qquad
 f_n'(s)=1-f_n(s)^2-(n-1)f_n(s)/s .
$$
所以 $s(f_n-f_{n+2})=1-s f_n'/f_n<1$，且左端非负，因为 $f_n(s)/s$ 不增。相邻两项作差给
$$
 f_N-f_{N+2}
  =\frac{f_N f_{N+2}}s[2-s(f_{N+2}-f_{N+4})]
  \ge\frac{f_N f_{N+2}}s .
$$
又 $f_{N+2}/f_N\ge N/(N+2)$，由递推式及 $f_{N+4}\le f_{N+2}$ 得到。$1-u^2=Nu/s-u(u-f_{N+2})\le Nu/s$。合并即得 (4)，无须使用大 $N$ 渐近。

由 (2) 只保留 $w=z$ 得到
$$
                 \boxed{\quad \delta\ge \frac{\beta u^2(1-u)}{N+2}
                              \qquad (N\ge4).\quad}                 \tag{5}
$$

## 三分量直接估计整个星形

在删去原点的图上，给六邻点强度为 $t\beta$ 的纵场。记核为 $K(t)$。由全局旋转 $m_z(t)=t\beta\sum_{w\sim0}K_{zw}(t)$，对 $t$ 求导并在一处取值，得
$$
 \beta\sum_{w\sim0}(K_{zw}-H_{zw})=-\beta\sum_{w\sim0} K_{zw}'(1)
 \ge -\beta^2\partial_{h_z}K_{zz}
 =\frac{\beta^2}2\operatorname{Cov}(X_z^2,X_z).
$$
每一项横向二点对任一轴向非负场的偏导非正，见[删点式的三、四分量证明](walk.md)。末步用剩余两轴的旋转对称性。

令 $r_i=|X_i|$，$U(r)=\mathbb E(X_z\mid r)$。第一块为带非负场的符号 Ising。固定其余半径，$U(r)=r_z M_z(r)$，其中 $M_z$ 是符号均值，随全部半径不减且至少 $\tanh(\beta r_z)$。因此若 $r_z$ 从 $[0,1/4]$ 增加到 $[3/4,1]$，$U$ 至少增加 $\tfrac12\tanh(\beta/4)$。给定其余半径，$r_z$ 的条件密度至少 $e^{-12\beta}$，因为即使固定其余自旋，单点指数绝对值也至多 $6\beta$，先验 $r_z$ 均匀。因此
$$
 \operatorname{Cov}(X_z^2,X_z)
 =\operatorname{Cov}(r_z^2,U(r))\ge
               e^{-24\beta}\tanh(\beta/4)/64 .
$$
具体地，给定其它半径后用两个独立样本写协方差，保留前述两区间的交叉事件，平方读数之差至少 $1/2$。全协方差中的条件均值项非负，因为半径的格条件使两个递增函数的条件均值也递增，剩余半径正关联。由 (2) 及 $1+u\le2$，
$$
              \delta\ge\beta^2 e^{-24\beta}\tanh(\beta/4)/256
                           \qquad (N=3).                            \tag{6}
$$
这一步没有把 (3) 用到只有一个未受场方向的情形。

## 一个统一常数

写 $G_0=G(0)$。由严格 Jensen，$G_0>1/6$。只需处理 $N/6\le\beta\le NG_0$。在 $N\ge4$ 时，
$$
 f_N(\beta)\le u\le f_N(6\beta).
$$
下界可把直连键先去掉，余图固定两个方向后的配分随内积不减（[镜面折叠](../os/vector/angle.md)），故在单边律上按递增函数倾斜只能增加均值。上界给定原点以外的自旋并用总场长度至多 $6\beta$。于是由 $f_{N+2}\le1$，
$u\ge\beta/(N+\beta)\ge1/7$。由单自旋方差为正，$v=f_N(6\beta)$ 满足 $v/(1-v^2)\le6\beta/(N-1)\le8G_0$。令 $q\in(0,1)$ 解 $q/(1-q^2)=8G_0$，则 $u\le q$。由 (5)、(6) 可取
$$
 d=\min\left\{\frac{1-q}{9\cdot49},\
                 \frac{e^{-72G_0}\tanh(1/8)}{1024}\right\}>0,
 \qquad c=\min\{d/24,\ G_0-1/6\}.
$$
在所需区间 $\delta\ge d$。若 $NG_0-c\le\beta\le NG_0$，由[窗口式 (6)](window.md) 有 $\beta m^2\ge d/12-c>0$。若 $\beta>NG_0$，直接用 $\delta\ge0$ 即可。由此得到 (1)。

实际使用时 (5) 比统一的 $c$ 强。这里只限制无序点能到达的最右位置，未推出此前的有序点能连到这条半直线。
