# 接近第一个极点时穿过镜面的整数荷

取[镜面连接](reflection.md)的正时间盒、尺度条件及高斯极限假设。先用对角 $P=\operatorname{diag}(p_i)$、$p_i\le T/X$。有两种试验。

* 给 $x,\vartheta x$ 增加耦合 $2p_x$。在全部新增边的展开中读出有向重数之差 $q_x$。
* 在[精确抽点](conditional.md)的额外前提下，取该文 (3) 的归一荷表。给定点集 $S$ 后读出每对认点的交换荷 $q_x$，未抽到的点取零。

记 $Q=\sum_x q_x$。各位置方向约定相同。按电流展开，这也是原图上从正半边经过分隔面送出的代数净荷，取整体反号不影响分布。严格说可在有限对称自由盒中先读出穿越量，再取盒极限。本文只由有限标签的展开测量 $Q$，不对无限截面直接求无穷和。

## 极点内的整条荷分布

用 $C=\sqrt P G\sqrt P$、$L=\sqrt P M\sqrt P$，要求 $\|C+L\|\le1-\epsilon$。置
$$
  A_\pm=2(I+C\pm L)^{-1}-I,\qquad
  B=A_+^{-1/2}(A_--A_+)A_+^{-1/2}.
$$
由 $0\le L\le C$，有 $A_-\ge A_+>0$，$B$ 非负定。以 $b_j$ 表示 $B$ 的特征值。则两种试验的 $Q$ 均在总变差下趋近整数概率
$$
        \boxed{\quad Q_G=\sum_j (N_j-N_j'),\qquad
          \mathbb E e^{i\varphi Q_G}
               =\prod_j (1+b_j\sin^2(\varphi/2))^{-1} .\quad}       \tag{1}
$$
全部 $N_j,N_j'$ 独立，每个支持在非负整数上，成对服从同一个均值为 $(\sqrt{1+b_j}-1)/2$ 的几何分布。第二种试验的结论对点集依概率成立，按 $Z_\vartheta(S)$ 倾斜后联合取样也成立。$Q_G$ 对两种试验都只用确定的概率表。

证明中先看弱连接。由[重数总变差](reflection.md)只须求高斯特征函数。在两半边上取
$$
      H=\begin{pmatrix}C&L\\L&C\end{pmatrix},\qquad
      T_\varphi=\begin{pmatrix}0&e^{i\varphi} I\\
                            e^{-i\varphi} I&0\end{pmatrix}.
$$
高斯配分为 $\det(I-T_\varphi H)^{-1}$。写 $E=(I+T_\varphi)/2$，有
$$
    I-T_\varphi H=
       \big[(I-E)+E(I-H)(I+H)^{-1}\big] (I+H).
$$
左因子行列式只取决于 $(I-H)(I+H)^{-1}$ 在 $E$ 值域的压缩。后者在未转角的和差基分别为 $A_+,A_-$，压缩到 $\{(e^{i\varphi}v,v)/\sqrt2\}$ 就是
$\cos^2(\varphi/2)A_++\sin^2(\varphi/2)A_-$。取零角行列式与它的比值即得 (1)。几何差的特征函数由几何级数直接算出。

精确认点时，由[抽点证明](conditional.md#从弱边恢复精确角)可先换成高斯圈，代价为依概率趋零的总变差。$H$ 的两个核改成 $W=G_{SS}-I$ 及 $U=M_{SS}$。此时无需两侧有半正定协方差，只须 $\|W+U\|\le\rho<1$ 即有收敛的圈迹展开。对每个固定 $k$，展开 $\operatorname{tr}((T_\varphi H)^k)$，固定每一步的层号后取空间迹。由[闭步行重合计数](../posterior/subgraph.md#随机矩阵的迹)，它与确定概率表时的差为 $o_{\mathbb P}(1)$，一致于 $\varphi$。具体地，每条边取 $G$ 或 $M$，取模后均受 $G+M$ 控制，非单圈的期望与方差界完全相同，对角恢复按[抽点的两核估计](conditional.md#同一图上的认点)。固定次数只有有限个相位系数，四次及更高的绝对尾由 $(W+U)$ 的四次迹和谱隙控制。因此两个特征函数在实角上一致接近。由 $\sum b_j\le C_\epsilon\operatorname{tr}L=O(1)$，(1) 的方差一致有界。对固定有限整数集作 Fourier 反演，再扩大集合，给出总变差收敛。最后一项倾斜用[条件平方积分 (1)](conditional.md)。

## 逼近极点

在一个固定非空开长方体内取常数
$$
                 p_i=\frac{1-\epsilon}{\|G+M\|},
                \qquad 0<\epsilon<1/2 .
$$
在 $(1-\epsilon)^{-1}(C+L)$ 上取正单位首向量 $v$，置
$$
     b_*(R,\epsilon)=\frac{2-\epsilon}{\epsilon}\,
                               v^{\mathsf T} A_- v .
$$
有 $b_*\asymp\epsilon^{-1}$。先按任意固定 $\epsilon$ 放大 $R$，再令 $\epsilon\downarrow0$，得到
$$
           \boxed{\quad
           2Q/\sqrt{b_*}\quad\Longrightarrow\quad
                   \tfrac12 e^{-|u|}\,du .
                   \quad}                                         \tag{2}
$$
这里双重极限指用有界连续测试时，误差绝对值的 $R$ 上极限随 $\epsilon\downarrow0$ 趋零。第二种试验可按集合取概率，或按联合律取期望。

核对谱隙和系数。由[宏观位置比较](link.md#高斯匹配和圈)，整个盒上 $G_{ij},M_{ij}\ge c X/R^3$，$M_{ij}\le C' X/R^3$，$\|G+M\|\asymp X$。写 $D=(G+M)/\|G+M\|$。$D^3$ 的全部元素为 $O(R^{-3})$，用三重卷积的 $L^{3/2}$ 界。因此 $v_i\asymp R^{-3/2}$，上界从 $D^3 v=v$ 得到，下界用 $Dv=v$ 和 $\sum v_i\gtrsim R^{3/2}$。随机矩阵 $D_{ij}v_j/v_i$ 每一项至少 $c'R^{-3}$，减去一个固定常数倍的均匀矩阵后，剩余行和小于固定的 $1$。作用于振幅差 $\max f-\min f$ 即得次大特征值有一致间隙。又 $G-M$ 逐项非负，由[折叠](../../sector/fold.md)即知。拿 $v$ 测试逐行上界，得 $(C-L)v\le(1-c'')v$，故 $A_-\ge c''' I$。

于是 $A_+$ 在 $v$ 上的特征值为 $\epsilon/(2-\epsilon)$，其余方向有正下界。$A_--A_+\ge0$ 的迹由 $\operatorname{tr} L=O(1)$ 控制。在 $v$ 方向，$B$ 的压缩为 $b_*-1$，其余正交补上的压缩迹有一致上界。因此最大的 $b_j$ 是 $b_*+O(1)$，其余之和为 $O(1)$。代入 (1) 的 $\varphi=2t/\sqrt{b_*}$，得到极限特征函数 $(1+t^2)^{-1}$。极限有连续密度，故在此迭代极限下任意固定有限荷区间的质量也趋零。

以上用的是有限窗口内新加的镜像连接，周围仍为原临界全空间。与[立方环面的绕数](../../continuity/winding.md)有不同的接缝几何。若能对上述任一种试验在任意小固定 $\epsilon$ 上留住一致正的有界荷概率，即与 (2) 矛盾。尚未得到这一步。
