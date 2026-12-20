# 树形保留区的任意多出口弱耦合删除

设 $N\ge1$ 为整数，$s_x\in S^{N-1}$ 取单位球面均匀先验。把有限图分成 $D,S$，作用为
$$
 \sum_{\{x,y\}\subset D} J_{xy}s_x\cdot s_y+
 \sum_{\{x,y\}\subset S} J_{xy}s_x\cdot s_y+
 t\sum_{i\in D,a\in S}B_{ia}s_i\cdot s_a,
 \quad J_{xy},B_{ia}\ge0.
$$
只把严格正的系数视为边。记两侧单独的自由点积核为 $G,A$，全图点积核为 $G(t)$。下文的桥是指所有跨割边均加入之后的图中的桥。以下为研究推导，待独立复核。

## 结论

若 $D$ 是树，$S$ 任意，则存在 $t_*>0$，使得一切 $0\le t\le t_*$ 和任意实 $f\in\mathbb R^D$ 满足
$$
 \boxed{\quad
  \min_{h\in\mathbb R^S}\mathbb E_t
      \left|\sum_{i\in D} f_i s_i-\sum_{a\in S}h_a s_a\right|^2
        \le f^{\mathsf T}G f.
 \quad}                                                               \tag{1}
$$
事实上取 $h=(t/N)B^{\mathsf T}G f$ 就够。这里 $t_*$ 依赖有限图和给定的耦合，不要求出口个数有界。下面给出可计算的选择。此处对 $f$ 的符号无限制。

还可令 $D$ 为森林，作如下标记。对 $D$ 同一分量中的 $i,j$，若二者分别经跨割边接入 $S$ 的同一个连通分量，标记 $D$ 内 $i$ 到 $j$ 的简单路。允许 $i=j$，此时标记单点。要求**每条未标记的 $D$ 内边都是桥**。满足此条件时同样有 (1)。

当 $D$ 是一棵树时，桥条件自动成立。确实，去掉一条未标记的树边后，若能从树的一侧到另一侧，则沿该路必有一段通过同一 $S$ 分量连接这两侧，因而原树边已被标记。$D$ 为森林而 $S$ 连通时，条件也自动成立。去掉任一未标记树边后，至少一侧没有任何出口。

## 弱耦合二阶项

下标 $D$ 表示只在保留侧取自由期望。令 $G_i$ 为第 $i$ 列，$P=BAB^{\mathsf T}$，定义实对称矩阵
$$
 \begin{aligned}
 K^{ij}_{xy}
   &=\frac{G_{xi}G_{yj}+G_{xj}G_{yi}}{2}
       -\frac N2\operatorname{Cov}_D(s_x\cdot s_y,s_i\cdot s_j),\\
 K &=\sum_{i,j\in D}P_{ij}K^{ij}.
 \end{aligned}                                                        \tag{2}
$$
$P_{ij}\ge0$，并且严格正恰好要求 $i,j$ 分别接入同一 $S$ 分量。事实上旋转不变性给不同分量的点积期望零。对同一分量，直接把各边的指数作幂级数展开，球面积分中各坐标只有偶次项留下，皆非负。沿一条正强度路取同一坐标的线性项就给出严格正性。

写
$$
 W=\sum_i f_i s_i,\quad F=f^{\mathsf T}G f,\qquad
 H=\sum_a (B^{\mathsf T}G f)_a s_a,\qquad V=\sum_{i,a} B_{ia}s_i\cdot s_a .
$$
对给定的显式预测，未归一的余量为
$$
 \Phi_f(t)=\mathbb E_0\left[e^{tV}\left(F-|W-(t/N)H|^2\right)\right]
          =\frac{t^2}{N^2} f^{\mathsf T}K f + O(t^4).                    \tag{3}
$$
其中 $\mathbb E_0$ 是两侧自由律的乘积。此式只用到两侧分别的旋转不变性。具体地，翻转 $S$ 上所有自旋使 $\Phi_f$ 成为偶函数。对 $S$ 积分得
$\mathbb E_S V^2=N^{-1}\sum_{ij}P_{ij}s_i\cdot s_j$。另有
$N\mathbb E_0[(W\cdot H)V]=\mathbb E_0|H|^2=f^{\mathsf T}GPG f$，
合起来即为 (3)。

## 单一标记路

若 $i,j$ 在 $D$ 的不同分量内，则 $K^{ij}=0$。确实，(2) 中的两项只可能在 $x,y$ 分别落在这两个分量时非零，此时由各自的二阶旋转矩恰好相消。若 $i,j$ 在同一分量内，则 $K^{ij}$ 也仅支于该分量。

