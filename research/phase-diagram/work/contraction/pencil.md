# 两端实场的相对角根与同一端的横向二点

研究推导，待复核。有限零场铁磁球面图，固定 $N\ge2$。给两张非负实表 $a,b$，可以有共同支撑。置 $X,Y$ 为两根坐标，用 $X_a=\sum_i a_i X_i$ 等记号，
$$
    F(c)=\left\langle\exp\big[X_a+c X_b+\sqrt{1-c^2}\,Y_b\big]\right\rangle_0,
               \qquad -1\le c\le1 .
$$
记 $\langle\cdot\rangle_c$ 为相应归一律。$N\ge3$ 时另留一根空轴 $Z$，写
$$
    T_c(u,v)=\langle Z_u Z_v\rangle_c,\qquad
        K=\partial_c\log F(1)=T_1(a,b) .
$$
在 $N=2$ 时只在同向点使用 $K=\langle Y_aY_b\rangle_1$。所有结论同样允许固定的实背景场，只要其垂直于所用的两根轴，使用 $T_c$ 时还需垂直于空轴。零场期望相应换成原背景期望。

## 结论

写 $F$ 的相对角余弦根为 $-\cosh\omega_j$，$0<\omega_1\le\omega_2\le\cdots$，按重数计。若根数有限，余项置 $+\infty$。记
$$
           \lambda_j=(1+\cosh\omega_j)^{-1},\qquad
                  d_j(c)=1-(1-c)\lambda_j .
$$
则 $F(c)/F(1)=\prod_j d_j(c)$，$K=\sum_j\lambda_j$。改变两端强度为 $t a,s b$，$t,s>0$，则
$$
  \boxed{\quad |\omega_j(t a,s b)-\omega_j(a,b)|
                  \le |\log t|+|\log s| .\quad}                    \tag{1}
