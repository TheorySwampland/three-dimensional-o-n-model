# 在一张自由柱上检验同一稀有事件，即可传到固定中心

**研究推导，待复核。** 用[逐份记录的交比](../centerstep/visible.md)、[共同四轴下界](../centerstep/anchor.md)及[带外保留记录的逐点比较](../oneaxis/signed.md)。这里把两张自由柱之间的障碍换成**一张未加场的短自由柱**上两张正交平方模表的稀有事件问题。允许事件幂的增益趋零。多次缩小内带时按几何比例分配缓冲，避免每次均分宽度造成的额外对数。

## 所需的单图估计

取 $5\le N\le7$，$k=N-4$。三维最近邻，固定 $\beta>0$，柱的截面点数为 $S\asymp L^2$，两横边长度与 $L$ 同阶。以 $Q$ 表两端距 $L$ 的普通自由柱律，$P$ 表两端都各接出 $L$ 步后的普通自由柱律。短柱记 $D$。在 $D$ 上取两个正交的 $k$ 维内空间，记各点投影平方模为 $X,Y$。对短柱内居中的整截面带 $I$，宽度在 $L/4$ 至 $3L/4$ 之间，定义
$$
   \ell_I=\log\frac{dP_{X_I}}{dQ_{X_I}},\qquad
     D_I=D(P_{X_I}\Vert Q_{X_I}).
$$
两表的单表律相同，故用同一份 $\ell_I$ 测试 $Y_I$。取整数层时允许相差一层。

若 $0<\delta_L\le1$ 满足 $\delta_L^2\log L\to\infty$，且对于这些带上的同一事件 $A$ 有
$$
 \boxed{\qquad
       Q(X_I\in A,\ Y_I\in A)
                  \le e^{b_L}\,Q(X_I\in A)^{1+\delta_L},
         \qquad b_L=o(\delta_L L\log L),\quad b_L\ge0 ,
       \qquad}                                                       \tag{1}
$$
则 $P_L+P_{3L}-2P_{2L}=o(L\log L)$，其中 $P_l$ 是同一横截面、长 $l$ 步的零场普通自由柱的**对数配分**。因此若 $m_*(\beta)=0$，对所需的三个轴分别有 (1) 即得普通居中自由盒固定中心的结论。

这里 (1) 只须用于 $A=\{\ell_I\ge t\}$，$t\ge0$。甚至可以只在
$$
  t\ge t_L=o(L\log L),\qquad
       e^{-C_\beta S}\le Q(X_I\in A)\le e^{-t_L}
$$
这个范围使用，$C_\beta$ 取充分大。小于门槛的 $t$ 用单表上界，即在 (1) 的对数中增加至多 $\delta_L t_L$ 的误差来处理下文所用的尾概率。这里不要求对任意外接的混合律证明谱隙，也不需要在两张图的插值上作检验。

## 正交两表只付一段缓冲费

让 $I^+$ 比 $I$ 在两侧各宽 $w$ 步，仍在 $D$ 内，$w\ge1$。有
$$
   \boxed{\quad
      D(P_{X_I,Y_I}\Vert Q_{X_I,Y_I})
                         \le D_{I^+}+C_\beta S/w .
          \quad}                                                    \tag{2}
