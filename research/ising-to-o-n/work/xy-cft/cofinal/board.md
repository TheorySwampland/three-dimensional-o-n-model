# 相切圆盘的两组条带

**原格定理，研究推导待复核。** 取[交替凸凹条带](strip.md)的三维自由 XY、$\beta_\chi$、平均熵 $S$ 和直条带率 $s_*$。设 $B$ 是平面上以原点为心的开圆盘，半径 $R>0$，$a=\sqrt2 R$，$e$ 为固定平面单位向量。用 $D(R)=S(B)$，取
$$
    J(R)=\lim_{n\to\infty}
          I\left(B:\bigcup_{j=1}^n (B+2aj e)\right) .
$$
所有集合共用同一转角和格胞平移，先在量子态中算互信息，后作几何平均。定义中的极限由数据处理和单点熵界存在。则
$$
 \boxed{\quad D_*(R):=D(R)-\pi s_*R\ \le\ J(R).\quad}              \tag{1}
$$
右侧只用一行同样大小、彼此间隔 $(2\sqrt2-2)R$ 的圆盘。这里没有沿半径向上迭代，区别于[整圆扫掠](../modular/sweep.md#圆盘)。

## 相邻圆弧

取平面坐标 $(x,y)$，置
$$
 f(x)=\sqrt{R^2-x^2}-a/2\quad (|x|\le a/2),
                \qquad f(x+a)=-f(x).
$$
它满足[条带定理](strip.md)的要求，$\|f\|_\infty=R-a/2<a/2$，一周期两弧的总长为 $\pi R$。取两组平行条带
$$
 \begin{aligned}
 X&=\bigcup_{k\in\mathbb Z}\{|y-2ka|<a/2+f(x)\},\\
 Y&=\bigcup_{l\in\mathbb Z}\{|x-2la|<a/2+f(y)\}.
 \end{aligned}
$$
忽略平面零测边界，$X\cap Y$ 是所有圆心 $(2la,2ka)$ 的黑圆盘之并，$X^c\cap Y^c$ 是所有圆心 $((2l+1)a,(2k+1)a)$ 的白圆盘之并。

确实，在 $[0,a]^2$ 内的交集要求 $y<a/2+f(x)$ 和 $x<a/2+f(y)$。若 $x,y>a/2$ 不可能，若 $x,y<a/2$ 则必在交集且在圆内。设 $x\le a/2\le y$，第一式就是圆内条件，而
$$
 \sqrt{R^2-y^2}+\sqrt{R^2-(a-y)^2}\le a\qquad(a/2\le y\le R)
$$
由凹性成立，故圆内也有第二式。由轴反射及平移得到全部黑盘。平移 $(a,a)$ 将两组条带同时换成各自的补集，得到白盘。

## 只付一行的互信息

取 $T=(0,2na)^2$，以下所有集合均截到 $T$ 内，补集也在 $T$ 内取。写 $P=X\cap Y$，$Q=X^c\cap Y^c$。强次可加及 Araki–Lieb 给
$$
                    S(P)+S(Q)\le S(X)+S(Y)+S(T) .
$$
每个 $X$ 的水平带记作 $X_i$，它含有的黑盘并记作 $P_i$。同样 $Y$ 的竖带记作 $Y_j$，黑盘并为 $P^j$。令
$$
        \operatorname{TC}(\{A_i\})=\sum_i S(A_i)-S\left(\bigcup_i A_i\right)
$$
表示互离区域的总相关，由链式公式它对各块的数据处理单调。记 $P$ 的全部黑盘为 $\mathcal P$，包括边界处截断的部分。则
$$
 \begin{aligned}
      \operatorname{TC}(\{X_i\})&\ge\operatorname{TC}(\{P_i\})
          =\operatorname{TC}(\mathcal P)-
                    \sum_i \operatorname{TC}(\mathcal P_i),\\
      \operatorname{TC}(\mathcal P_i)&\le
                         \max(0,\#\mathcal P_i-1)J(R),
 \end{aligned}
$$
其中 $\mathcal P_i$ 是该行黑盘的列表。第二式依次把每只圆盘对其全部前驱的互信息放大到完整圆盘。竖带同理。

只需使用水平方向的这一比较。记白盘表为 $\mathcal Q$，相应的 $X^c$ 各行记为 $\bar X_i$。于是有
$$
 \begin{aligned}
  \sum_{B'\in\mathcal P}S(B')+\sum_{B'\in\mathcal Q}S(B')
      &\le S(P)+S(Q)+\operatorname{TC}(\{X_i\})
                  +\operatorname{TC}(\{\bar X_i\})+
                    (2n^2+O(n))J(R)\\
      &\le \sum_i S(X_i)+\sum_i S(\bar X_i)+2 S(T)
                    +(2n^2+O(n))J(R) .
 \end{aligned}                                                     \tag{2}
$$
末步在平均熵下用 $S(Y)=S(X)$ 和 $S(X)\le S(\bar X)+S(T)$，$\bar X=X^c$。

对每个固定 $R$，左边至少是 $(2n^2-O(n))D(R)$。右边 $S(T)=o(n^2)$ 由[平均方形](../modular/mean.md#换成平均矩形)。截断的至多两行只付 $O_R(n)$ 单点费用，其余 $2n+O(1)$ 行每行长 $2na$，白行只需把图形平移半个周期。除以 $2n^2$ 再送 $n\to\infty$，由[条带上界 (1)](strip.md)得到
$$
             D(R)\le 2a\,s_f(a)+J(R)\le\pi R s_*+J(R) ,
$$
这就是 (1)。特别地，若宽度 $a$ 的条带率较弧长上界有差额，则第一步还保留了这项有利的差额。
