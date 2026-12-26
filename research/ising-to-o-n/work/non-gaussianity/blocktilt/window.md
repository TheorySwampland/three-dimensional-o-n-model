# 隐去一色符号的局部筛选对全部远磁窗只有一个系数

**研究推导，待复核。** 采用[小盒的独立转角](angle.md)的零场三维最近邻临界球面、偶周期选态、固定有限 $N\ge3$、W、可积二荷纪录和共同极限。允许非零余张量及总质量无穷的 Yukawa 谱。

## 保留任意局部符号簇

在原点半径 $\epsilon$ 盒上，取 $Y$ 轴的 [FK 开边](../reconnect/sign.md#两轴的独立符号)，只使用两端都在盒内的边。给出盒内逐点 $Y$ 的绝对值、其它轴的真实自旋、局部开边及额外独立随机数。允许据此逐点选权 $0\le a_i\le1$，不读 $Y$ 符号。取非负光滑概率窗 $f_\epsilon$，支在该盒，$\|f_\epsilon\|_\infty\le C\epsilon^{-3}$。在格点上记
$$
       V_\epsilon=\frac{\sqrt2}{R^3\sqrt{g_R}}
           \sum_i f_\epsilon(i/R)\,a_i\,s_i^Y .
$$
特别可按局部簇的正磁量是否很小取舍。一切筛选随 $\epsilon,R$ 改变均可。先取热力学、格距极限，再令 $\epsilon\downarrow0$。

对任何共同子极限，都有一个 $c\in[0,1]$，使对支撑和原点有正距的任意光滑紧支实窗 $h,k$，
$$
 \boxed{\begin{aligned}
    \lim \mathbb E[V_\epsilon Y(h)]&=c\,(G*h)(0),\\
    \lim \mathbb E[V_\epsilon Y(h)D_T(k)]
       &=c\,\alpha\int G(y) k(y)(G*h)(y)\,dy ,
                         \quad T=YY^\top-ZZ^\top .
 \end{aligned}}                                                     \tag{1}
$$
这里 $Z$ 是任一与 $Y$ 正交的磁轴。换言之，任取两枚固定非负非零远窗，在各自的同簇磁端取点下，任一这样的局部测试的期望之差趋零，除以对应两磁端的配分后取差。允许先看格点和半径再选测试，所以两份**局部无符号资料连同所取起点**的律在总变差下相合。这里只在指定轴上不取符号，未对全部有号真自旋作同一比较。

## 反射平方与配对

给出全图各轴绝对值、其它轴的真实符号及 $Y$ 的全图开边后，所有 $Y$ 全簇号独立公平。在给定真自旋时，盒内的开边只要盒内的坐标及独立随机数即可抽出，故 $V_\epsilon$ 是[小盒引理](angle.md#结论)许可的局部变量。对符号取任一偶次幂，系数均非负且筛选后只减。故 $\limsup_R\|V_\epsilon\|_4\lesssim\epsilon^{-\rho/2}$。对距原点 $d>4\epsilon$ 的真面，预测平方的均值等于该读数同镜像的期望。两侧的独立随机数也各自重取。对全簇号平均，筛选后的二点至多为原磁窗的二点，所以
$$
       \limsup_R \|\mathbb E[V_\epsilon\mid s_\Pi]\|_2
                                      \lesssim d^{-\rho/2}.
$$
这是[两个小盒条件 (1)](angle.md#结论)取 $a=\rho/2<1$。于是
$$
    \lim \mathbb E[V_\epsilon Y(h)D_T(k)]
                    =\alpha\lim\mathbb E[V_\epsilon Y(k(G*h))].
                                                                    \tag{2}
$$
先对固定外窗取共同聚点，再取可数稠密表即可。事实上对 $h\ge0$，
$$
        0\le\mathbb E[V_\epsilon Y(h)]\le (f_\epsilon,h)_G
$$
在格距后的极限成立，仍用同簇号。因此可沿一条子列取正测度极限 $u(y)dy$，$0\le u\le G$，(2) 的右边成为 $\alpha\int u k (G*h)$。下节只用两磁端的总量和一次张量标记。

## 内侧多壳的确定平均

取 $G(1)=1$，按[合格壳的选择](../continuation/weight/sign.md#不规则磁核的壳选择)，取半径 $2^{-j}$ 的光滑概率壳 $\phi_j$，从合格指标中递增取前 $m$ 枚，记
$$
       W_m(y)=\sum_{j\ {\rm 所取}}\phi_j(y)/c_j,\qquad
       c_j=\int G(y)\phi_j(y)\,dy .
$$
可先略过任一有限批半径，$c_j$ 同 $G(2^{-j})$ 可比。对 $h\ge0$，固定 $m$ 先令 $\epsilon\downarrow0$，有
$$
    \limsup_{\epsilon\downarrow0}
       \left|\mathbb E\left[V_\epsilon Y(h)
                   \left(\frac{D_T(W_m)}{\alpha m}-1\right)\right]\right|
                           \le C_h m^{-1/2}.                         \tag{3}
$$
为证，$D_T$ 不读 $Y$ 符号。按全簇号平均，$V_\epsilon Y(h)$ 给一份非负权，逐份至多为不加筛选的条件平均。故左边由不加筛选时的总质量及方括号中读数的带权二阶矩开根控制。

不加筛选时带权的一、二阶矩可用[磁端的取点](../continuation/weight/sign.md#带正磁腿的取点)或[参考桥平移](local.md#体积和磁端的指数分离)计算。对固定 $m$，起点取 $\epsilon\downarrow0$ 后就是原点，因为所有壳与原点有正距。极限位置的质量为 $p_h(0)=(G*h)(0)$，在其归一律下，$D_T(W_m)$ 给出原读数加一条从原点到 $h$ 的独立参考桥时间。真空项的方差为 $O(m)$，桥项的均值为 $\alpha m+O_h(1)$，方差为 $O_h(m)$。具体地，一枚壳贡献 $\alpha(1+O_h(2^{-j}))$。两枚 $i<j$ 间，先过内壳再过外壳的积分除去 $\alpha^2$ 后为 $1+O_h(2^{i-j}+2^{-i})$，反序至多 $C_h 2^{i-j}$，这是所引两壳计算，同壳有界。由此得到 (3)。

现在对 $k=W_m$ 用 (2)，再用 (3)，得
$$
    \int u(y)h(y)\,dy=
            \lim_{m\to\infty}\frac1m
                         \int u(y)W_m(y)p_h(y)\,dy .
$$
因 $u\le G$ 且 $p_h$ 光滑，可以用 $p_h(0)$ 替代右侧的 $p_h(y)$，代价 $O_h(1/m)$。于是
$$
          c=\lim_m\frac1m\int u W_m
                 =\frac{\int u h}{p_h(0)}
$$
对所有非负非零 $h$ 相同。得 $u=cG$，也由 (2) 得 (1) 第二行。任意两枚固定远窗的规范比之差因此沿所有子列趋零。若两份局部资料律的总变差不趋零，按每个格点图选择一份近最优的事件，事件可随起点 $i$ 变化，将指示置于 $a_i$ 即与上述序列结论矛盾。

这里只给对**固定远窗**的同一系数。没有把它传到与 $\epsilon$ 同时缩小的远端，也未证明 $c$ 在选取小局部簇时必须为零。