设 $i,j$ 在同一棵树内。沿唯一简单路 $v_0=i,\ldots,v_m=j$ 排列，记各边的点积均值为 $r_l$，$1\le l\le m$。若 $N\ge2$，再以 $b_l$ 表示二阶无迹张量 $s s^{\mathsf T}-I/N$ 经过该边时的条件均值乘子。具体地，
$$
    \mathbb E[s_{v_l}\mid s_{v_{l-1}}]=r_l s_{v_{l-1}},\qquad
    \mathbb E[s_{v_l}s_{v_l}^{\mathsf T}-I/N\mid s_{v_{l-1}}]
             =b_l(s_{v_{l-1}}s_{v_{l-1}}^{\mathsf T}-I/N).
$$
这由边转移核的旋转对称性及无迹性得到。树外支的积分均为常数。定义两条链的核
$$
  R_{kl}=\prod_{k<d\le l}r_d,\qquad
  S_{kl}=\prod_{k<d\le l}(b_d/r_d)\qquad (k\le l)
$$
并对称延拓。空积为一。$N=1$ 时只需 $R$。

若 $x$ 在这棵树上，记 $v_{k(x)}$ 为它向路的投影，即第一次到达路的点。令 $T_{xk}=\mathbf 1_{\{k(x)=k\}}G_{xv_k}$，对树外点作零行。则
$$
 \boxed{\quad
 K^{ij}=G_{ij} T\left(\frac{N+1}{2}R-\frac{N-1}{2}S\right)T^{\mathsf T}.
 \quad}                                                               \tag{4}
$$
$N=1$ 时中间的矩阵取 $R$。验证时先考虑 $x=v_k,y=v_l$，$k\le l$。对路的两端作条件期望，
$$
 \operatorname{Cov}_D(s_{v_k}\cdot s_{v_l},s_i\cdot s_j)
  =\frac{G_{ij}}{R_{kl}}\left(\frac{1+(N-1)R_{kl} S_{kl}}N-R_{kl}^2\right).
$$
这是因为中间点积的二阶矩由无迹张量的转移给出。$N=1$ 时该二阶矩恒为一。另一方面，
$(G_{v_ki}G_{v_lj}+G_{v_kj}G_{v_li})/2= G_{ij}(R_{kl}^{-1}+R_{kl})/2$。
代入即得 (4) 在路上的限制。两个点投影不同，沿树枝取条件均值便分别乘上 $T$ 给出的衰减因子。若两点投影相同，条件于整条路，它们的点积条件均值只依赖同一投影点，故由旋转对称性为常数。此时协方差为零，剩余一项恰给出 (4) 的对角乘子。

## 边的两个转移系数

以下假设 $N\ge2$。取单边强度 $u>0$，固定第一个自旋，令 $x$ 为它与第二个自旋的点积。$x$ 的密度正比于
$e^{ux}(1-x^2)^{(N-3)/2}$，$-1<x<1$。写 $r=r_N(u)=\mathbb E x$。对
$e^{ux}(1-x^2)^{(N-1)/2}$ 分部积分得
$$
      r'=1-(N-1)r/u-r^2,\qquad
      b=\frac{N\mathbb E x^2-1}{N-1}=1-Nr/u.
$$
同一分部积分说明 $r_N(u)$ 是 $u/(N-1)$ 乘两个相邻维数 $N+2,N$ 的未归一积分之比。取对数微分可知
$\sigma=b/r=1/r-N/u=r_{N+2}(u)$。有严格界
$$
       \boxed{\qquad r^{(N+1)/(N-1)}<\sigma<r<1 .\qquad}                 \tag{5}
$$
上界可从 $|x|$ 的分布读出。升维两次相当于给该分布乘递减的 $1-|x|^2$，而条件均值 $|x|\tanh(u|x|)$ 严格递增。

下界等价于 $u>\phi(r)$，其中
$$
       p=N/(N-1),\qquad \phi(r)=\frac{Nr}{1-r^{2p}} .
$$
在 $u$ 近零处，$r=u/N-u^3/(N^2(N+2))+O(u^5)$，可由微分方程求系数，故 $u>\phi(r)$。若有首次接触，令 $v=r^2\in(0,1)$，则在接触点
$$
 1-\phi'(r)r'=
 \frac{Nv}{(1-v^p)^2}
       \left[1-v^{2p-1}-(2p-1)v^{p-1}(1-v)\right]>0 .
$$
最后令 $v=e^{-2a}$，括号正性就是 $\sinh((2p-1)a)>(2p-1)\sinh a$。正的导数与首次从上方接触矛盾，证明 (5)。

## 链的精度矩阵

