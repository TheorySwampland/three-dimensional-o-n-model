# 转角条件化与第四个低温系数

沿用[平面荷源](cold-source.md)、[低温窗口](cold-window.md)及[第二个系数下界](cold-bound.md)。以下固定有限连通图、源或点积读数及测边 $e=cd$，允许缺边。令 $\epsilon=\beta^{-1}$，记
$$
       \partial_e F_\beta=\epsilon C_0+\epsilon^2 C_1+
                                 \epsilon^3 C_2+\epsilon^4 C_3+\cdots .
$$
写 $E_0=\mathcal E_0(\psi^e)$、$E_1=\mathcal E_1(\psi^e)$，与实际观测一样，读 $W$ 时将这两量乘 $A_N(\nu)$。有 $C_0=E_0$。源点支撑 $S$ 取至少两点，读点积时 $S$ 是其两个端点。

**结论。** 在首项指数至多为四的任意紧正参数集，可以同时改变全部原边强度，统一取到严格正的低温阈值。具体地，在任一首项指数至少为四的基点 $J^0$ 附近，
$$
         C_2\ \ge\ -C\sqrt{E_0}-C E_1-o(1)\sqrt{E_1},
                               \qquad J\to J^0 .                     \tag{1}
$$
这里的低温阈值仍可依赖图、紧集及源；不涉及图大小的一致性。若读数由图结构恒定，则导数恒为零，单独处理。

事实上，首项指数等于四时 $C_3$ 有局部正下界。由 (1) 和 $C_1\ge c E_1-C E_0$，把括号
$$
        C_0+\epsilon C_1+\epsilon^2 C_2+\epsilon^3 C_3
$$
中 $C\epsilon^2\sqrt{E_0}$ 的损失用 $E_0/2+O(\epsilon^4)$ 控制，把 $o(1)\epsilon^2\sqrt{E_1}$ 用 $c\epsilon E_1/2+o(1)\epsilon^3$ 控制即可。较早首项的情形已由[第二个系数](cold-bound.md)处理。以下证明 (1)。

## 测边两端同向的图

记 $n=N-1$，以 $c$ 接地，令 $\phi$ 为在 $d$ 注入一单位电流并从 $c$ 流出的电势，$h=\phi/\phi_d$。它在除 $c,d$ 外各处调和，且 $0\le h\le1$。在两端同向的条件下把 $c,d$ 缩为一个顶点 $*$，平行边相加，自环删去。缩图仍是有限连通图，记接地于 $*$ 的 Green 矩阵为 $G_*$。将它延拓至全顶点表，$c,d$ 的行列均取零。令
$$
  b_s=\mathbf e_s-\mathbf e_o,\quad
  u^s=G_* b_s\quad(s\in S),\qquad
  \delta^2=\sum_{s\in S}(h_s-h_o)^2 ,
$$
$o$ 为一个源点。写 $\Delta h_a=h_i-h_j$ 对 $a=ij$。定义
$$
        D=\sum_{a=ij}J_a(\Delta h_a)^2
                     \sum_{s\in S}\big[(u_i^s)^2+(u_j^s)^2\big].
$$
这些量满足
$$
                    \delta^2\le C E_0,\qquad D\le C(E_0+E_1).       \tag{2}
$$
第一式由源二次型的严格性。为证第二式，记 $\psi^s$ 为未缩图的 $b_s$ 电势，任意接地。则
$$
         u_i^s=\psi_i^s-\psi_c^s-h_i(\psi_d^s-\psi_c^s).
$$
由电势互易，最后括号为 $O(\delta)$。若 $\Delta h_a\ne0$，从 $d$ 到 $c$ 的正电流可分解成有限条有向路，其中一条经过 $a$ 且处处电流至少为 $a$ 上电流的固定比例。确实无圈流可每次消去一条路直至少一条边耗尽，所需路数至多是边数。于是由紧正参数条件，
$$
           |\Delta h_a|\,|\psi_i^s-\psi_c^s|
                 \le C\sum_b|\Delta h_b|\,|\Delta\psi_b^s|.
$$
右侧的平方由 $C E_1$ 控制，因为传播式中的边权至少为测边电势差平方的一半，而 $\mathcal E_0(\psi^b)$ 控制 $|\Delta\psi_b^s|^2$。这证明 (2)。在所考察基点 $\delta=D=0$。

## 转角展开

把测边两端钉在夹角 $\sqrt\epsilon\,r$ 的两个单位方向。以第一点为北极，第二点在第零、第一坐标组成的平面内。设 $R(\theta)$ 为此平面从第零轴向第一轴的旋转。令
$$
                 s_i=R(\sqrt\epsilon\,r h_i)\sigma_i,
           \qquad \sigma_c=\sigma_d=\mathbf e_0 .
