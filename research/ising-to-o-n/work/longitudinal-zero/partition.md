# 三分量两键与两个划分的单点合并

取有限标签集 $E$ 和它的两个划分 $\mathcal R,\mathcal C$，称为行与列。令 $H,K$ 为各自逐块保留的置换群，即各块内对称群的直积。定义
$$
  Q(\mathcal R,\mathcal C)
       =\frac1{|H||K|}\sum_{\sigma\in H,\ \tau\in K}
                        2^{\,\#\mathrm{cyc}(\tau\sigma)} .             \tag{1}
$$
圈数包括不动点。指定四个不同标签 $a,b,c,d$，其中 $\{a\},\{b\}$ 为两个单标签行，$\{c\},\{d\}$ 为两个单标签列。将前两块合并为一行得 $\mathcal R'$，后两块合并为一列得 $\mathcal C'$。

**充分条件。** 若对所有上述划分都有
$$
      Q(\mathcal R',\mathcal C')Q(\mathcal R,\mathcal C)
           \ge Q(\mathcal R',\mathcal C)Q(\mathcal R,\mathcal C'),    \tag{2}
$$
则三分量单位球面模型在任意有限零场铁磁图上任意两键正关联。甚至只需在每一行与每一列交集至多一个标签的情形证明 (2)。下文证明这个归约和两个等价读法，未证明一般的 (2)。

## 一阶幂的二分图

由行与列作二分多重图，每个标签连接它所在的行与列。每条边放权
$$
                    X_{ij}=(1+s_i\cdot s_j)/2 .
$$
在图上只使用 $N=3$。每个顶点取独立均匀单位复自旋量 $v_i\in\mathbb C^2$，由[复自旋量](spinor.md#两组复自旋量)的表示 $X_{ij}=|v_i^*v_j|^2$。在 $(\mathbb C^2)^{\otimes E}$ 上令 $\Pi_H,\Pi_K$ 分别为两个群的置换平均。则配分为
$$
           Z=\frac{\operatorname{tr}(\Pi_H\Pi_K)}
                      {\prod_{B\in\mathcal R\sqcup\mathcal C}(|B|+1)}
            =\frac{Q(\mathcal R,\mathcal C)}
                      {\prod_{B\in\mathcal R\sqcup\mathcal C}(|B|+1)}.
$$
事实上将每行、每列的秩一投影按各自的标签作张积，两份张积相乘取迹就是各边权的积。一个大小 $m$ 的块积分后得到该块对称子空间投影除以 $m+1$，由酉不变性及[对称幂的不可约性](spinor.md#两向量多项式的分解)即可，也可按单项式直接积分。置换作用于二元字串的迹是它固定的字串数，恰为每圈任选一个二元数值，得到 (1)。

用 $o_a,o_b$ 记单标签行对应的两个叶点，$o_c,o_d$ 同理。简记 $C_{ab}=s_{o_a}\cdot s_{o_b}$，$C_{cd}=s_{o_c}\cdot s_{o_d}$。令 $S=(a\,b),T=(c\,d)$，也指作用在张积上的相应互换。对叶点标记一条点积，原来在这两位积分得到的 $I/4$ 变为
$$
        \sum_{k=1}^3\frac{\sigma^k}{6}\otimes\frac{\sigma^k}{6}
                      =\frac{2S-I}{36},
$$
其中 $\sigma^k$ 为 Pauli 矩阵。因为 $\int s^k vv^*d\sigma(s)=\sigma^k/6$，最后的恒等式由两个二元位上直接计算。故须在迹的相应侧乘 $(2S-I)/9$，列侧同理。记
$$
  Q_0=\operatorname{tr}(\Pi_H\Pi_K),\quad
  Q_S=\operatorname{tr}(S\Pi_H\Pi_K),\quad
  Q_T=\operatorname{tr}(\Pi_H\Pi_K T),\quad
  Q_{ST}=\operatorname{tr}(S\Pi_H\Pi_K T).
$$
于是
$$
         \operatorname{Cov}(C_{ab},C_{cd})
              =\frac4{81}\frac{Q_0Q_{ST}-Q_SQ_T}{Q_0^2}.              \tag{3}
$$
合并行对应 $\Pi_H\mapsto(I+S)\Pi_H/2$，合并列对应 $\Pi_K\mapsto\Pi_K(I+T)/2$，因这些标签在原来的相应群中不动。故 (2) 的差为 $(Q_0Q_{ST}-Q_SQ_T)/4$。这给出 (3) 非负与 (2) 的等价性。

## 为什么一阶幂足够

取任意有限零场指数铁磁图以及两条被测点积。若两测量有公共点，可将该点复制为一个新点，以强度 $L$ 连回原点，将第二次测量移到新点。让 $L\to\infty$ 即恢复原读数，因为给定原点后新点依概率趋于原点自旋，且原点的边缘不变。故可按四个不同点处理，常数自环略去。

将第一对点置于列侧、第二对点置于行侧，其他原点任意分侧。原图每条正强度 $J$ 的边用若干条内部互不相交的平行路替换，路径长度 $l$ 依端点同侧或异侧分别取偶或奇，且至少三。每条路边都用 $X$。单路在给定两端方向 $s,t$ 时的有效权为
$$
                    2^{-l}(1+3^{1-l}s\cdot t).
$$
这是逐点用 $\int uu^{\mathsf T}d\sigma(u)=I/3$ 计算得到的。取路径数 $\lfloor J\,3^{l-1}\rfloor$，剔除全局常数后有效权一致趋于 $e^{J s\cdot t}$。同一有限新图中所有这些路径可共用原来的分侧；内部点各自独立新增。这样得到简单二分图，亦允许原测量点孤立。

在第一对原点外各接一个新行叶点，在第二对原点外各接一个新列叶点，仍用单边权 $X$。每个新叶的条件均值为相邻原自旋的三分之一，不改变原图的联合律。故叶点两键协方差恰为该新图中原位置两键协方差的 $1/81$。由 (3) 取约定的极限，得到充分性。反过来，任何通常指数图上的严格反例必产生一列这种简单二分图，使 (2) 的差除以 $Q_0^2$ 有严格负上界。单一固定二分图若有负号，尚不能直接反推通常指数模型的反例。

## 置换的交错读法

现在在 $\sigma\in H,\tau\in K$ 上按 $2^{\#\mathrm{cyc}(\tau\sigma)}$ 倾斜原来均匀律，置 $\pi=\tau\sigma$。记 $A$ 为 $a,b$ 在 $\pi$ 同一圈的事件，$B$ 为 $c,d$ 同圈。用两个额外事件
$$
 \begin{aligned}
  J&=\{a,b\ \text{分属两圈，且}\ c,d\ \text{也各处于这两圈之一，分属不同圈}\},\\
  D&=\{a,b,c,d\ \text{同圈，沿该圈两对标签交错出现}\}.
 \end{aligned}
$$
此时
$$
   \boxed{\quad
     \operatorname{Cov}(C_{ab},C_{cd})
                  =\frac1{27}\big[3\operatorname{Cov}(\mathbf1_A,\mathbf1_B)
                              +\mathbb P(J)-4\mathbb P(D)\big].\quad} \tag{4}
$$
为证此，写 $\Delta_S=2^{\#\mathrm{cyc}(S\pi)-\#\mathrm{cyc}(\pi)}$，同样定义 $\Delta_T,\Delta_{ST}$。迹的循环性、$S$ 与 $\Pi_H$ 交换、$T$ 与 $\Pi_K$ 交换给
$$
       Q_S/Q_0=\mathbb E\Delta_S,\quad
       Q_T/Q_0=\mathbb E\Delta_T,\quad
       Q_{ST}/Q_0=\mathbb E\Delta_{ST}.
$$
具体地，双插入迹中的 $S\sigma\tau T$ 可写为 $\sigma ST\tau$，循环后取 $\pi=\tau\sigma$。换位将同圈拆为两圈或将两圈合为一圈，故 $\Delta_S=(1+3\mathbf1_A)/2$，另一对同理。先用 $T$ 时，它只在 $J$ 上使 $S$ 的两端从不同圈变成同圈，在 $D$ 上使两端从同圈变成不同圈。于是
$$
                  \Delta_{ST}-\Delta_S\Delta_T
                               =\tfrac34\mathbf1_J-3\mathbf1_D.
$$
代入 (3) 即证。只控制非交错的两圈事件还不足以决定一般的符号。

## 二元计数的读法

另令每个标签独立取一个等概率比特。$R$ 记录逐行一的数目，$C$ 记录逐列一的数目。则
$$
            Q(\mathcal R,\mathcal C)
                =\sum_{r,c}
                   \frac{\mathbb P(R=r,C=c)^2}
                        {\mathbb P(R=r)\mathbb P(C=c)} .              \tag{5}
$$
确实 $\Pi_H$ 在字串空间上是给定 $R$ 的条件期望投影，因每个等计数类上群作用传递。$\Pi_K$ 对应 $C$。两个投影乘积的迹是两组归一化指示函数基之间的内积平方和，给出 (5)。求和只取正边缘概率。若令
$$
   N_{rc}=[x^r y^c]\prod_{e\in E}(1+x_{\mathrm{row}(e)}y_{\mathrm{col}(e)}),
$$
(5) 的每项也就是 $N_{rc}^2$ 除以所有行、列各自的二项式系数之积。

故 (2) 只问一个有限二元计数问题。将两个单独的行比特改成仅看它们的和，再对两个不同的列比特作同一操作，问 (5) 是否满足乘法比较。单向合并后 (5) 一定不增，由投影或 Cauchy–Schwarz 即得。两方向的乘法比较尚无一般证明。