对转移参数 $r_1,\ldots,r_m\in(0,1)$，链核 $R$ 正定。用起点方差为一、各步条件均值系数为 $r_l$ 且条件方差为 $1-r_l^2$ 的高斯链，即有
$$
 \begin{aligned}
  z^{\mathsf T}R^{-1} z
    &= z_0^2+\sum_{l=1}^m\frac{(z_l-r_lz_{l-1})^2}{1-r_l^2}\\
    &=\frac{z_0^2+z_m^2}2+
      \frac14\sum_{l=1}^m\left(
        g(r_l)(z_l-z_{l-1})^2+g(r_l)^{-1}(z_l+z_{l-1})^2\right),
       \qquad g(r)=\frac{1+r}{1-r}.
 \end{aligned}
$$
令 $c=(N+1)/(N-1)>1$。由 (5)，
$$
      g(r)/c<g(r^c)<g(\sigma)<g(r).
$$
首个不等式令 $r=e^{-2a}$ 即为 $\tanh(ca)<c\tanh a$。在精度式的每条边上比较两个系数，可知 $S^{-1}\succ R^{-1}/c$，故 $S\prec c R$。因此 (4) 的中间矩阵严格正定。$N=1$ 时 $r=\tanh u$，$R$ 本身正定，结论相同。

## 零空间在全耦合下不变

记所有标记路的顶点并为 $U\subset D$。对单条路，沿树的乘性说明
$(G f)|_{\mathrm{路}}=R T^{\mathsf T}f$。由 (2)、(4) 以及中间矩阵的严格正定性，
$$
     K\succeq0,\qquad
     \ker K=\{f\in\mathbb R^D:(G f)|_U=0\}.                              \tag{6}
$$
这里用到所有 $P_{ij}$ 非负，对每条标记路的相应点对则严格正。

取 $f$ 在此核中，令 $u$ 为 $Gf$ 在 $S$ 上的零延拓。对所有 $t\ge0$，都有
$$
             G(t)^{-1}u=(f,0)^{\mathsf T}.                               \tag{7}
$$
各核的逆均存在，因为有限体积下的自旋律与积先验等价。为证 (7)，先看用一条桥 $e=xy$ 合并两个图时的精度。记两侧核为 $A_1,A_2$，桥转移系数为 $r$。合并后的两块边缘不变，交叉核恰为
$r(A_1)_{\cdot x}(A_2)_{y\cdot}$。
这是因为单个自旋的边缘均匀，对桥两端取条件均值即可。于是合并后的精度为 $A_1^{-1}\oplus A_2^{-1}$ 加上只支于 $x,y$ 的修正
$$
           \frac1{1-r^2}
             \begin{pmatrix}r^2&-r\\-r&r^2\end{pmatrix}.
$$
这也可以直接与分块核相乘验证。

同时切开所有未标记的 $D$ 内边，所得各块中，$D\setminus U$ 上各点均孤立，其余各块支于 $U\cup S$。恢复这些边，每次都是加桥，因而全图精度为各块精度加上所有这些边的固定修正。比较 $t=0$ 与任意 $t>0$，变化仅支于 $U\cup S$，且 $u$ 在此为零。这就是 (7)。

特别地，$B^{\mathsf T}G f=0$，故显式预测对核中向量为零。同时由 (7)，$G(t)(f,0)^{\mathsf T}=u$。这说明 (3) 的二次型对 $\ker K$ 的所有交叉项都恒为零。因而不必用非严格二阶展开去判定核上的符号。

## 耦合范围

若 $L=\sum_{i,a} B_{ia}=0$，结论直接成立。否则 $K\ne0$，记 $\lambda$ 为
$G^{-1/2} K G^{-1/2}$ 的最小严格正特征值。可取
$$
         t_* = \min\left\{\frac1L,
                          \sqrt{\frac{\lambda}{3 N^2 L^4}}\right\}.
$$
只须对 $\ker K$ 的 $G$ 内积正交补取 $f$。此时 $f^{\mathsf T}K f\ge\lambda F$。由于 $|V|\le L$、$|(Gf)_i|\le \sqrt F$，有 $|H|\le L\sqrt F$。展开 (3) 的三项，对次数至少四的部分取绝对值，利用 $\mathbb E_0 |W|^2=F$ 及 Cauchy–Schwarz，得到
$$
 \left|\Phi_f(t)-\frac{t^2}{N^2} f^{\mathsf T}K f\right|
   \le F e^{|t|L} (|t|L)^4
       \left(\frac2{4!}+\frac2{3!N}+\frac1{2!N^2}\right).
$$
当 $0<t\le t_*$ 时右端严格小于 $3F(tL)^4$，这里假设 $F>0$。所以 $\Phi_f(t)\ge0$。除以正的 $\mathbb E_0 e^{tV}$ 得到 (1)。

树结构在 (4) 中用来识别单条标记路上的条件二阶矩，也用于把 (6) 的核转化为 (7)。本页不推断一般含圈保留图上任意实源的删除式。
