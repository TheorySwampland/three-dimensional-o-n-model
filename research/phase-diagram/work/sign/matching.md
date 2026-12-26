# 任意固定分量的原符号图中同时出现许多不同的穿越簇

**研究推导，待复核。** 三维最近邻，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。取平移不变参考态 $\pi$，沿预选轴 $X$ 读 $r_x=|X_x|$ 和原符号 FK 开闭。这里完全不增强边。记
$$
 K(x,y)=\pi(X_xX_y),\qquad X_R=\sum_{y\in Q_R}K(0,y),\quad
 M_j=2^{3j}/X_{2^j},\qquad
 L_j=\sum_{h=0}^j 2^{-3(j-h)}(M_j/M_h)^2.
$$
方块 $D$ 的容量 $c_D(F)$ 取[二进分块能量](growth.md#由方块人数求容量)的定义。这里格点二点核的[轴向估计](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)、[两尺度比较](../doubling/gap.md#轴段的局部读数)和[条件二次型](../resample/determinant.md#结论)都适用于全体上述分量。$L_j$ 是近距离二点平方和的代价，没有对其另作尺度比假设。

## 结论

取 $m$ 对预选方块 $D_i,W_i$，边长 $R=2^j$。设每对内任意两点距离介于 $c_0 R,C_0 R$ 之间，且 $K(x,y)\ge c_0/M_j$ 对 $x\in D_i,y\in W_i$ 成立。不同对中任意两块间的距离至少 $c_0 R |i-l|$。常数允许依赖 $N,\beta,c_0,C_0$。则对任意 $t\ge1$，除去概率
$$
                         C m e^{-ct}+C\sqrt m\, e^{-c\sqrt m}
$$
以外，可以同时找出至少
$$
                 \boxed{\qquad \frac{c m}{t^2\log(2+m)}\qquad}      \tag{1}
$$
个不同下标和同样多个互异的原开簇，一一配对。每一入选下标 $i$ 的相应簇 $F$ 满足
$$
    \boxed{\quad
       |D_i\cap F|,\ |W_i\cap F|\ \ge c X_R,\qquad
       c_{D_i}(F),\ c_{W_i}(F)\ \ge c\frac{M_j}{t^2 L_j}.
       \quad}                                                       \tag{2}
$$
因此对任意固定 $D>0$ 可取 $t=C_D\log(2+m)$，得到例外 $O_D(m^{-D})$ 和至少 $c_D m/\log^3(2+m)$ 个不同的穿越簇。这里只要求两窗中的点在原全格真实开簇内相连，没有指定连接路必须留在小盒内。

例如取 $l$ 使 $X_{2^l}\ge(1+\gamma)X_{2^{l-1}}$，$\gamma>0$ 固定。可在[轴向小窗 (3)](junction.md#同一尺度的使用)内选两个边长与 $2^l$ 同阶的二进方块，沿另一格轴以足够大固定倍数 $2^l$ 的间隔平移。所引轴向小窗的证明只用轴向上界与单步变化，允许当前分量数。亦有[许多可用层](../doubling/gap.md#轴段的局部读数)。

## 按开簇读二次型

给定半径和开闭，任一有限簇的共同符号独立公平。且至多一枚无穷簇，理由是平稳和[单边有限能量](../../../ising-to-o-n/work/continuity/endpoint.md)给出 [Burton–Keane 唯一性](https://www.statslab.cam.ac.uk/~grg1000/papers/USkeane.pdf#page=1)。故任意有限表 $f,g$ 满足
$$
       \mathbb E[X(f)X(g)\mid r,\omega]=\sum_F B_F(f)B_F(g),
       \qquad B_F(f)=\sum_{x\in F}r_x f(x),\qquad
       X(f)=\sum_x X_x f(x).
$$
即使有唯一的无穷簇，该簇上两号相乘也等于一。有限簇翻转在固定外垂直投影后仍成立。

取 $f_i,g_i$ 为 $D_i,W_i$ 的指示除以 $\sqrt{R^3 X_R}$。由轴向上界和 $M_j/M_h\ge c 2^{j-h}$，$h\le j$，两表各自的 $K$ 方差至多常数，同对交矩至少固定正数，不同对的所有交矩至多 $C/(1+|i-l|)$。记
$$
                  Z_i=\sum_F B_F(f_i)B_F(g_i).
$$
则
$$
           \Pr(\sum_i Z_i<c_1 m)\le C\sqrt m\,e^{-c\sqrt m}.        \tag{3}
$$
把下标按模 $b=\lceil\sqrt m\rceil$ 分组。一组内的 $2\lceil m/b\rceil$ 张或更少的表的 Gram 矩阵逐项开平方后，各行绝对和至多
$C[1+\sum_{l\le m/b}(bl)^{-1/2}]\le C'$。故由[有符号表的二次型界 (1)](../resample/determinant.md#结论)，每组的 $Z_i$ 之和低于期望一半的概率至多 $C e^{-c\sqrt m}$，用全一权和固定小负参数即可。求并得 (3)。

另对任一非负有限表 $f$，置 $T(f)=\sum_F B_F(f)^2$，有
$$
                     \mathbb E\exp(c T(f)/K(f,f))\le C              \tag{4}
$$
当 $K(f,f)>0$。对一张表归一后重复两次应用同一二次型界即可。因此除去概率 $C m e^{-ct}$ 外，所有 $T(f_i),T(g_i)\le C t$，且
$$
      T(\sum_i g_i)\le Ct\, m\log(2+m).                             \tag{5}
$$

## 同时限制穿越簇的容量

对 $D=D_i$ 及 $f=f_i$，在各簇上限制 $r f$，所得非归一质量为 $\nu_F$。用上文的二进能量求
$$
      V_D=\sum_F\mathcal E_D(\nu_F)
           =\sum_{h=0}^j M_h^{-1}
               \sum_{U\subset D:\ \text{第 }h\text{ 层}}
                            T(\mathbf1_U f).
$$
这是若干 (4) 中的正项之和。第 $h$ 层的一块有
$K(\mathbf1_U f,\mathbf1_U f)\le C2^{3h} X_{2^h}/(R^3 X_R)$。因此
$$
                  \mathbb E V_D\le
                   C\sum_{h\le j}\frac{X_{2^h}}{M_h X_R}
                         = C L_j/M_j .
$$
将各项按自身期望归一，按这些期望的比例加权，用指数函数凸性及 (4)，得到除去 $C m e^{-ct}$ 外，在全部两列块上均有 $V_D\le C t L_j/M_j$。

若某簇在 $D$ 内的容量低于 $b M_j/(t^2 L_j)$，由容量定义，其 $B_F(f)^2$ 至多是这个门槛乘 $\mathcal E_D(\nu_F)$。故全部此类簇的 $B_F(f)^2$ 之和至多 $C b/t$。与另一侧的 $T(g_i)\le Ct$ 用 Cauchy，这类簇对 $Z_i$ 的贡献至多 $C\sqrt b$。交换两侧同理。

另外，若在 $D$ 内的点数不足 $b X_R$，对 $Z_i$ 的贡献总共至多
$$
                 \frac{b X_R}{R^3 X_R}\sum_F |W_i\cap F|=b .
$$
另一侧同理。固定 $b$ 足够小，在 (3) 的好事件上，留下的合格项总和至少为 $c_1 m/2$。

## 从总质量到不同的簇

只保留合格的下标与簇之间的关联。取任意极大匹配，大小记为 $h$。它涉及的 $h$ 枚下标和 $h$ 枚簇覆盖了每一条合格关联。已用下标的总质量至多 $Cth$，用 $T(f_i),T(g_i)$ 即可。对已用簇的总贡献，上界为
$$
     \sum_{F\ \text{已用}}\left(\max_i B_F(f_i)\right)
                             B_F(\sum_i g_i)
                      \le C\sqrt{th}\sqrt{t m\log(2+m)}
$$
由 (5) 得到。因此 $Cth+Ct\sqrt{hm\log(2+m)}\ge c_1m/2$，即得 (1)。这里不需要为全部可能的匹配或可能的开簇形状求并。
