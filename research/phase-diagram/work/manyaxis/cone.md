# 离散薄化末端的一类单圈测试有准确方向和上谱

**研究推导，待复核。** 固定[离散薄化](discrete.md)的余圈强度 $a=2$，$A_i=2+b_i$，$b_i>0$ 任意。用[给定互补到访数](counts.md#格条件所用的变量)的两块密度，记 $X,Y$ 为平面平方长度。每枚余圈独立公平取 $P,Q$，$L_c^P,L_c^Q$ 为两种标号各自的单圈测试和，$L_c=L_c^P+L_c^Q$。给定 $X,Y$ 后，两张普通圈表各为独立的圆周图展开。$c$ 可读普通圈整条形状。

## 一般的检验

记 $\lambda$ 为未分色余圈的一阶强度，
$$
     D(c,d)=\sum_\gamma\lambda(\gamma)c(\gamma)d(\gamma),
      \qquad H_c(x)=E[L_c^P\mid X=x].
$$
用 $\mathcal C$ 表示所有平方可积且 $H_c$ 关于各个 $x_i$ 不减的测试。若 $c,d\in\mathcal C$，则
$$
  \boxed{\begin{aligned}
        \operatorname{Cov}(L_c,L_d)&\le D(c,d),\\
         \operatorname{Cov}(f(X),L_c^Q)&\le0
                              \le\operatorname{Cov}(f(X),L_c^P)
                     \quad(f\text{ 非降}).
       \end{aligned}}                                               \tag{1}
$$
确实先在整张未着色圈表上按独立公平位计算，再给定 $X,Y$，有
$$
   \tfrac14(\operatorname{Cov}(L_c,L_d)-D(c,d))
     =\operatorname{Cov}(L_c^P,L_d^Q)
     =\operatorname{Cov}(H_c(X),H_d(Y)).
$$
最右边的符号及 (1) 第二行都由两块反向格条件给出。允许直接取四分量硬球面，$X+Y=\mathbf1$，仍有同一结论。取 $c=d$ 时上谱至多一，不需体积因子。

## 每点的非线性来访测试

以下每项及其非负线性组合都在 $\mathcal C$ 内。

* 非负的逐步边读数之和。条件均值是圆周能量的一阶导数乘原边强，用 Ginibre 即可，参见[线性边计数](occupation.md)。
* 固定任一顶点 $i$，记本圈来访它的次数为 $k$。取 $c(\gamma)=a_k$，$a_0=0$。只要
  $$
                     \frac{a_j}{j}=\int_{[0,1]}t^{j-1}\,d\nu(t),
                           \qquad j\ge1
  $$
  对某有限正测度成立即可。包括 $k$、$\mathbf1_{\{k>0\}}$、$1-s^k$（$0\le s\le1$）、$k t^{k-1}$（$0\le t\le1$，$0^0=1$），尤其只来访一次的指示。

证明后一项。给定 $P$ 张图中该点来访总数为 $m$ 的边重数及点外配对。将外部回程看成 $m$ 个有区分的物件。再在 $i$ 处配对时，对一个含 $j$ 件的固定子集，连成一枚圈的方案数为 $2^{j-1}(j-1)!$。确实可固定一件的行进方向，把其余排列并各自定向。圆周维数为二，故闭圈因子给回 $2^j(j-1)!$。对全部分块取积，$2^m$ 公共，得到均匀置换的圈分拆。长度 $j$ 的圈期望数为 $1/j$ 于 $1\le j\le m$，故
$$
                  E[L_c^P\mid m]=\int_{[0,1]}
                                   \frac{1-t^m}{1-t}\,d\nu(t).
$$
$t=1$ 按 $m$ 读。若 $H_2$ 为圆周角配分，$x^{i,t}$ 只把 $x_i$ 乘以 $t$，则
$$
   H_c(x)=\int_{[0,1]}
               \frac{1-H_2(x^{i,t})/H_2(x)}{1-t}\,d\nu(t).
$$
对其它坐标，分子非降正是角配分的对数超模。对 $x_i$ 自身，用 $\log H_2$ 关于 $\log x_i$ 凸。端点 $t=1$ 取极限，证毕。这些测试对每枚圈先按来访次数做非线性变化，再对所有圈相加，通常不是各点总到访数的函数。

## 用于真正的跳跃测试

对非降有界 $f$，写
$$
              p(\gamma)=F(2,A)-F(2,A+k(\gamma))
$$
其中 $F$ 是[离散薄化](discrete.md#余圈的条件律)的平面后验均值。指定一枚 $Q$ 圈并用 (1)，得到
$$
     \boxed{\quad
       0\le D(c,p)
        =-2\operatorname{Cov}(f,L_c^Q)
        \le 2\operatorname{Cov}(f,L_c^P-L_c^Q)
        \le 2\sqrt{\operatorname{Var} f\,D(c,c)}
                                \qquad(c\in\mathcal C).
           \quad}                                                  \tag{2}
$$
最后一步只用公平分色。更准确，(1) 首式还给
$\operatorname{Var} L_c^Q\le D(c,c)/2$，所以末项的二可以改成 $\sqrt2$。因此在 $L^2(\lambda)$ 中，$p$ 位于该锥的对偶，向闭凸锥 $\overline{\mathcal C}$ 的正交投影平方范数至多 $2\operatorname{Var} f$。这并不保证 $p$ 本身属于该锥。

例如对任一 $i$，令 $k_i$ 为单圈在该点的到访次数，则
$$
     \sum_{\gamma:k_i\ge1}\lambda(\gamma)
                      k_i t^{k_i-1}p(\gamma)\ge0
                          \quad(0\le t\le1).
$$
$t=0$ 时只对恰好来访一次的跳跃取平均。这个方向不要求每个 $F(2,A+k)$ 都小于 $F(2,A)$。若要求首式对所有有号线性边读数成立，则与[换边树的尖锐例子](twig.md#尖锐性)冲突。这里还没有由 (2) 的锥投影得到整个跳跃测试的平方和，也没有把末端的格条件用于 $a>2$ 的未给出部分。
