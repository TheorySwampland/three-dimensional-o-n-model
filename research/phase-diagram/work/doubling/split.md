# 两种颜色之差控制冻结二次型的指数矩

研究推导，待复核。有限零场铁磁单位球面图，$2\le N\le4$。取 $k=1$ 或 $2$，$k\le N$。固定一张 $k$ 维平面 $P$ 及其中的单位轴 $X$。以 $\mathcal R$ 记所有 $r_i=|\Pi_P s_i|$ 的表，$X_i=X\cdot s_i$，$\mu$ 为自旋律，$G_{ij}=\mu(X_i X_j)$。取任意实对称、逐项非负矩阵 $A$，令
$$
  Z_X=X^{\mathsf T} A X,\qquad L=\mu(Z_X\mid\mathcal R),
              \qquad H=G^{1/2} A G^{1/2}.
$$
这里矩阵式中的 $X$ 是单轴自旋表。则有绝对常数 $c,C>0$ 使
$$
       \boxed{\qquad
         \log\mu\exp\{t(L-\mu L)\}
                   \le C t^2\|H\|_{\rm HS}^2
                           \qquad (|t|\,\|H\|\le c).
        \qquad}                                                       \tag{1}
$$
右边用完整真实二点，不用最坏环境的算子范数。对同一记录中的任意子信息成立。$k=1$ 时可另给全部垂直投影，$k=2$ 时可另给全部平面外投影，有限图上这些信息不改变相应的条件均值。

## 分量配对与指数矩