$$
事实上先保留 $I^+$ 上的 $X$。再固定其余点的第一块平方长度，尚余四维为逐点固定半径的零场铁磁图，当前第一块的方向与之条件独立，故可以不读第一块的方向。对任一对外接资料，$I^+$ 里的四维普通键完全相同且至多为 $\beta$，可用[四维的有符号投影 (5)](../oneaxis/signed.md#再读一根轴)。取两侧各一半缓冲读两根轴，再读第三根轴，隐去多余的轴和符号即有
$$
    \left|\log
       \frac{dP(Y_I\mid X_{I^+})}{dQ(Y_I\mid X_{I^+})}\right|
                          \le C_\beta S/w .                          \tag{3}
$$
当 $w=1$ 直接按两侧切边的总能量比较。其余 $w$ 用线性角速度，每段能量至多 $C_\beta S/w$。这在任意一对外接资料下都成立，故可按两图各自的条件资料积分。按相对熵链式并忘掉外层的 $X$ 即证 (2)。

因此只要对实际两份记录有
$$
       D(P_{X_I,Y_I}\Vert Q_{X_I,Y_I})
                        \ge(1+\epsilon_L)D_I-c_L                 \tag{4}
$$
其中 $0<\epsilon_L\le1$，$\epsilon_L^2\log L\to\infty$，$0\le c_L=o(\epsilon_L L\log L)$，就足够。以下先证明该传递。

## 几何分配缓冲

省略下标 $L$，记 $\theta=(1+\epsilon)^{-1}$。取 $I_0$ 宽约 $L/3$，依次每侧加
$$
               w_j=\lfloor c_0(1-\sqrt\theta)L\theta^{j/2}\rfloor
$$
步，从 $j=0$ 开始，第一次 $w_J=0$ 时停止，加完 $w_{J-1}$ 后的带为 $I_J$。$c_0$ 取小常数，所有带宽均在指定范围。只要 $L$ 充分大，$J\ge1$，有
$$
   \theta^J\le C/(\epsilon L)^2,\qquad
    \sum_{j<J} \frac{\theta^j}{w_j}\le \frac{C}{\epsilon^2 L}.
$$
所有 $D_I$ 至多为 $C_\beta S$，因为切掉两端外接边后内柱两图同律，去掉的总作用模至多 $2\beta S$。由 (2)、(4) 向外迭代，
$$
       D_{I_0}\le C_\beta S\theta^J+
                 C_\beta S\sum_{j<J}\theta^j/w_j+c_L/(1-\theta)
                   \le C_\beta\frac{S}{\epsilon^2 L}
                              +3c_L/\epsilon=o(L\log L).
$$

另一方面，设 $q=P_L+P_{3L}-2 P_{2L}$。在 $k=2,3$ 时，[只读一个平方模的交比](../centerstep/visible.md#只读每点的一个平方模)用 $k+4$ 分块；$k=1$ 时用[五分量单轴亲和度 (5)](../centerstep/anchor.md#五分量只读一根轴的绝对值)。二者同给
$$
   D_{I_0}\ \ge\
      -2\log\!\int\sqrt{dP_{X_{I_0}}dQ_{X_{I_0}}}
                    \ \ge\ q-C_\beta S/L .
$$
前一步为 Jensen。故 $q=o(L\log L)$。再用[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)及零磁化下平移不变态的识别，见[固定中心的最后一步](../centerstep/move.md#全部平面)，即得结论。

## 从一类事件到熵增益

令 $U=\ell_I(X_I),\ V=\ell_I(Y_I)$，$\delta=\delta_L$。在 $Q$ 下分别有 $Q(U\ge t),Q(V\ge t)\le e^{-t}$。置 $a=2(1+\delta)/(2+\delta)$，$1<a\le4/3$。对 $t\ge0$，当 $(U+V)/2\ge t$，或者两者之一至少 $at$，或者两者都至少 $(2-a)t$。故由 (1)
$$
    Q((U+V)/2\ge t)
          \le 2 e^{-at}+\exp\{b_L-(1+\delta)(2-a)t\}
          \le 3e^{b_L-at}.
$$
若 $(2-a)t<t_L$，双表事件用 $e^{-(2-a)t}$，仅须将末式的 $b_L$ 加大 $\delta t_L$。又 $U,V$ 一致至多 $4\beta S$，故对 $Q(U\ge (2-a)t)$ 比 $e^{-C_\beta S}$ 还小的情形，若 $C_\beta$ 充分大，同样直接用单表小概率即可。取 $\epsilon=(a-1)/2\ge\delta/6$，尾积分给
$$
       \log Q\exp((1+\epsilon)(U+V)/2)
                    \le b_L+\delta t_L+C\log(2/\delta).
$$
$P$ 下 $(U+V)/2$ 的均值恰为 $D_I$，熵变分给 (4)。这也说明直接证明左侧的矩母函数上界即可，(1) 是用同一事件来保证它的一种方法。

特别，若 $q\ge cL\log L$，则任取 $\delta^2\log L\to\infty$ 后，在某个中间宽度的居中带及某个对数似然上水平，单图的双表事件必违反 (1)，可取 $b_L$ 为 $\delta L\log L$ 的足够小固定倍数。这种违例与普通单图的多项式谱隙并不矛盾。即使联合概率和单表概率的比仍趋零，只要比值在对数尺度过大，就可能出现违例。
