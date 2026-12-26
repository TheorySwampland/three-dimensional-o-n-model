# 给定一列旧报告的局部删步

**研究推导，待复核。** 在[高斯槽](../onset/score.md)中，通过一个已被禁止的报告连接两侧。把外侧高斯变量全部积分掉，只留下沿这一列的平方长度。它的权重对数凹，故可将它与接下来要禁止的报告一起作 Gram 积分。这样回归用的系数不依赖先前报告的取值。应用见[树上支撑的报告](support.md)。

## 删步的接口

固定整数 $N\ge3$，取有限槽集 $I$。给实矩阵 $W\ge0$ 和常数 $c_i>0$，令 $\alpha=N/2$，
$$
        A=WW^\top,\qquad G=A+\operatorname{diag}(c_i/\alpha).
$$
用[简单路和 (1)](../onset/slot.md#两种开路权)的 $H(C)$，每一条开路只使用 $C$ 的步，余下置换的权始终用 $G$。记 $J$ 为 $W$ 的报告列集。已经禁止的列集为 $B\subset J$，即当前读数是
$$
               H_0=H(W_{J\setminus B}W_{J\setminus B}^\top).
$$
下标集作列限制。称一批槽 $D\subset I$ 可分离，如果每根未禁列只在 $D$ 或只在外部有非零行。这时 $H_0$ 不含跨越两侧的项。假设下列条件成立。

1. $D$ 中各行只用到至多一根已禁列 $p$，此列可以同时作用于外部。
2. 要再禁 $k\ge1$ 根仅作用在 $D$ 的新列，记成矩阵 $U$，取
   $$
       k\le N-1\quad\text{若无旧列},\qquad
       k\le\max(1,N-3)\quad\text{若有一根旧列}.
   $$
3. 在 $D$ 中可分成若干块 $D_l$，使其余未禁列均只作用于一块。在每块上存在非负列 $u_l$，一数 $a_l\ge0$ 和一个 $k$ 维列 $v_l\ge0$，使旧列的限制为 $a_l u_l$，新增列的限制合成 $u_l v_l^\top$。无旧列时 $a_l=0$。

以 $H_1$ 表再禁 $U$ 以后所得矩阵。则
$$
 \boxed{\quad
 H_1\succeq H_0-H_0U(I+U^\top H_0U)^{-1}U^\top H_0 .
       \quad}                                                      \tag{1}
$$
这里两侧均在 $I$ 上，外部块完全相等。证明还给出 $H_0$ 在 $D$ 上正定。没有规定外部已经禁止多少列，也没有单独计入旧列的更新成本。第一个条件说的是任何一根旧列若在 $D$ 上非零就必须是 $p$。

## 一个矩阵权

以 $Y$ 表 $k\times N$ 份新报告，按行看作向量。若有旧列，记其 $N$ 维向量为 $X$。置
$$
       S=\frac12\binom{X^\top}{Y}\begin{pmatrix}X&Y^\top\end{pmatrix}
          =\begin{pmatrix} s&b^\top\\ b&T\end{pmatrix},
            \qquad Q=T-bb^\top/s.
$$
无旧列时只用 $S=T=Q$。在 $S\succ0$ 上考虑概率密度
$$
         e^{-L(S)}\det(S)^\nu,\qquad
        \nu=(N-\dim S-1)/2 ,
$$
相对于实对称矩阵的 Lebesgue 测度，$L$ 光滑凸，$\dim S$ 为矩阵阶数。

沿用[有实场的矩阵加权方差 (2)](background.md#加权方差式)，在本节的条件下也有
$$
     \min_h\mathbb E |m-h|_Q^2
         \le\mathbb E\operatorname{tr}
                          (Q m'(L'')^{-1}(m')^\top)                 \tag{2}
$$
对光滑列函数 $m$ 成立，$h$ 必须是确定列。在光滑凸紧子域上先假设 $L''\succ0$，用于半正定势时先加小正二次型并穷竭。

无旧列即[仿射矩阵权 (2)](../continuation/ising/gram.md#一个矩阵加权的方差界)。有旧列时，取对称矩阵空间正交基，偏导用下标。在该加权 Neumann 证明中，额外需要验证的是对任意列 $p_i$，
$$
    \sum_{i,j}\Big[
       \nu(-\log\det S)_{ij}\,p_i^\top Qp_j-
                                   p_i^\top Q_{ij}p_j\Big]\ge0 .
$$
事实上这是交换子公式中除去 $L''$ 及非负平方后的剩余项。取方向 $l$，记 $d_l=(b'[l]-b s'[l]/s)/\sqrt s$，则
$$
 Q''[i,j]=-d_i d_j^\top-d_j d_i^\top,\qquad
  (-\log\det S)''[l,l]=
    (s'[l]/s)^2+\|Q^{-1/2}Q'[l]Q^{-1/2}\|_{\rm HS}^2+
                                       2|d_l|_{Q^{-1}}^2 .
$$
后式只须用 $\det S=s\det Q$。令 $M=\sum_i Q^{1/2}p_i d_i^\top Q^{-1/2}$，所需和至少为
$$
            2\nu\|M\|_{\rm HS}^2+
                   (\operatorname{tr}M)^2+\operatorname{tr}(M^2).
$$
当 $\nu\ge1/2$ 或 $k=1$ 时非负，证明 (2)。

## 积分掉外部

为 $W$ 每一列取独立标准 $N$ 维高斯，组成矩阵 $\mathcal Y$。以
$$
              \prod_{i\in I}\left(c_i+\tfrac12
                       |(W\mathcal Y)_i|^2\right)
$$
重权归一。若共有一根旧报告，在它以外，$D$ 和外部所用的所有高斯变量都不交。把外部积分掉后，除原来的高斯密度外得到一个只依赖 $s$ 的正因子 $P_*(s)$。这里必须积分**所有**外部列，包括外部此前禁止的列，因为计算的是真空。

记 $\Gamma_C=Z(I-CZ)^{-1}$，$Z$ 是形式对角变量。在一块 $D_l$ 上，令 $C$ 为除 $p,U$ 以外的剩余报告列的 Gram 阵，$u=u_l$。以下 $[\cdot]$ 表取每一槽的变量恰好一次。对块内实列 $f_l$ 置
$$
   P_l(x,h)=\left[
      \det(I-CZ)^{-\alpha}
       \exp\left\{\sum_i c_i Z_{ii}+
                            (x u+h f_l)^\top\Gamma_C u\right\}
                                    \right].
$$
于 $h=0$ 它是该块在实位移 $u_i w$、$|w|^2/2=x$ 时的配分。外部的 $P_*$ 也具有相同形式，以 $p$ 在外部的限制作 $u$，剩下所有列构成 $C$。于是 $P_*(s)$ 在 $s>0$ 对数凹，且对
$$
     r_l=\partial_h\log P_l,\qquad D_l'=-\partial_h^2\log P_l,\qquad
     A_l=-\partial_x^2\log P_l
$$
有
$$
          D_l',A_l\ge0,\qquad (\partial_x r_l)^2\le A_l D_l' .
$$
以上求值于 $h=0$。这是[底图上的单侧稳定性 (2)](direction.md#底图上的多项式)，令实位移为零，取仿射截面的两个实方向 $u,f_l$。它使用剩余各列非负。若 $u$ 有零元，先正则化后取限。由于 $c_i>0$ 保证配分有正下界，在 $x=0$ 也可连续读取。

因此当前局部 Gram 阵 $S$ 的边缘密度具有 (2) 中的形式，其中
$$
      L(S)=\operatorname{tr} S-\log P_*(s)
               -\sum_l\log P_l(x_l,0)+\mathrm{const},\qquad
       x_l=\begin{pmatrix}a_l\\v_l\end{pmatrix}^{\!\top}
                      S\begin{pmatrix}a_l\\v_l\end{pmatrix}.
$$
这是固定 $X,Y$ 积掉其余各列后用实高斯 Gram 密度。无旧列时去掉 $P_*$ 和 $a_l$。令 $m=\sum_l r_l v_l$，由
$L''\succeq\sum_l A_l\nabla x_l\nabla x_l^\top$ 及 (2)，得到
$$
   \min_h\mathbb E |m-h|_Q^2
                         \le\mathbb E\sum_l D_l' v_l^\top Qv_l .
                                                                       \tag{3}
$$
具体将 $Q^{1/2}m'$ 分成列为 $Q^{1/2}v_l(\partial_x r_l)/\sqrt{A_l}$ 的矩阵和行为 $\sqrt{A_l}(\nabla x_l)^\top$ 的矩阵的乘积，零分母列取零。后一矩阵的 Gram 阵由 $L''$ 支配。可先在 $\operatorname{tr} S+\operatorname{tr} S^{-1}$ 的大子水平集上加 $\epsilon\operatorname{tr}S^2$，让 $\epsilon$ 下降到零再穷竭。配分及导数是多项式，分母有正下界，且 $0\prec Q\preceq T$，故所需积分均有极限，最优列由 $\mathbb E Q$ 的逆连续给出。

## 两套开路

有旧列时在 $X^\perp$ 中选一根单位轴 $e$，令 $d=N-1$。无旧列时任取固定单位轴，令 $d=N$。写 $z=Ye$，则
$$
                 \mathbb E[zz^\top\mid S]=2Q/d .
$$
这是因为给定 $S,X$ 后 $Y$ 在 $X^\perp$ 上的投影在共同正交旋转下不变。取支于 $D$ 的实列 $f$，在槽 $i$ 的 $W\mathcal Y$ 上另加位移 $t f_i e$，记固定 $X,Y$、积分其余各列后 $D$ 内的配分为 $F(t)$。以下导数均在 $t=0$，并且 $e$ 不依赖 $Y$。直接求导有
$$
       \frac{F'}F=m^\top z,\qquad
       \frac{F''}F=J+(m^\top z)^2-\sum_l D_l'(v_l^\top z)^2 ,
                                                                     \tag{4}
$$
其中 $J$ 是各块按当前位移作真空、只准剩余列作步的直接开路权，测试列为 $f$。确实第 $l$ 块的高斯配方在上式 $P_l$ 的指数内另有
$$
           t(v_l^\top z) f_l^\top\Gamma_C u_l
                              +\tfrac12 t^2 f_l^\top\Gamma_C f_l .
$$
一次项即以 $t(v_l^\top z)$ 作 $h$，二次项给 $J$。平均 $J$ 时配分分母消去，所有高斯积分恢复原真空，故 $\mathbb E J=H_1(f,f)$。

相反，先对 $Y$ 积分后才取二阶导数，开路上可以使用 $U$。因为 $e$ 与旧报告垂直，位移和旧报告的交叉项为零，剩下的二次项用 $\Gamma_{C_0}$，其中 $C_0$ 是 $D$ 上全部未禁列的 Gram 阵，包括 $U$。故
$$
                  \mathbb E(F''/F)=H_0(f,f).
$$
这一公式也表明 $H_0$ 在 $D$ 上正定。固定旧报告，积分前直接对乘积取二阶导数，所得对数二阶项与一阶项平方合在一起，为 $f$ 与各行 $e$ 分量除以本行因子的内积平方，另加对角修正。对角修正第 $i$ 项是
$$
  \mathbb E\left[\frac1{q_i}-
                   \frac{((W\mathcal Y)_i\cdot e)^2}{q_i^2}\right],
                   \qquad q_i=c_i+|(W\mathcal Y)_i|^2/2 .
$$
旋转平均后第二项至多为 $2\mathbb E[(q_i-c_i)/q_i^2]/d$，严格小于第一项。

最后在 $z$ 的标准高斯参考下分部。沿 $z$ 平移 $h$ 等于把槽位移改为 $(Uh)_i e$，故
$$
   \mathbb E[z F'/F]=U^\top H_0 f,\qquad
   \mathbb E zz^\top= I+U^\top H_0 U .
$$
于是
$$
 \begin{aligned}
  & H_0(f,f)-f^\top H_0U(I+U^\top H_0 U)^{-1}U^\top H_0f\\
  &\quad = H_1(f,f)
        +\frac2d\left(\min_h\mathbb E |m-h|_Q^2
                            -\mathbb E\sum_l D_l' v_l^\top Qv_l\right)
       \ \le\ H_1(f,f).
 \end{aligned}
$$
结合 (3) 即证 (1)。若只固定旧报告后逐次作一次带场比较，优化列可以依赖旧报告，不能直接得到这里的常列。