$$
在缩图上写 $\sigma_i=(\sqrt{1-\epsilon|X_i|^2},\sqrt\epsilon X_i)$。条件基准测度是未倾斜的缩图球面律，根已固定。旋转后每条有向边引入
$$
 A_{ij}=\sigma_i^0\sigma_j^0+\sigma_i^1\sigma_j^1,\qquad
 B_{ij}=\sigma_i^0\sigma_j^1-\sigma_i^1\sigma_j^0 .
$$
去掉只依赖 $r$ 的常数，附加指数为
$$
 V=\sum_{a=ij}J_a\left\{
    \frac{1-\cos(\sqrt\epsilon\,r\Delta h_a)}{\epsilon}(1-A_{ij})
      +\frac{\sin(\sqrt\epsilon\,r\Delta h_a)}{\epsilon}B_{ij}
                         \right\}.
$$
普通边每条取一个方向。看似在零阶出现的线性项恰为零，因为
$\sum_a J_a\Delta h_a(X_i-X_j)=0$。故
$$
 V=\epsilon[P(r)+Q(r)]+O(\epsilon^2),
$$
其中
$$
 \begin{split}
 P(r)&=\tfrac{r^2}4\sum_a J_a(\Delta h_a)^2
    \left[(X_i^1-X_j^1)^2+\sum_{\alpha=2}^n
                            ((X_i^\alpha)^2+(X_j^\alpha)^2)\right],\\
 Q(r)&=\sum_a J_a\Delta h_a
   \left[\tfrac r2(|X_j|^2 X_i^1-|X_i|^2 X_j^1)
                +\tfrac{r^3}6(\Delta h_a)^2(X_i^1-X_j^1)\right].
 \end{split}                                                         \tag{3}
$$

取整体旋转平均后的实际观测 $F$，先处理 $W$ 或点积。用 $F(\sigma)$ 代替 $F(s)$ 时，对 $C_2$ 的误差为 $O(\delta)$。事实上在 $S$ 上可先减去共同转角 $\sqrt\epsilon\,r h_o$。变换的各阶多项式系数相对不旋转都至少含一个 $h_s-h_o$，而有限阶条件积分及后续的 $r$ 矩系数连续有界。若 $S$ 在缩图上有重合，把源并在同一点即可。

下文只在有限阶渐近系数中运算，估计多项式时指它的每个系数。各展开可先取测边夹角及所有自旋离北极的球距在一个小邻域内。固定参数邻域的对齐 Hessian 一致正定，离开该区的贡献指数小。旋转的坐标变换在对齐处可逆，故联合积分有一致的高斯尾控制。在缩放坐标 $|X|+r\le\epsilon^{-1/12}$ 进行有限阶展开，余项以固定多项式乘高斯尾控制。还可直接对联合积分的分子、分母先在 $X$ 上逐项积分并作形式除法，得到以下条件系数，再与 $r$ 的边缘展开相乘。首个 $r$ 律为密度正比于
$r^{n-1}\exp[-r^2\sum J_a(\Delta h_a)^2/2]$ 的半轴概率，这也由旋转的首阶能量直接得到。其四次矩有界，$r^2$ 方差有正下界。所有有限阶系数在所需紧参数集一致有界。

## 一次倾斜保留物理点积

