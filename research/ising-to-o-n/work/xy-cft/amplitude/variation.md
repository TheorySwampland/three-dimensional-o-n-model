# 电荷比对任意星形键的总对数变分

**研究推导，待复核。** 取有限铁磁 XY 图，允许平行边，不用自环。记 $C(P)=\langle z^P\rangle$，$P$ 为总和零的整数电荷，点名代表单位荷。设 $i,j,g$ 互异，$C(P)C(P+i-j)>0$。写
$$
               D_{ab}=\frac{C(P+a-b)}{C(P)} .
$$
则
$$
   \boxed{\qquad
        \sum_{e\ni g}
           \left|\partial_{\log J_e}\log D_{ij}\right|
            \le 2\frac{D_{ig}D_{gj}}{D_{ij}}
            \le2 .
   \qquad}                                                          \tag{1}
$$
零强度边略去。虽可由边重数差读出左边，对任意高次顶点都没有度数或重访损失。

## 两个方向表

取源 $P+i-j$、$P$ 的两份独立有向流。对边 $e$ 分别记重数 $n^1_e,n^2_e$，总重数 $n_e$。分母对消给
$$
       \partial_{\log J_e}\log D_{ij}
                             =\mathbb E(n_e^1-n_e^2).
$$
给每条边的全部副本共同编号。每一副本选和方向 $A$ 为原方向，差方向 $D$ 在首份取原向、次份取反向，均以该边的同一约定记录正负号。于是副本属于哪一份由 $AD$ 决定。给定无向重数，所有允许的编号指派等权，两个方向表独立且各自均匀，源分别为 $2P+i-j$ 和 $i-j$。故
$$
 \left|\mathbb E(n_e^1-n_e^2\mid n)\right|
    =\left|\sum_{c\text{ 为 }e\text{ 的副本}}
             \mathbb E(A_c\mid n)\mathbb E(D_c\mid n)\right|
    \le\sum_{c\text{ 为 }e\text{ 的副本}}|\mathbb E(D_c\mid n)|.
$$

在差向表中把 $i,j$ 处的端腿也列入，除 $g$ 外各处均匀配对入出端。配对分母只依赖总重数。忘掉方向后，闭圈和 $g$ 到 $g$ 的段可各自公平反转。因而 $g$ 的任一副本对方向均值的贡献，只可能来自 $i$ 或 $j$ 到 $g$ 的段。此类段不是零条就是两条，补完 $g$ 的配对后恰对应指定开迹避开或触及 $g$。于是
$$
       \sum_{c\ni g}|\mathbb E(D_c\mid n)|
                           \le2\Pr(\gamma\ni g\mid n).
$$
所用的差向开迹正是[任意背景的一访 (1)](../../switch/background.md#定理)中的路径，此处将第二份流反向即可与其和向约定一致。用该式代入无条件访问概率得到 (1)。

还可同时对全图求和。对任一 $g\ne i,j$，所付上界只涉及该点是否被访问。若 $g=i$ 或 $j$，则拆开 $g$ 后，唯一另一枚端头必须接到 $g$，至多一条有偏段，故对应星形和至多一。每条边计入两次，得到
$$
      \sum_e |\partial_{\log J_e}\log D_{ij}|
         \le 1+\sum_{g\ne i,j}\frac{D_{ig}D_{gj}}{D_{ij}}
         =\mathbb E|\operatorname{range}(\gamma)|-1 .
$$

## 场与二荷

令 $g$ 是共同幽灵点，$h_x$ 是通向它的正场边。普通点上写 $G_h(x,y)=C(x-y)$，$K_h(x,y)=C(2x-2y)$，$m_i=C(i-g)$，$H_{yg}(x)=C(2x-y-g)$。此处 $K_h$ 专指二荷。则
$$
 \boxed{\begin{aligned}
     \sum_a |\partial_{\log h_a}G_h(x,y)|&\le 2m_x m_y,\\
     \sum_a \left|\partial_{\log h_a}
                         \frac{K_h(x,y)}{G_h(x,y)}\right|
             &\le 2\frac{H_{yg}(x)H_{xg}(y)}{G_h(x,y)^2}.
 \end{aligned}}                                                     \tag{2}
$$
第一式取 $P=0$，第二式取 $P=x-y$。特别，对正场射线 $t h$，用下标 $t$ 对各项标明此处场强。若 $G_0(x,y)>0$，则
$$
     \frac{K_1(x,y)}{G_1(x,y)}\le
         \frac{K_0(x,y)}{G_0(x,y)}
       +2\int_0^1\frac{H_{yg,t}(x) H_{xg,t}(y)}
                          {G_t(x,y)^2}\,\frac{dt}t .
$$
有限图上两因子均在零点消失。此上界保留两枚真实的场二荷三点，并未证明左边比值本身对场单调。

另取三维 $\beta_\chi$，全图零场自由态。对一对真实格点 $x,y$，按上面的全图估计取 $P=x-y$，有 $\sum_e |\partial_{\log J_e}\log (K/G)|$ 至多为
$$
   1+\sum_{z\ne x,y}\frac{H_{yz}(x)H_{xz}(y)}{K(x,y)G(x,y)}
$$
的有限盒版本。这里每条导数均可先固定耦合位置，再送穷竭，不需要同时变动无穷多个耦合。对任意固定 $R$ 只计入位于 $Q_R$ 内的边，最后一和也只需计入 $Q_R$ 中的点。
