# 线磁场的绝对四阶亏损和跨窗作用

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，零场，[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。假设 W 和宽二荷纪录
$$
       b_l\lesssim b_R(R/l)^\rho\quad (1\le l\le R),\qquad 1<\rho<2.
$$
[确定穿越路径上的弱场](../../os/vector/path.md)对 XY 和 Ising 以三点直径给逐点响应下界。[逐点相对响应](../../xy-cft/channel/filament.md)还允许在 XY 中有正交实背景。本页在一般分量里用四点的圈界，不需同色乘积的正关联。在 $\rho<3/2$ 时可以控制整根线的对数配分，即使按所用单位它的方差发散。

## 窗的量词

写 $X_i^a=\sqrt2 s_i^a$，$G_{\rm lat}(i,j)=\mathbb E X_i^1 X_j^1$ 和 $g_R=G_{\rm lat}(0,R e_1)$。令 $u$ 是格点上的非负权，支于固定倍数盒 $Q_{A R}$，满足
$$
        \|u\|_1\le A,\qquad
        u(Q_l(x))\le A(l/R)^s\quad(1\le l\le R),\qquad 0<s\le3 .
                                                                        \tag{1}
$$
写 $X_u=g_R^{-1/2}\sum_i u_i X_i^1$，体窗 $b$ 指 (1) 中 $s=3$。常数 $A$ 可另改为固定倍数。所有结论的误差对这些**预先给定**的窗一致。例如任选一条从一张格面到相距 $R$ 的平行面的最近邻路径，可以在每层只取一个所到的点给 $1/R$ 的权，此时用 $s=1$。若选择使用了同一份样本中的随机资料，以下结论只适用于把选择结果代入一张独立原图。

* 若 $s>\rho/2$，在任一固定实剂量 $t$ 下，
  $$
     \left|
         \frac{\mathbb E X_b e^{t X_u}}{\mathbb E e^{t X_u}}
                    -t\mathbb E X_b X_u
     \right|=o(1).                                                     \tag{2}
  $$
  对 $t$ 的固定紧集一致。更一般地，$\lambda$ 在任一复紧集时
  $$
     \frac{\mathbb E e^{t X_u+\lambda X_b}}{\mathbb E e^{t X_u}}
          =\exp\left(t\lambda\,\mathbb E X_b X_u+
                           \tfrac12\lambda^2\mathbb E X_b^2\right)+o(1).
                                                                        \tag{3}
  $$
  可同时读取任意固定多个同轴体窗。
* 若 $s>2\rho/3$，有绝对量
  $$
       \boxed{\qquad
         d(u)=(\mathbb E X_u^2)^2-\tfrac13\mathbb E X_u^4=o(1).
               \qquad}                                                 \tag{4}
  $$
  给每个格点任取复色向量 $w_i$，$|w_i|\le u_i$，令 $Z=g_R^{-1/2}\sum_i w_i\cdot\mathbf X_i$。则
  $$
        \boxed{\quad \log\mathbb E e^Z=\tfrac12\mathbb E Z^2+o(1).\quad} \tag{5}
  $$
  对数从零作径向延拓，二次项用双线性配对。误差在任意固定的窗系数组合的复紧集上一致，并可对这些系数取任意固定阶导数。未要求 $\mathbb E X_u^2$ 有界。例如 $s=1$，每层沿一条直线取一点，方差由对角项即至少为 $c/(R g_R)$，在[红外振幅消失](../summable/vanish.md)时发散。

## 四个位置的绝对值

[普通轴值的增长](../twoplane/regular.md#结论)给 $X_R\asymp R^3g_R$，并有
$$
         G_{\rm lat}(i,j)/g_R\lesssim
                          ((1+|i-j|)/R)^{-\rho}
$$
在上述紧区成立。若 $\rho\le3/2$，在该文中取更大的 $3/2<\theta<3$ 定义 $B(l)$，由 $B(l)\lesssim b_R(R/l)^\rho$ 及 $b_R/g_R\lesssim B(l)/g_l$ 仍得原来的指数。

任意四色的截断四点除以 $g_R^2$，在分离点紧集上一致趋零，见[分离位置的式 (17)](../continuation/ising/other.md#不要求牛顿近似时的转化)，其中盒窗亏损按 W 趋零。在全部位置，该文的式 (2) 按绝对值给出上界
$$
 C\sum_{\mathcal C}\prod_{ij\in\mathcal C}
                         \left(\frac{1+|x_i-x_j|}R\right)^{-\rho/2},
                                                                        \tag{6}
$$
$\mathcal C$ 取四个标号上的简单四圈。正性只用在同号两腿的矩阵上，位置可重合。若一枚腿为体窗，其余三枚满足 $s>\rho/2$，则 (6) 在四份权的乘积下有某个 $1+\epsilon$ 次矩一致界。事实上把边指数加大到 $a$，$\rho/2<a<\min(s,3/2)$。先对体窗积分，用两枚相邻边的平方平均，因 $2a<3$ 一致有界。余下链逐端积分，用 $a<s$ 即可。其它任一枚体窗也可按较小的 $s$ 使用。

四枚腿都满足 $s>2\rho/3$ 时，取 $\rho/2<a<3s/4$。四边积写作四棵删去一边的树积的几何平均，树上每条边的指数改为 $4a/3$。每棵树逐叶积分都有界。两种情形下碰撞近区的总权都一致趋零，再用 Hölder 即得该区截断核的绝对积分也一致趋零。因此混合四阶累积量趋零，第二种还给 (4)。

## 发散的方差只留在一个对角块

在 $s>\rho/2$ 时，$\mathbb E X_u X_b$ 一致有界，因为体窗的二点行和有界。对[两根非负磁窗的行列式](compact.md#过渡矩阵)用 $X_u,X_b$ 的次序，记对应的两个对角块为 $D,E$，过渡块 $J$。以下先在每张有限周期图上取实稳定逼近，再送体积及格距。迹等式中的数指逼近极限，范数上界按相应上极限。这里 $D$ 不用一致二范数界。有
$$
  \operatorname{tr}J^\top J=\mathbb E X_u X_b,\qquad
  \operatorname{tr} E^4=o(1),\qquad
  \|J D\|_{\rm F}^2
         =-\tfrac16\operatorname{cum}(X_u,X_u,X_u,X_b)=o(1) .
$$
最后一式直接在对数行列式中写三枚第一窗和一枚体窗的循环词。两枚各自重复时，
$$
 -\operatorname{cum}(X_u,X_u,X_b,X_b)
          =4\operatorname{tr}(D J^\top E J)
                              +2\operatorname{tr}(J^\top J)^2=o(1).
$$
第一项的模至多 $4\|J D\|_{\rm F}\|E J\|_{\rm F}=o(1)$，所以 $\|J\|_{S_4}^4=o(1)$。

写 $R_D=(I+\mathrm i t D)^{-1}, R_E=(I+\mathrm i\lambda E)^{-1}$。$t$ 实时前者为收缩，后者在复紧集上一致趋于单位阵。故 $H=R_D J^\top R_E J$ 满足
$$
        \|H\|_{\rm F}=o(1),\qquad
             \operatorname{tr}H=\mathbb E X_u X_b+o(1).
$$
迹式撤去 $R_D$ 时用 $\|J(R_D-I)\|_{\rm F}\le |t|\|JD\|_{\rm F}$。按[两份单窗之外的因子](compact.md#有限秩只付一次)，两窗母函数除以两个单窗母函数的商即 $\det(I+t\lambda H)$ 的逼近极限，于是该商的对数为 $t\lambda\mathbb E X_u X_b+o(1)$。体窗因子由自身的四阶亏损趋零给高斯值。即得 (3) 及其导数 (2)。多个体窗先用非负实组合，并在固定的复多圆盘上按各实部取模放大到单个非负体窗。由 (3) 这给一致界，再用解析唯一性即可。此论证没有对发散方差的 $X_u$ 作统一次高斯紧性假设。

在 $s>2\rho/3$ 时，(5) 直接用[有号大场的累积量估计 (1)](../continuation/response/ising.md#单层与实场)的行列式证明。取未归一的 $X_u$，任意 $k\ge4$，展开在零点的系数绝对值至多 $(C d(u)^{1/4})^k$。确实把沿主窗的实轴和虚轴磁源一并极化，所用的四阶 Schatten 范数只由 $\operatorname{tr}D^4=d(u)/2$ 决定，没有二次迹因子。或者先把 $u$ 按磁方差归一，恢复单位后恰得此绝对估计。有限倍复参数都可由几何级数求和。在零点的对数级数取指数后与原母函数相同，故所用复圆盘上无零。最后用 Cauchy 即可取导数。

## 主窗桥沿线换场

设 $b,u\ge0$ 且支撑与总权使 $W=\mathbb E X_b X_u\ge c>0$。仍只需 $s>\rho/2$。以 $d\mu$ 表一条 $b\to u$ 普通桥的概率，两端都按上述单位，$R_t$ 是扣除实际时间后以 $t X_u$ 加场的配分比除以原图的相同配分比。则
$$
       \int(\sqrt{R_t}-1)^2\,d\mu=o(1),
                    \qquad \int|R_t-1|\,d\mu=o(1).
$$
事实上[两场亲和度 (4)](../arrival/linear.md#一根弱腿的两场亲和度)以 $u$ 为实场窗，$b$ 为另一端，给出 $\int\sqrt{R_t}\,d\mu\ge\int R_t\,d\mu=\mathbb E_t X_b/(tW)$。右端趋一也可由同文单腿交错和 $\operatorname{cum}(X_b,X_u,X_u,X_u)=o(1)$ 直接读出，误差在实紧集包括零一致。Cauchy 给第二式。这些是预定线窗的相对换场，不包括把这条桥所经点抽成一根线再代入它自己的 $R_t$。
