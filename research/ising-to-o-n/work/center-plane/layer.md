# 任意相邻层条件下的平面混合

固定整数 $N\ge2$。设 $\Lambda$ 为有限简单图，度数至多四，单位球面自旋的边指数是 $J_{ij}s_i\cdot s_j$，$|J_{ij}|\le0.2529N$，单点指数是任意向量场 $h_i\cdot s_i$。记其律为 $\mu_h$。可固定任意点的自旋并把这些点从 $\Lambda$ 删去，新的场仍在允许范围。置
$$
 D_i F=F-\mu_h(F\mid s_{\Lambda\setminus\{i\}}),\qquad
 R_{ij}=\mathbf1_{\{i\sim j\}}\min(|J_{ij}|/N,0.24995),\qquad
 G=(I-R)^{-1},\qquad \theta=0.9998 .
$$
$R$ 行和至多 $\theta$。以下常数不追求优化。这里的 $G$ 是控制核。

## 平面估计

对任意实平方可积 $F,H$，
$$
 \boxed{\quad |\operatorname{Cov}_{\mu_h}(F,H)|
     \le \sum_{i,j}\|D_i F\|_2 G_{ij}\|D_j H\|_2 .\quad}             \tag{1}
$$
特别地，每点以速率一独立更新的连续时间单点热浴动力学谱隙至少是 $1-\theta$。对任意向量 $a,b$，
$$
      |\operatorname{Cov}_{\mu_h}(a\cdot s_i,b\cdot s_j)|
        \le \frac{|a|\,|b|}N G_{ij},\qquad
      \sup_i\sum_{j:\,d(i,j)\ge r}G_{ij}
        \le \frac{\theta^r}{1-\theta}.                              \tag{2}
$$

事实上，给定除 $i,j$ 以外的自旋，余下两点的场变了，耦合不变。[两点定理](pair.md)给 $R_{ij}$ 的最大相关界，包括不相邻两点的独立性。应用[条件期望的投影论证](../ising-ii/annulus/correlation.md#从二点到任意有限图)即得 (1)。具体地，$\mathcal L=\sum_i D_i$，在中心化空间解 $\mathcal L u=H-\mu_h H$。固定有限体积上密度有正上下界，故与乘积律的方差张量化比较即可知可解。由两点投影
$\langle D_i u,D_j u\rangle\ge -R_{ij}\|D_i u\|_2\|D_j u\|_2$，用 $D_i u$ 测方程得
$\|D_i u\|_2\le\|D_i H\|_2+\sum_{j}R_{ij}\|D_j u\|_2$，取非负逆即得 (1)。取 $F=H$ 和 $\|G\|\le(1-\theta)^{-1}$ 给统一谱隙。(2) 的第一式用[单点线性方差界](steklov.md) $\|D_i(a\cdot s_i)\|_2\le |a|/\sqrt N$，第二式用 $\sum_{\ell\ge0}R^\ell$。

若 $\|F\|_\infty\le1$，支撑在 $D$，两个场只在离 $D$ 至少 $r$ 的点集 $B$ 有差，则
$$
     |\mu_h F-\mu_{h'} F|
       \le \frac{|D|\theta^r}{(1-\theta)\sqrt N}
                 \max_{i\in B}|h_i-h_i'| .                           \tag{3}
$$
沿场线性插值，使用 $\|D_i F\|_2\le1$ 和 (1)、(2) 即得。改变任意确定自旋外界时，右侧场差可由 $8\max|J_{ij}|$ 控制，不依赖其余不变的场。于是对无限最大度四图上任意固定实向量场，每个固定窗的条件律有统一的边界指数衰减，并由局部紧性和 DLR 得唯一性。

## 跨过一个真实层

在原三维最近邻单位球面模型取 $0<\beta\le\beta_{\rm ord}$，有 $\beta\le0.2529\,N$。把任一水平层 $B$ 上下两层全部固定为 $x,y$。中间层恰满足上述条件，$h_i=\beta(x_i+y_i)$。特别对[普通自由柱](../ising-ii/center.md)的转移
$$
             T(x,y)=U(x)\exp(\beta\sum_i x_i\cdot y_i)U(y),
 \qquad
         U(x)=\exp\big(\tfrac12\beta\sum_{i\sim j\text{ 层内}} x_i\cdot x_j\big)
$$
有如下定量的两步核。每个外变量允许在闭单位球内独立变化，令
$$
       A(x,y)=\log\frac{T^2(x,y)}{U(x)U(y)}.
$$
则
$$
 \boxed{\quad
   \|\nabla_{x_i}\nabla_{y_j} A\|_{\rm op},
   \ \|\nabla_{x_i}\nabla_{x_j} A\|_{\rm op},
   \ \|\nabla_{y_i}\nabla_{y_j} A\|_{\rm op}
                 \ \le\ \frac{\beta^2}N G_{ij} .
       \quad}                                                       \tag{4}
$$
因为 $A$ 是场为 $h$ 的单层对数配分，三种混合导数都是 $\beta^2$ 乘相应自旋协方差。这在任意横截面和任意上下两层值下一致，包括两侧毫无空间规律的情形。

对 $A(x,y)-A(0,0)$ 还可给出一致绝对可和的局部分解。写 $b_i=x_i+y_i$，则
$$
 A(x,y)-A(0,0)=\sum_{i\in B} a_i(b),\qquad
 a_i(b)=\beta\int_0^1 b_i\cdot\mu_{t\beta b}(s_i)\,dt.
$$
若 $a_i^{[r]}$ 将 $b$ 在 $i$ 的半径 $r$ 外置零，(2) 给
$$
        |a_i-a_i^{[r]}|\le
          \frac{2\beta^2}{N(1-\theta)}\theta^{r+1}.                   \tag{5}
$$
逐 $r$ 作差即给只在两层相应球内有支撑的作用，按每个外部自旋计的范数和也有指数尾，因为给定距离至多只有二次多个平面点。

同一方法允许间隔地积分整批横层。给定偶层后全部奇层条件独立，任意两个固定窗上仅由奇层重抽导致的协方差满足 (1)，核为各奇层的直和。积分后，偶层之间是有 (4)、(5) 的最近层转移。此处并未证明重复取偶层后保留相同常数。原三维格点的度数为六，直接把两点估计用于整格也没有给出行和小于一。故本页的条件混合仍不足以推出临界任意 Gibbs 态唯一或 $N\ge5$ 的固定中心自由盒收敛。

## 三维的严格高温区间

上述论证也给出三维原格允许任意确定性边界的一个区间。若每条边强的绝对值至多 $0.1675\,N$，则用[两点缩放 (8)](pair.md#随耦合缩放)，每条边的系数至多
$$
               0.1675\sqrt{1-0.364(0.1675)^2}<0.16665<1/6 .
$$
因此 (1)–(3) 取相应的 $R$ 和 $\theta=0.9999$ 仍成立。对每个有限整数 $N\ge2$，逐点任意有限向量外场下，全体 Gibbs 态唯一，有限窗关于边界的总变差指数衰减。外界确定值、边强符号和非齐次性均不影响常数。

特别地，三维齐次零场最近邻铁磁在这个区间的周期磁化率有统一界，取 (2) 在度数六的有限周期格上按格点与分量求和即可。因为耦合端点的不等式严格，区间可稍向右延伸，故[周期阈值与体磁化起点](../continuity/boundary.md)满足 $0.1675\,N<\beta_*\le\beta_{\rm ord}$。此结论没有给出两个端点的反向比较。
