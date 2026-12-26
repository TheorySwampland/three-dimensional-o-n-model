# 正根前缀后按一访取点的两份磁响应

**研究推导，待复核。** 在[五分量起的一访等号](trianglepair.md)后，不需限制在未动侧。按主桥余路或末图新增桥的一访强度取格点，在所取位置上，单独接到活动点的桥不留下[额外双线性项](sourced.md)。末图的一行磁响应在条件二阶均值下集中。其振幅仍可依赖前缀及格点。

## 记号与结论

三维零场最近邻单位球面，任意固定有限整数 $N\ge5$。在偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 宽二荷纪录的磁链共同子列。用[单格点的两套单位](polar.md#比较对象)，即 $w\to F$ 主桥停下，活动点 $i$，图 $q$，$h=V_q(i,F)$，$L(b)=V_q(i,b)/h$，余路读完的图为 $p$，终点为 $I$，$\chi_b=b_I/F_I$。取 $G(F,F)=1$，$w\le cF$，$F$ 在定标紧区邻域严格正，$d=(V_q(F,F)-1)_+\ge\delta>0$。按
$$
  U_x=B_x(F,F)+C_x(F,F)+m_x(F),\qquad
  A_x=V_q(x,F)+V_q(i,x)/h
$$
分别给时间、磁响应取单位。按 $U_x/m_R$ 计 $x$ 并截断其紧区总量。下式在该测度的联合聚点上读出。置
$$
  K=\lim\frac{V_q(i,x)}{h A_x},\qquad
  R(b)=\lim\frac{V_q(x,b)}{A_x},\qquad
  W_b=V_p(x,b)/A_x,\qquad
  l(b)=p_b(\xi)/p_F(\xi),\qquad \xi=\lim x/R .
$$
时间三项除以 $U_x$ 后写 $B,C,m$，单写 $C,m$ 表示它们在 $F$ 上的值。固定有限组 $[0,F]$ 内光滑窗及其线性组合，允许可数批同时取限。则有一个数 $\Lambda$，使
$$
 \boxed{\begin{aligned}
     & C>0,\qquad \Gamma=0,\qquad
         \Lambda=1-(1+d)K,\qquad  K C\le 2m\Lambda,\\
     & \Lambda\ge\frac{C}{C+2(1+d)m}>0,\\
     & R(b)=\Lambda l(b)+d K L(b),\qquad
       \mathbb E_\omega |W_b-\Lambda l(b)|^2\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
末行是沿收敛实现的条件读数，可等价地把各条件二阶误差纳入联合聚点。这里 $x$ 按**给定报告后的强度**加权，再在这份报告上独立读完余路。没有把 $\mathbb E_\omega$ 换成已知余路实际在 $x$ 切过一刀的条件律。$\Gamma$ 是[直接桥的余量 (1)](sourced.md#双线性余量)，故在 $K>0$ 处直接 $i\to x$ 单桥的末图磁配分条件均值也恢复共同的高斯因子，按该文 (5) 即得。

## 联合的实稳定式

按[两类的等号](interior.md#一访等号)、[两端方向 (3)](predecessor.md#终点方向)及[一访和终端分离](../returnpath/point.md#结论)，
$$
   C(b,b)=C l(b)^2,\qquad m(b)=m l(b),\qquad
           B(b,b)=C l(b)^2+2d L(b)m l(b).
$$
$C>0$ 由[一访绝对连续性 (1)](trianglepair.md#结论)和归一化。记 $u=L(a),v=L(b),p_0=l(b)$，沿用[一阶插入](polar.md#一阶插入)的 $\lambda(b)$ 和 $J(a,b)=\lim\mathbb E_\omega\chi_a W_b$，以及 $\Gamma=L\otimes\lambda-J$。

在 $x$ 的正荷源位施联合一阶、二阶算子
$1+(c/A_x)\partial-(t/U_x)\partial^2$，$c\in\mathbb R,t\ge0$。由[联合算子](polar.md#一阶和二阶同时使用)及[格点标记 (4)](../returnpath/point.md#格点系数极限)，纯虚旋转、移去公共指数后，配分和两种活动腿分别给
$$
 \begin{aligned}
       A_0&=1-t C p_0^2,\\
       Y_+&=v A_0-c J(b,b),\\
       Y_-&=u(A_0-c\lambda(b))+cK+2t m p_0,\\
       Z&= A_0-c R(b)-2dt v m p_0-d u Y_+ .
 \end{aligned}                                                      \tag{2}
$$
这里 $c$ 一次项与 $u$ 无关的分解只需把 $t$ 取零作一次正号 Rayleigh，和[未动侧的联合算子](../largefield/exterior.md#末图密度有正底时的联合算子)相同。式 (2) 的活动腿函数各自实稳定或零，因为它们来自固定源微分，极限中去掉的指数无零点。

对 $Z,Y_-$ 在 $a$ 的 $F$ 方向用 Rayleigh，
$$
    (A_0-c\lambda(b))(A_0-c R(b)-2dt v m p_0)
             +d(v A_0-c J(b,b))(cK+2t m p_0)\ge0 .
$$
若 $m>0$，取 $p_0\ne0$、$t=1/(C p_0^2)$，关于 $c$ 的常数项为零，故一次项也为零，得到 $v\lambda(b)=J(b,b)$，即 $\Gamma=0$，因 $\Gamma$ 对称。

## 两个方向及振幅

不论 $m$ 是否为零，在 $Y_-$ 取 $a=uF$，先看关于 $u$ 的最高次，得
$$
                    1-c\lambda(b)-t C l(b)^2
$$
实稳定。固定 $c,t>0$，把 $b$ 换成 $b_0+z F$，其中 $b_0$ 为 $l$ 的核中任意实窗组合。所得关于 $z$ 的二次式判别式非负。若 $\lambda(b_0)\ne0$，可以任意移动常数项，矛盾。故 $\lambda=\Lambda l$。

再取 $a=uF,b=vF$。由 $Y_-$ 的两变量 Rayleigh 比较，
$$
                2tm+c^2K\Lambda+2ctK C v+2t^2m C v^2\ge0
                                \quad(v,c\in\mathbb R,\ t>0).
$$
若 $m=0$，立即得 $K=0$，也有 $\Gamma=0$，用[直接桥表示 (1)](sourced.md#双线性余量)在 $K=0$ 的结论。若 $m>0$，取 $v$ 的判别式，再令 $|c|\to\infty$，得 $K C\le 2m\Lambda$。

现在[一阶判别式](sourced.md#用直接桥分开两列磁源)右侧为零，故 $R(b)=dK L(b)+\Lambda l(b)$。在 $F$ 上用 $R(F)+K=1$ 即得 (1) 首两行。最后若 $F\le b\le 2F$，则 $J(F,b)=\Lambda l(b)$，$J(b,b)=L(b)\Lambda l(b)$。由[条件平方界 (2)](sourced.md#双线性余量)，
$$
    \limsup\mathbb E_\omega[\chi_b(W_b-\Lambda l(b))^2]\le0 .
$$
因 $\chi_b\ge1$，得条件二次收敛。用 $F$ 和 $F+b$ 相减，再按线性延拓到任意所说的窗。