$$
这里有限根与有限根对应，无穷项仍为无穷。这把[相位二阶型 (2)](../pressure/phase.md#结论)中两组独立变化的比较落实到每个根，不要求角根简单。

特别地，在 $N\ge3$，**对场表自身作加权**，有
$$
   \boxed{\begin{aligned}
      T_c(a,b)&=\sum_j\frac{\lambda_j}{d_j(c)},\\
      -\partial_c T_c(a,a)
           &\ge \sum_j
           \frac{\lambda_j(1-\lambda_j-\sqrt{1-2\lambda_j})}{d_j(c)^2}
             \ge\frac12\sum_j\frac{\lambda_j^3}{d_j(c)^2}.
   \end{aligned}}                                                    \tag{2}
$$
$T_c(b,b)$ 同样成立。事实上 $T_c(a,a),T_c(a,b),T_c(b,b)$ 在 $-1<c<\infty$ 都是完全单调函数。对 $c>1$ 只在背景为零时断言这个结论，解析延拓的说明见末节。

在 $N\ge2$ 上另有
$$
   \boxed{\quad
     |\langle X_a\rangle_1-\langle X_a\rangle_c|
           \le (1-c)\sum_j
                \frac{\lambda_j\sqrt{1-2\lambda_j}}{d_j(c)}
           \le(1-c)K\qquad(0\le c\le1).
      \quad}                                                        \tag{3}
$$
第一步适用整个 $[-1,1]$。对指向第二端方向的 $b$ 磁化也成立。(2) 不是任意两个测试窗的逐点断言，也未给出同一端的横向二点随**另一端强度**的单调性。

## 三个变量

用[两种荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。令 $\zeta=X+\mathrm i Y$，把两端各自的正负荷系数乘相应的场表除以二。记四个倍率的配分为 $\mathcal Z(p_a,p_b;q_a,q_b)$。在每个逼近中可写
$$
     P(x,y,z)=y^{m_a}z^{m_b}
                  \mathcal Z(x,z;1/y,1/z) ,
$$
其中 $m_a,m_b$ 取不小于各组负荷次数的整数。$P$ 是有非负系数的实齐次稳定多项式。确实，正荷变量在上半平面，负荷变量在下半平面，乘相反的四分之一周复相位即进右半平面，正负总次数相等使配分不变。允许重复腿和零表项，理由同[场腿反演](../pressure/phase.md#两类荷源)。逼近物可取在同时交换正负两表下不变，因原相互作用与实背景均在 $Y$ 反号下不变。带背景时也可先将平面外实坐标固定代入相应的多项式逼近，见所引定理的实特化。若特化后某些逼近恒为零则略去。

由[三元对称矩阵束](../../../ising-to-o-n/work/dimer-hit/cubic/pencil-cumulant.md#三元矩阵束)，有实对称半正定矩阵 $A,C,B$，$A+C+B=I$，使
$$
           P(x,y,z)/P(1,1,1)=\det(x A+y C+z B).
$$
确实在全一方向正定归一化，往任一坐标非负方向增加均不遇零，故各矩阵半正定。

固定 $b$，先只把 $a$ 改为 $t a$。给第一组正负荷再乘 $w,w^{-1}$，第二组倍率不变。由总荷平衡，
$$
  \mathcal Z(tw,1;t/w,1)
     =w^{-m_a}t^{-m_b}P(t^2 w,w,t).
$$
于是将这一式除以 $w=1$ 的值，得到
$$
       w^{-m_a}\frac{\det(w D_t+B)}{\det(D_t+B)},
                     \qquad D_t=tA+t^{-1}C .                       \tag{4}
$$
这份 Laurent 多项式在 $w\leftrightarrow1/w$ 下不变。令 $c=(w+w^{-1})/2$，即为相应的角配分比。

## 广义本征值和逐根迁移

记 $\gamma$ 为 $D_t$ 相对于 $B$ 的广义本征值，允许 $0,+\infty$，即取
$(D_t+B)^{-1/2}D_t(D_t+B)^{-1/2}$ 的本征值 $u$ 后作 $\gamma=u/(1-u)$。因 $D_t+B$ 正定，这些值按序可用 Rayleigh 商 $v^{\mathsf T}D_t v/(v^{\mathsf T}Bv)$ 的极小极大原理读取，零分母的非零向量取无穷。有限正值给 (4) 的非零有限根 $w=-1/\gamma$。由倒数对称，依次配成 $e^{\omega},e^{-\omega}$，$\omega\ge0$。若有 $w=-1$ 的根，其重数为偶数，因为 $c+1=(w+1)^2/(2w)$。因而取大的一半得到的每个 $\omega$，恰给一个 $c=-\cosh\omega$ 的根。

从 $t$ 改到 $t'$，令 $l=|\log(t'/t)|$，有
$$
                e^{-l}D_t\preceq D_{t'}\preceq e^l D_t .
$$
故每个有限正 $\gamma$ 的对数变化不超过 $l$，零与无穷的重数不变。先对按序排列的 $\gamma$ 应用此式，然后取大的一半。交换两组再做一次即为逼近物的 (1)。

真实 $F(c)$ 整，因为在 $w\in\mathbb C^*$ 解析且有倒数对称，在两支点也能按 $c$ 展开。其增速至多 $\exp(C\sqrt{1+|c|})$，因为可取模较大的 $w$，再将两组正荷倍率同乘 $w^{-1/2}$、负荷同乘 $w^{1/2}$。所取根满足 $1\le|w|\le 2|c|+1$，所以所有指数系数只需 $O(\sqrt{1+|c|})$。因而零点乘积无额外指数项。逼近物在 $c$ 的复紧集上一致收敛，有限根比较由围道计数和连续性传到真值，实角配分严格正排除 $c=-1$。每个有限根的比较可从原强度或改后强度出发，故不会只在一侧有额外的有限根。这说明 (1) 和乘积公式。

## 同一端的反应

为便于区分，令 $\dot{\phantom v}$ 表示对第一组强度的对数求导，仍用 $F$ 记当前配分。置 $\tau(c)=\partial_c\log F(c)$。由 (1)
$$
             |\dot\lambda_j|\le\lambda_j\sqrt{1-2\lambda_j}
                                                                    \tag{5}
$$
在几乎处处的强度成立。只在有限正的场强区间求导，$\lambda_j$ 的和可由一个定点的和乘固定常数支配，$d_j(c)$ 在 $c$ 的紧区间 $(-1,\infty)$ 内一致离零。因此可以在此求和及对 $c$ 逐项微分，关于 $t$ 的不等式用连续性回到每个强度。特别地
$$
     \dot{\log F(c)}-\dot{\log F(1)}
             =-(1-c)\sum_j \dot\lambda_j/d_j(c)
$$
给出 (3)。第二步用 $\sqrt{1-2\lambda}\le1-\lambda$。在 $c=-1$ 由当前强度下最小的 $\omega$ 严格正可取极限。

空轴上的共同旋转给
$$
     T_c(a,b)=\tau(c),\qquad
          T_c(a,a)=\dot{\log F(c)}-c\tau(c).
$$
后一式由 $\langle X_a\rangle_c=T_c(a,a)+c T_c(a,b)$。第一式由第二端在平面内改变方向，并以两次空轴旋转分别表示 $X_b,Y_b$ 的均值。故
$$
       -\partial_c T_c(a,a)=
               \sum_j \frac{\lambda_j(1-\lambda_j)-\dot\lambda_j}
                              {d_j(c)^2}.
$$
由 (5) 得 (2)，最后一步用
$1-\lambda-\sqrt{1-2\lambda}=\lambda^2/(1-\lambda+\sqrt{1-2\lambda})$。公式还给出所有正阶导数的交替符号。对 $-1\le c\le1$，空轴本身的两点非负，给定该轴绝对值和其余坐标后即为无场 Ising 符号图。对背景为零而 $c>1$，给定点源向量的双线性内积非负，按球面实配对展开，每条开路均给两枚源向量的内积，空轴两腿彼此相连，故分子分母非负且分母严格正。相应 Ward 公式也按解析延拓成立。这就证明所述完全单调性。