写 $F=F_*+\epsilon F_2+O(\epsilon^2)$，
$F_2=-\tfrac12\sum M_{ij}X_i\cdot X_j$，$M$ 为[源的初始矩阵](cold-window.md#扰动条件投影)。在固定 $r$ 时，缩图上 $F(\sigma)$ 的期望增量至 $\epsilon^3$ 阶是
$$
 \operatorname{Cov}_*(F,V)+
       \tfrac{\epsilon^3}{2}
         \operatorname{Cov}_{G_*}\!
        \left(F_2,(P-\mathbb E_{G_*}P+Q)^2\right).                     \tag{4}
$$
下标 $*$ 表示真实缩图，$G_*$ 表示其极限高斯律。由第一切向轴反号，$V$ 的奇部在第一项不贡献，第二项中也无 $P Q$ 项。

设 $C_{ik}=\sigma_i\cdot\sigma_k$。在剩余切轴的正交群上平均，得到
$$
     1-A_{ij}\ \longmapsto\
       \frac{1-C_{ij}}n+\frac{n-1}n\left[
       (1-C_{*i})+(1-C_{*j})-(1-C_{*i})(1-C_{*j})\right].
$$
所以 (4) 的第一项中，每条边都可以在缩图上按真实点积取协方差。对测对 $ik$，缩图上
$$
       \operatorname{Cov}_*(F,C_{ik})
                 = \epsilon^2 a_0(ik)+\epsilon^3 a_1(ik)+\cdots ,
 \qquad a_0(ik)\le C\sum_{s\in S}(u_i^s-u_k^s)^2,\quad
             a_1(ik)\ge -C a_0(ik).
$$
这里 $a_0\ge0$ 用[初始式](cold-source.md#源读数的初始二次型)，$a_1$ 用[定量下界](cold-bound.md#余项)；同点情形取零。两个 $1-C$ 的乘积从 $\epsilon^2$ 开始，与 $F$ 的协方差在 $\epsilon^3$ 的系数绝对值至多为
$C\sum_s[(u_i^s)^2+(u_j^s)^2]$。因为只需 $F_2$ 和两个高斯二次型的乘积，协方差中至少两条高斯收缩要连到源二次型，源的每个线性因子都支于 $S$ 且系数和为零。于是一次倾斜的结果可写成
$$
         -\epsilon^2 r^2 A_0-\epsilon^3 r^2 A_1
                                  +\epsilon^3 O(D),
              \qquad |A_0|\le C D,\qquad A_1\ge -C D .              \tag{5}
$$
余弦展开中含 $r^4$ 的项也只付 $O(D)$。

## 两次倾斜的奇部

在 (4) 的高斯项中，取 $M$ 分解出的任一零和向量 $b$，令 $u=G_* b$。则
$$
  \operatorname{Cov}_{G_*}(|b^{\mathsf T}X|^2,T)
     =\sum_{\alpha=1}^n\mathbb E_{G_*} D_{u,\alpha}^2 T,\qquad
         D_{u,\alpha}=\sum_i u_i\partial_{X_i^\alpha}.
$$
应用于 $(P-\mathbb E P)^2$ 得 $O(D)$，因为一次方向导数的系数是 $O(\sqrt D)$，二次导数是常数。应用于 $Q^2$ 时，两个一阶导数的乘积也是 $O(D)$。只余 $Q$ 乘二次导数。由 (3) 及调和性，
$$
  \sum_\alpha D_{u,\alpha}^2 Q(r)=
   2r\sum_a J_a\Delta h_a
     \left[\tfrac n2(u_i^2+u_j^2)-u_i u_j\right](X_i^1-X_j^1).         \tag{6}
$$
确实，差项 $\sum J_a\Delta h_a(u_i^2 X_i^1-u_j^2 X_j^1)$ 恰为零。$Q$ 在高斯一次多项式空间上的正交投影为
$$
 \sum_a J_a\Delta h_a
     \left[r K_{G_*}(a)+\tfrac{r^3}6(\Delta h_a)^2\right](X_i^1-X_j^1),
       \qquad K_{G_*}(a)=\tfrac n2(G_{*;ii}+G_{*;jj})-G_{*;ij}.
                                                                        \tag{7}
$$
先在三次项中收缩两腿，再消去
$\sum J_a\Delta h_a(G_{*;ii}X_i^1-G_{*;jj}X_j^1)$，即得 (7)。

若在基点某边 $a=ij$ 至少有一个 $u_i,u_j$ 非零，则
$$
          \mathbb E_{G_*}\big[Q(r)(X_i^1-X_j^1)\big]=0
                           \quad\text{在 }J=J^0.                      \tag{8}
$$
为证，令 $T$ 为从测边经至多两步非零原传递到达的所有原边的端点集，包含 $c,d$。这些边的并连通，由[电流分路](cold-source.md#源读数的初始二次型)即可。由于原最短链长至少四，任一源电势在 $T$ 上为常数。又在基点 $\delta=0$，所以其缩图电势在 $T$ 上为零。假设中的 $a$ 因而不能有 $\Delta h_a\ne0$，也不能与任一 $\Delta h_l\ne0$ 的边有非零原传递。缩图的边传递是原传递减去 $R_{ae}R_{el}/R_{ee}$，这是把两端电势强制相同的秩一修正。故 $a$ 与 (7) 的各项正交，证明 (8)。

当 $J$ 趋于基点时，若 $u_i,u_j$ 在基点均为零，则 (6) 中该边的系数为 $o(\sqrt D)$。否则该边系数为 $O(\sqrt D)$，与 (7) 的配对由 (8) 为 $o(1)$。边数有限，故 (4) 中全部高斯项在 $\epsilon^3$ 的系数为 $O(D)+o(\sqrt D)$。

## 回到导数

实际导数等于
$\epsilon^{-1}\operatorname{Cov}_r(\mathbb E[F\mid r],\cos(\sqrt\epsilon r))$。
因此 (5) 在 $C_2$ 中给出 $A_1$ 乘首个 $r$ 律下 $r^2$ 方差的一半，以及 $O(D)$。加上两次倾斜和观测自身转角的贡献，得
$$
               C_2\ge -C\delta-C D-o(\sqrt D).
$$
代入 (2) 即为 (1)。若取 $\log W$，只多出有界系数乘 $C_0,C_1$，由[第二个系数的展开](cold-bound.md#余项)有 $|C_1|\le C(E_0+E_1)$，不改变结论。
