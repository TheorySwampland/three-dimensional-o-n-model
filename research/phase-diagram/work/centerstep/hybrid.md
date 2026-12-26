# 大位移的事件在删去整块后仍可读出

**研究推导，待复核。** 沿用[测地平方配对](../oneaxis/geodesic.md)的两份图 $\mu_0,\mu_1$，取 $y=T(x)$，$r_i$ 是单点夹角，$d_i=(y_i-x_i)/2$。取任意一块 $B$，两份图在接触 $B$ 的边上完全相同，且两端权不读 $B$。块可不连通。记 $\partial B$ 为跨块的无向边，$b=|B|$。本页给出在运输的一端删去全部 $B$ 后，何时能排除块内任一大位移。

## 交换一块后的真实条件熵

作两份混合构形
$$
                  F=(x_{B^c},y_B),\qquad G=(y_{B^c},x_B).
$$
令 $U$ 为原配对的归一微分。则
$$
 \boxed{\quad
 D(\mathcal L(F)\Vert\mu_0)+D(\mathcal L(G)\Vert\mu_1)
   +\mathbb E\log
       \frac{\det U_{BB}\det U_{B^c B^c}}{\det U}
        =4\beta\sum_{ij\in\partial B}\mathbb E d_i\cdot d_j .
      \quad}                                                        \tag{1}
$$
三项均非负。与[端权交换](sphere.md#切换任意一部分坐标)不同，这里两份构形仍各放回自己的图，保留两个相对熵。按同一单射证明和面积公式，两项相对熵相加时对数密度给右侧，对数雅可比给第三项，因而是等式。

首项恰为给定 $x_{B^c}$ 后的平均条件相对熵。记此条件下两份块内边缘为
$$
        p_B=\mathcal L(x_B\mid x_{B^c}),\qquad
        q_B=\mathcal L(y_B\mid x_{B^c}).
$$
前者是普通 Gibbs 核，后者一般不是。给定这份外部时，$(x_B,y_B)$ 是 $p_B,q_B$ 的测地平方最优配对。确实，原最优势 $\phi$ 在固定 $x_{B^c}$ 后给出块内的成本支撑不等式，只需对原配对的每一对固定该对的 $y_{B^c}$，再任意改变 $x_B$ 即可。故它和块内成本变换在条件配对上取等号。

## 外部标记

对 $0<\epsilon\le1$ 存在一份只读 $x_{B^c}$ 的事件 $E_B^0(\epsilon)$ 和一份只读 $y_{B^c}$ 的事件 $E_B^1(\epsilon)$，使
$$
 \begin{split}
 \left\{\max_{i\in B}r_i\ge\epsilon\right\}
              &\subset E_B^0(\epsilon)\cap E_B^1(\epsilon),\\
 \sum_{\ell=0,1}\mathbb P(E_B^\ell(\epsilon))
    &\le \exp[C b\log(Cb/\epsilon)]
                        \sum_{ij\in\partial B}\mathbb E d_i\cdot d_j .
 \end{split}                                                        \tag{2}
$$
所有概率都按原配对抽。可取 $E_B^0$ 为固定块外后，允许任意改变 $x_B$，仍有某个输入使位移总长度 $(\sum_{i\in B}r_i^2)^{1/2}\ge\epsilon$ 的事件。另一份同理。成本势光滑，故取紧集上的最大值得可测事件。

以下说明 $E_B^0$ 一旦发生，$D(q_B\Vert p_B)$ 就有只依赖 $b,\epsilon$ 的正下界。势在块内的 Hessian 从上受单位矩阵控制，因为球面平方成本的两种纯二阶系数为 $1,r\cot r\le1$。在某个 $z=x_B$ 有 $|\nabla_B\phi(z)|\ge\epsilon$，记单位梯度方向为 $e$。在该点切空间中取以 $-\epsilon e/4$ 为心、半径 $\epsilon/16$ 的球。其上任一向量 $v$ 产生的单位速测地线，出发时势的导数至多 $-3\epsilon/5$，行进 $|v|\le5\epsilon/16$ 后导数仍至多 $-\epsilon/4$。故该球的指数像上整块位移长度至少 $\epsilon/4$。指数像对球面乘积的均匀概率至少为 $(c\epsilon/\sqrt b)^{(N-1)b}$，可在切空间的球内放乘积小立方体，再用球面体积公式。$p_B$ 对此均匀概率的密度下界为 $e^{-C b}$，因为接触本块的边数至多 $6b$。由此
$$
    W_2^2(p_B,q_B)=\mathbb E\big[\sum_{i\in B}r_i^2\mid x_{B^c}\big]
                 \ge \exp[-C b\log(Cb/\epsilon)] .
$$
这里 $W_2$ 用乘积测地距离。反向用最大相等耦合及 Pinsker，
$W_2^2(p_B,q_B)\le\pi^2 b\sqrt{D(q_B\Vert p_B)/2}$。合并后再按 (1) 取期望即得 (2)。

## 可变的删块位置

令 $A_i=\{r_i\ge\epsilon\}$，$H$ 表示二元事件的 Shannon 熵。对任意 $i\in B$，
$$
 H(A_i\mid x_{B^c})+H(A_i\mid y_{B^c})
    \le \exp[C b\log(Cb/\epsilon)]
                        \sum_{jl\in\partial B}\mathbb E d_j\cdot d_l .
                                                                    \tag{3}
$$
事实上不发生各自外部标记时条件熵为零，发生时至多为 $\log2$。即使 $B$ 中另有任意预定的几个远点，仍只读被删块的边界代价。

例如取一族固定形状的平移块 $B_i\ni i$，$b$ 固定，在它们及其邻域上 $X=\sum_j\mathbb E r_j^2$。设其中一批点满足 $\sup_i p_i\to0$，这里 $p_i=\mathbb P(A_i)$，但 $\sum_i p_i\ge c_\epsilon X$。则对这批点，把 (3) 相加并用边界重数有界，给出
$$
    \frac{\sum_i[H(A_i\mid x_{B_i^c})+H(A_i\mid y_{B_i^c})]}
         {\sum_i H(A_i)}
       \le \frac{C_{\epsilon,b}}{\log(1/\sup_i p_i)}
                   \longrightarrow0 .
$$
因此若位移的二次量由空间上广泛分布的稀有大事件承担，这些事件的信息从任一张图删去固定大小的一块后仍各自保留近乎全部。这里是单个事件的熵之和，不假定不同位置独立。该结论没有控制全部事件的联合熵，也未证明[定心所需的位移尾](../oneaxis/interior.md)消失。