下述分量不等式也见 [Qiu，§7.1 式 (30)](https://arxiv.org/pdf/2612.26587v1#page=25) 与[分量比较](../../../ising-to-o-n/work/os/cluster.md#分量不等式)。只在两块各为一或二维时使用。取任意两正交轴 $U,V$，把它们分别放到这样的两块内。给定第一块的半径表，第二块半径也确定，两套方向独立。半径平方律满足格条件，因为两套方向配分关于各自长度的对数异点混合偏导数由 Griffiths 或圆周 Ginibre 非负，第二块同时反向仍保留。每一块中某根轴的分量任意乘积的条件均值非负，且随该块半径逐点不减。对圆周这用余弦的乘积是非负系数的整数荷余弦和。因此对任意两份有标号点列 $D,E$，
$$
                0\le\mu(U_D V_E)\le\mu U_D\,\mu V_E .
$$
取某一标签 $i\in D$，共同旋转 $V_i U_{D\setminus i}$ 后取导，得
$$
       \mu U_D=\sum_{j\in D\setminus i}\mu(V_iV_j U_{D\setminus\{i,j\}})
                     \le\sum_{j\in D\setminus i}G_{ij}\mu U_{D\setminus\{i,j\}} .
$$
递推即给每一色的 Wick 配对上界。

现在取 $Y\perp X$，$U=(X+Y)/\sqrt2$、$V=(X-Y)/\sqrt2$。令 $g,g'$ 为两张独立的协方差 $G$ 的实中心高斯表。因
$Z_X-Z_Y=2U^\mathsf T A V$，用刚证的两色 Wick 上界逐项控制偶矩，奇矩为零，得
$$
 \begin{aligned}
          \mu e^{t(Z_X-Z_Y)}
             &\le\mathbb E e^{2t g^\mathsf T A g'}
               =\det(I-4t^2 H^2)^{-1/2}\\
             &\le\exp(C t^2\|H\|_{\rm HS}^2)
                                        \qquad (|t|\|H\|\le1/4).
 \end{aligned}                                                       \tag{2}
$$
不要求 $A$ 半正定。逐项非负在配对计数处使用。

## 先对两块，再对一块中的两根轴

当 $1\le N-k\le2$，取 $Y\in P^\perp$。$L$ 随第一块半径逐点不减，$L'=\mu(Z_Y\mid\mathcal R)$ 逐点不增。又 $\mu L=\mu L'$。故对任意实 $t$，
$$
    \mu e^{t(L-\mu L)}
     \le\mu e^{tL}\,\mu e^{-t L'}
     \le\mu e^{t(L-L')}
     \le\mu e^{t(Z_X-Z_Y)} .
$$
依次用 Jensen、格条件、条件 Jensen。结合 (2) 得 (1)。$k=N=2$ 时 $L$ 为常数。

只剩 $N=4,k=1$。取 $Y\perp X$，令 $\mathcal B$ 为 $X,Y$ 平面的半径表，$B=\mu(Z_X\mid\mathcal B)=\mu(Z_Y\mid\mathcal B)$。已知 (1) 对 $B$ 成立。给定 $\mathcal B$ 后，$L$ 仍是给定 $|X|$ 表的符号二点加权和，因为给定 $|X|$ 后该符号模型不读其它分量。记 $L_Y$ 为 $|Y|$ 的同一量。在条件圆周模型中再对两幅度使用一次刚才的不等式，
$$
     \mu(e^{t(L-B)}\mid\mathcal B)
         \le\mu(e^{t(L-L_Y)}\mid\mathcal B)
         \le\mu(e^{t(Z_X-Z_Y)}\mid\mathcal B).
$$
于是按 Cauchy–Schwarz，
$$
      \mu e^{t(L-\mu L)}
       \le\big(\mu e^{2t(B-\mu B)}\big)^{1/2}
                         \big(\mu e^{2t(Z_X-Z_Y)}\big)^{1/2}.
$$
再次使用 (2) 得 (1)。这一步没有在三分量的补空间上使用 Ginibre。

## 温度固定后的局部极限

若 $A$ 支在固定有限位置表，且全自旋律是上述零场图的局部弱极限，则 (1) 对该极限中给定整张记录的条件期望仍成立。事实上先只给定有限个投影，用 Jensen；或对只读有限投影的连续实 $B$ 用
$\exp x\ge e^B(1+x-B)$。将 $x=t(L-\mu L)$ 代入，线性项可换回 $t(Z_X-\mu Z_X)$，故右侧在局部极限中可传。再在极限律中令 $B$ 逼近对应的全记录条件对数读数，先限于有限个投影，再用有界鞅收敛。整个证明均可在给定平面外全部投影时使用。它也适用于不随自旋改变的有限附加系数。

对照[有序点的多尺度交矩](tower.md)，此处两块的比较不需要假定高斯极限，在 $N>4$ 时尚无上面证明所需的两块输入。

## 完整二次型和任意记录

式 (1) 实际适用于 $L=Z_X$ 和任意信息 $\mathcal F$ 的 $L=\mu(Z_X\mid\mathcal F)$。为见此点，在上文一轴结论中把轴换成 $Y\perp X$，写 $L_Y=\mu(Z_Y\mid(|Y_i|)_i)$。因为 $Y$ 符号给定其余分量后仍只读自身振幅，给定 $X$ 表及全部绝对值后 $Z_Y$ 的条件均值仍是 $L_Y$。因此
$$
  \begin{aligned}
      \mu e^{t(Z_X-\mu Z_X)}
       &\le \big(\mu e^{2t(Z_X-L_Y)}\big)^{1/2}
                         \big(\mu e^{2t(L_Y-\mu L_Y)}\big)^{1/2}\\
       &\le \big(\mu e^{2t(Z_X-Z_Y)}\big)^{1/2}
                         \big(\mu e^{2t(L_Y-\mu L_Y)}\big)^{1/2}.
  \end{aligned}
$$
用 (1) 的一轴情形和 (2) 即够。再用条件 Jensen，$\mathcal F$ 不必只读自旋，也可加辅助抽样。可先传递完整二次型，再条件化。

若 $A$ 有符号，按矩阵元取正负部分再用一次 Cauchy–Schwarz，(1) 仍可用 $H=G^{1/2}|A|G^{1/2}$，这里 $|A|$ 逐项取模。确实对任一逐项介于零和 $|A|$ 间的对称矩阵 $B$，
$\operatorname{tr}((GB)^{2m})\le\operatorname{tr}((G|A|)^{2m})$。取 $m=1$ 或取 $2m$ 次根送 $m\to\infty$，分别给两个范数的比较。对 XY 另可用[双副本消去 (1)](../../../ising-to-o-n/work/xy-cft/concentration/parity.md#双副本差)或[和差变量的两份配对 (2)](../../../ising-to-o-n/work/xy-cft/separated/tree.md#先指定符号再作两份配对)直接处理。上面用两根真实色轴，避免在 $N=3,4$ 上要求两份球面副本的同类矩不等式。
