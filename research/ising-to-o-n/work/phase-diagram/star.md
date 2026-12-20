# Q1　端点全部邻边的变温下界

在三、四分量图上可由一个平面内的二键正性得到全部端点响应的下界。比较函数取自单个圆周自旋。自变量是实际场能。以下为研究证明，尚待复核。

## 一　比较函数

令 $f(t)=(\log\int_0^{2\pi}e^{t\cos\theta}\,d\theta)'$，定义
$$
             w(t f(t))=\frac{t f'(t)}{f(t)},\qquad w(0)=1 .
$$
$f$ 从零严格增至一，这是方差公式和圆周北极集中。因而定义无歧义。对 $p>0$，
$$
 \sqrt{1+p^2}-p<w(p)<1,\qquad
       p(1+w)\,w'(p)=1-w^2-2p w<0 .                                \tag{1}
$$
确实圆周分部积分给 $f'=1-f^2-f/t$。再求导并换元得微分等式。由 $f=t/2-t^3/16+O(t^5)$ 有 $w(p)=1-p/2+O(p^2)$。故最初 $w$ 在正根 $\sqrt{1+p^2}-p$ 上方。若首次相遇，$w$ 导数为零而根严格递减，矛盾。这也给出严格递减性。

## 二　非负场下的比较

取任意有限铁磁图，$N=3,4$。场为 $a h_i X_i$，$a>0$，$h_i\ge0$，$X,Y$ 为自旋的前两分量。写
$$
         W=\sum_j h_j s_j,\qquad m_i(a)=\langle X_i\rangle_a,\qquad
         p(a)=a\langle W_X\rangle_a .
$$
只考虑所在连通分量（按正强度边）含正场的点。这些点 $m_i>0$，由幂展开保留从 $i$ 到一个场点的路径可知。对每个这样的点，
$$
     \boxed{\quad q_i(a)=a m_i'(a)/m_i(a)\ \ge\ w(p(a)).\quad}       \tag{2}
$$
也可只在 $i$ 的连通分量计算 $p$。

**平面内的正性。** 有
$$
             \operatorname{Cov}_a(X_i,W_X^2+W_Y^2)\ge0 .            \tag{3}
$$
把自旋分成 $(X,Y)$ 和余下的一或二维块，给定第一块的各点半径。由[两块半径的格条件](../continuity/permanent.md#对较高维度的推论)，第一块的半径平方正关联。条件于半径后，第一块是非负场的圆周铁磁。$X_i$ 以及 $X_jX_k+Y_jY_k$ 的条件均值对各半径递增，两者条件协方差非负。这里用的是圆周二键不等式，纵向场和纵向读数可接同一个额外点。$j=k$ 时读数仅为半径平方。由全协方差公式乘 $h_jh_k$ 求和即得 (3)。同样有 $m_i'\ge0$。

**径向微分。** 将场改为 $h_j(x X_j+yY_j)$，配分为 $Z(x,y)$，$r=\sqrt{x^2+y^2}$。在此场下 $X_i$ 的均值为 $x m_i(r)/r$。对未归一化的一点函数作用 $\partial_x^2+\partial_y^2$，减去均值乘配分的同一导数，再除以配分。在 $(a,0)$ 得到
$$
 \operatorname{Cov}_a(X_i,W_X^2+W_Y^2)
       =m_i''+\frac{m_i'}a-\frac{m_i}{a^2}
                       +2\langle W_X\rangle_a m_i' .
$$
于是
$$
       a q_i'\ge1-q_i^2-2p q_i,\qquad
       a p'=p(1+\bar q),\qquad
       \bar q=\frac{\sum_j h_jm_j q_j}{\sum_j h_j m_j}.               \tag{4}
$$
求和只需正场点。由零场奇偶及严格正的线性响应，$q_i(0+)=1$。

**同时比较。** 令 $q=\min_i q_i$，$d=q-w(p)$，$A=w^2+2pw-1>0$。有限个函数的最小值局部绝对连续，几乎处处可用达到最小值者的导数。由 (1)、(4) 及 $\bar q\ge q$，
$$
    a d'\ge -(q+w+2p)d+\frac{A}{1+w}(\bar q-w)
         \ge -\left(q+w+2p-\frac{A}{1+w}\right)d.
$$
括号为正，乘 $1+w$ 化成 $q(1+w)+w+2p+1$。若 $d<0$，在该开集的每个区间上 $d$ 递增，而左端极限为零，矛盾。即得 (2)。对只含一个受场圆周自旋的图，整个比较链可取等号。

## 三　应用到真实的端点导数

零场有限图，根 $o$ 的全部边强改为 $aJ_{oj}$。取 $g_a(i)=\langle s_o\cdot s_i\rangle$，$i\ne o$，$g_a(i)>0$。固定 $s_o=e_X$ 并删去根，场正是 $a h_j=aJ_{oj}$。由 (2) 及[端点均值的协方差支配式 (3)](../longitudinal-zero/chord.md)，
$$
 w\left(a\sum_j J_{oj}g_a(j)\right)
 \le \frac{d\log g_a(i)}{d\log a}
 \le\max_{j:J_{oj}>0}\sqrt{1-g_a(j)^2}.                              \tag{5}
$$
右界来自 $a m_i'=a\sum_j h_j\operatorname{Cov}(X_i,X_j)$ 以及旋转恒等式 $m_i=a\sum_j h_j\langle Y_i Y_j\rangle$，各横向二点非负。对一般 $N\ge3$，右界对导数绝对值仍成立。

在三维均匀周期图，$u$ 记最近邻点积均值。若 $x,y$ 不相邻且不同，则 $N=3,4$ 时
$$
 \sum_{d:\,d\ni x\ {\rm 或}\ d\ni y}
       \operatorname{Cov}(s_x\cdot s_y,C_d)
   \ge \frac{2w(6\beta u)}{\beta}\,\langle s_x\cdot s_y\rangle .      \tag{6}
$$
$C_d$ 为边点积。两组邻边无交，分别用 (5)。因此在[两窗变温式 (3)](../continuity/radius.md)中，假如 $\alpha$ 有序而 $\theta>\alpha$ 失序，除去两端邻边的余项积分在先取无限体积再取远窗的上极限至多
$$
   -m_*(\alpha)^2-\int_\alpha^\theta
             \frac{2w(6\beta u_\beta)}{\beta}\,m_*(\beta)^2\,d\beta .
$$
确实总和的积分为端点差，(6) 的下界被 $2/\alpha$ 支配，可直接取极限。由磁化连续，后一积分严格为正。

## 四　对窗口的改进

令 $g(y)=\langle s_0\cdot s_y\rangle$，$\delta=N-6\beta(1-u)$，记
$$
 A=1-\sqrt{1-u^2},\qquad
 B=\begin{cases}
        1-w(6\beta u),&N=3,4,\\
        1+\sqrt{1-u^2},&N\ge5 .
    \end{cases}
$$
由[固定原点式 (4)](window.md)与 (5)，在有限偶环面及周期极限都有
$$
    (N-A)\mathbf1_0+A g
        \le(\beta\mathcal L+\delta)g
        \le (N-B)\mathbf1_0+B g .                                   \tag{7}
$$
$\mathcal L$ 是正格点 Laplace 算子。有限盒求和及极限给 $\delta\ge A$。若极限二点不可和，则 $\delta\le B$，否则用带正质量 $\delta-B$ 的逆作用于右界即可推出可和。故不可和时 $\max(A,\eta)\le\delta\le B$，$\eta$ 见[严格红外界](normal.md)。

对 (7) 左界作用 $(\mathcal L+t)^{-1}$ 并取原点，由谱的零动量原子得到
$$
    \beta\ge (N-A)G(t)+
           \left(\beta-\frac{\delta-A}{t}\right)m_*^2,\qquad
    t>0,\quad \beta t\ge\delta-A .
$$
这提高了[原窗口](window.md)的下端约束，仍未确定 (6) 之外全部边的净响应。
