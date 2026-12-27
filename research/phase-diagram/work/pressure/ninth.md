# 用核的九次方控制真键能量的方差

研究推导，待复核。有限零场铁磁单位球面图，整数 $N\ge3$，最大度和键强有界。只在强度有固定正下界的边上取测试，端点在 $S$ 内。沿用[固定一列](probe.md)的 $v=|S|$ 和单色二点矩阵 $G$，写
$$
      x=\frac1v\sum_{i,j\in S}G_{ij},\qquad
      y=\frac1v\sum_{i,j\in S}G_{ij}^3.
$$
对任意实系数 $|f_e|\le1$ 有
$$
 \boxed{\qquad
    \frac1v\operatorname{Var}\sum_{e=il} f_e\,s_i\cdot s_l
       \ \le C\min\big\{x,\ \log^4(2v)\,(v x^7 y)^{1/9}\big\}.
       \qquad}                                                       \tag{1}
$$
特别在三维最近邻零磁化点的偶周期极限，边长 $R$ 的盒可取 $x\lesssim R^2,\ y\lesssim\log(2R)$。于是 (1) 第二项至多 $C R^{17/9}\log^{37/9}(2R)$。这一步用[原图点态红外界](../targetclock/rectangle.md#可分离时)及盒红外界。

## 一条边只付一个行号

将边分成有界批匹配，再按内轴求和，方差平方根取三角。对一批匹配只需估计 $\sum f_{il}Y_iY_l$。用[记录的二阶分部 (6)](../anisotropy/projection.md#用带噪多项式读取原读数)，取次数二，记录 $S$ 上全部 $U_i$，$a=\mathbf1_S$。这里实场为零，所用的配对标签就是真实 $X$。该式的证明不限制系数的符号。取
$$
        H_{il;j}=\langle X_i W_l W_j X_a\rangle,\qquad H_{ii;j}=H_{ij}.
$$
当 $l=i$ 或 $l$ 是 $i$ 的匹配点时，有
$$
 \mathbb E (1+|U_i|+|U_l|)^4
      \frac{(H_{il;j}+\mathbf1_{\{j=l\}}b_i)^2}{M_{ij}}
                    \ \le C\,\mathbb E\frac{H_{ij}^2}{M_{ij}}.       \tag{2}
$$
先撤去 $i,l$ 的记录，仍保留原表 $a$。这些条件矩在给定平面外数据后仍非负。加回记录只改变平面外权，故每项的改变在 $\exp(\pm C(1+|U_i|+|U_l|))$ 倍内。给定其它记录，该系数的任意固定次矩有界，可在左端撤去记录。右端撤去后只需加回时取 $|U_i|,|U_l|$ 有界的固定正概率部分。

在撤去后的图上，固定所有自旋绝对坐标及平面外数据，$X,W$ 的符号分别按零场 Ising 独立分布。若 $i\ne l$，在 $W$ 的符号图中有
$$
  \langle \sigma_i\sigma_j\rangle_W
    \ge \tanh(J_{il}|W_i W_l|)\langle\sigma_l\sigma_j\rangle_W
    \ge c|W_i W_l|\langle\sigma_l\sigma_j\rangle_W
$$
由 Griffiths，重复点亦可用。乘外腿及非负的 $X_i X_a$ 符号均值，有 $H_{ij}\ge c\langle W_i^2 X_i X_a W_l W_j\rangle$。后式至少为 $c' H_{il;j}$。事实上在积分 $i$ 的绝对坐标时，可限于 $|X_i|,|W_i|\ge1/4$ 而保留固定比例。两根轴的符号高温展开中只改变此点相接的有界条边，每根 $\tanh$ 权和显式外腿均未降过固定倍，平面外作用也有界改变，限制区的单点先验有固定底。此说明同样可作用在 $l$。取 $j=l$，用固定两端幅度的同一限制及直接边下界得 $H_{il;l}\ge c b_i$，包括 $i=l$ 的情形。这就证明 (2)。因此只须控制
$$
                \mathbb E\sum_{i,j\in S} R_{ij},
                \qquad R_{ij}=H_{ij}^2/M_{ij}.                      \tag{3}
$$

## 同一行的两次支付

固定记录，在 $\lambda<q_{ij}\le2\lambda$ 的二进档内，记每行的项数为 $n_i$。用[一列估计 (1)](probe.md#结论)，有
$$
     R_{ij}\le 2q_{ij} b_i H_{ij}/M_{ii},\qquad
     \sum_{j\text{ 在档内}} R_{ij}
        \le C\lambda\min\{b_i,A n_i/b_i^2\}.                        \tag{4}
$$
第一项用 $H$ 的行和，第二项用 $H_{ij}\le 2 b_i$ 和 $M_{ii}\ge b_i^4/A$。第一项单独求和、平均就给 (1) 中的 $x$。另一方面最小值至多 $(A n_i)^{1/3}$。于是按 Hölder，
$$
 \begin{aligned}
  \sum_{\text{档内}} R_{ij}
     &\le C\lambda A^{1/3} v^{1/3}
                (\sum_i L_i)^{1/3}(\sum_i n_i/L_i)^{1/3},\\
  \sum_i n_i/L_i
     &\le C\lambda^{-9}\sum_j\log^{36}(2v/b_j).
 \end{aligned}
$$
给定其余自旋后，单点权和先验的比在 $e^{\pm C(1+|U_j|)}$ 内。因此 $b_j\ge K_{jj}\ge c e^{-C|U_j|}$，上式末尾的和在平均后至多 $C v\log^{36}(2v)$。又 $\mathbb E A=v x,\ \mathbb E\sum L_i\le C v y$。对记录平均时再用一次 Hölder，得到
$$
      v^{-1}\mathbb E \sum_{\text{档内}} R_{ij}
          \le C\min\{\lambda x,\ \lambda^{-2}
                                     (v x y)^{1/3}\log^{12}(2v)\}.
$$
分界两侧均为几何和。故总和至多 $C (v x^7 y)^{1/9}\log^4(2v)$，证毕。
## 一般的单轴偶多项式

真键本身还有[更强的长度估计](radius.md#高斯半径上的零场能量界)。本页 (1) 的另一用途是将能量换成单轴的任意固定次数偶多项式。在 $S$ 内取一批有界重叠的点组，组大小有界，组内任意两点可用有界步数、强度有共同正下界的格路相连。令每组测试为 $Y$ 在该组上的多项式，对该组自旋共同反号为偶，系数绝对值和至多一，次数至多给定的 $n$。则这些测试之和的方差除以 $v$ 仍至多 (1) 右端，常数可读前述固定界。

确实，按组相交着色并分成单项式，应用同一[带噪多项式 (6)](../anisotropy/projection.md#用带噪多项式读取原读数)。其右侧各项在 (2) 中只把四次幂改为 $2n$ 次幂，将最大值取遍整组。比较 $H_{il;j}$ 与 $H_{ii;j}$ 时撤去组内及所选路上的有记录点。在符号图上把直接边的 $\tanh$ 换成整路因子之积，并在整路限制两坐标的绝对值均至少 $1/4$。费用仍一致有界，积分掉新增的高斯幂亦然。因此每行仍只出现固定次，(3)–(4) 的证明不变。
