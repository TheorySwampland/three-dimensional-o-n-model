# 真面量子算子的有界局部读数

**研究推导，待复核。** 对三维最近邻自由 XY 在 $\beta_\chi$ 的原格平面。任意一个半径为 $h$ 的量子收缩作用真空，只有整面波函数。以下构造半径 $l\gg h$ 的三维真角读数，以同一幅度界实现其对远区的配对。误差保留[开孔真面的条件核](../twoleg/raw.md)给出的幂次。思路参考 [Ising 量子插入的局部代表](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Strip/Window/Interior/Proxy.lean#L42)，此处用真实条件振幅，不假设任意角背景有双向似然比界。无需 W。

## 一次条件平均的平方展开

设 $X,Z,Y$ 是三个随机变量，给定 $Z$ 后，$X$ 及再给 $Y$ 后的 $X$ 均对固定测度 $dx$ 有严格正的密度。记
$$
     v=\sqrt{p(X=\cdot\mid Z)},\qquad
     w=\sqrt{p(X=\cdot\mid Z,Y)},\qquad
     \varepsilon(x,Z)
          =\|\mathcal L(Y\mid X=x,Z)-\mathcal L(Y\mid Z)\|_{\rm TV}.
$$
总变差取模至多一的测试上确界。$B$ 为 $L^2(dx)$ 上任一收缩，允许依赖 $Z$。写
$$
                \eta_B=\frac{(Bv)(X)}{v(X)},\qquad
                     G_B=\langle w,Bw\rangle .
$$
内积在第二槽线性。于是 $E[|\eta_B|^2\mid Z]\le1,\ |G_B|\le1$。有
$$
 \boxed{\quad
  \big\| E[\eta_B-G_B\mid Z,Y]\big\|_{L^1(Y\mid Z)}
          \le C\|\varepsilon(\cdot,Z)\|_{L^2(X\mid Z)} .
       \quad}                                                       \tag{1}
$$
等号左侧保留整份 $Z$。给定 $Y,Z$ 后若另有与 $X$ 条件独立的资料，也可放在该条件中。

证明。固定 $Z$，$E_Y$ 取给定 $Z$ 后的 $Y$ 边缘。任意实 $|F(Y)|\le1$ 都有
$$
 \begin{aligned}
  \big|E[\eta_B F]-E_Y[F]\,\langle v,Bv\rangle\big|
                 &\le \|\varepsilon v\|_2 ,\\
  E_Y\|w-v\|_2^2&\le \|\varepsilon v\|_2 .
 \end{aligned}
$$
第一式用给定 $X$ 的 $F$ 均值与总平均之差不超过 $\varepsilon$。第二式用
$$
              E_Y(w(x)-v(x))^2\le v(x)^2\varepsilon(x,Z),
$$
因为 $w(x)^2/v(x)^2$ 是 $Y$ 两律的密度比。取一阶差时还可用
$$
         E_Y[F(w-v)]\,(x)
          =\frac{E_Y[F(w^2-v^2)]\,(x)}{2v(x)}
            -\frac{E_Y[F(w-v)^2]\,(x)}{2v(x)} .
$$
两项各自模至多 $v(x)\varepsilon(x,Z)/2$。把 $G_B-\langle v,Bv\rangle$ 展成两个一次项和一个二次项，一次项先对 $Y$ 取上述平均，二次项用第二式。相加再对复 $F$ 分实虚即得 (1)。关键是先对带权的一次项作条件平均，直接对 $\|w-v\|_2$ 取平均会损失平方根。

## 真实格面

令 $\Pi=\{x_3=0\}$，$Q_s$ 为最大范数的三维格盒，$D_h=Q_h\cap\Pi$，$1\le h<l$。取
$$
       X=s_{D_h},\qquad Z=s_{\Pi\setminus D_h},
       \qquad Y=s_{\partial Q_l\setminus\Pi},\qquad
       \mathcal Y_l=\sigma(s_{\{\|x\|_\infty\ge l\}}).
$$
$dx$ 取盘内 Haar 乘积概率，条件密度由有限能量严格为正。$B$ 是 $D_h$ 上的量子算子，在[真面平方根表示](../hitting/margin.md#一阶逼近)中 $\eta_B$ 正是 $B\Omega$ 的整面波函数。这里 $B$ 本身不再依赖其余面角。定义
$$
         G_l(B)=\langle w,Bw\rangle,\qquad
         w=\sqrt{p(X=\cdot\mid Z,Y)} .
$$
给定整壁 $\partial Q_l$ 后，$Q_{l-1}$ 中的律只依赖该壁。故 $w$ 及 $G_l(B)$ 只读 $Q_l$ 上真角，具体只用整壁及 $D_{l-1}\setminus D_h$。$X$ 给定 $Z,Y$ 后与全部外部条件独立。于是 (1) 及[开孔后两侧真角的总变差](../twoleg/raw.md)给出，对任意固定 $3/4<\theta<1$，
$$
 \boxed{\begin{gathered}
       \|G_l(B)\|_\infty\le\|B\|,\qquad
        \|\eta_B\|_2\le\|B\|,\\
       \left\|E[\eta_B-G_l(B)\mid Z,\mathcal Y_l]\right\|_1
                          \le C_\theta(h/l)^\theta\|B\| .
 \end{gathered}}                                                    \tag{2}
$$
所引开孔条件中只需 $Y$ 这两张半壁，内外端碰到中面的边界没有损失。整体反号、内部 $O(2)$ 或保留中心方片的原格空间对称均保持条件密度的选取，$B\mapsto G_l(B)$ 为等变线性收缩。$B$ 自伴时 $G_l(B)$ 为实数，即使 $\eta_B$ 本身不实。

有两份不同用途的后果。首先对 $l\le m\le2l$，$Y_m$ 表 $\mathcal Y_m$ 中边界 $\partial Q_m$ 的真角，有
$$
   \boxed{\qquad
       D_{l,m}(B)=E[G_m(B)-G_l(B)\mid Y_m],\quad
       \|D_{l,m}(B)\|_1\le C_\theta(h/l)^\theta\|B\|,\quad
       \|D_{l,m}(B)\|_\infty\le2\|B\| .
      \qquad}                                                       \tag{3}
$$
这是两次 (2) 投到共同的外面。按马氏性，与任何 $\mathcal Y_m$ 可测有界读数配对时可用 $D_{l,m}(B)$ 替换原差。特别没有在计算两次取值时把 $\eta_B$ 放进真盒。

其次若 $p>2$，$p'=p/(p-1)$，则在 (2) 中用 $L^{p'}$ 代替一阶范数时，右端幂次改为 $\theta(1-2/p)$ 即可。这是与平凡二阶上盖 $2\|B\|$ 的插值。故远端允许高矩的无界测试。这里的局域替换是投到外部后的结论，没有断言整面波函数在原 Hilbert 范数中接近有界函数。
