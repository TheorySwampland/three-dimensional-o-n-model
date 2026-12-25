# 向矩阵的一侧添入低阶张量

**研究推导，待复核。** 本页给出以观察时刻为行变量的三个矩阵估计，供两侧同时作[三阶校正](change.md)时使用。一侧添加新张量的运算不同于在普通向量上作张量积，尤其要区分添入观察噪声的行侧和列侧。

## 设置

令 $i$ 是放在同一 Hilbert 空间 $\mathcal E=L^2(di)$ 上的观察行，允许包括时间及噪声编号。记 $k_i$ 为另一个空间 $\mathcal A$ 上的向量，将 $f\mapsto (\langle k_i,f\rangle)_i$ 记作 $K$。矩阵 $G_i:\mathcal Y\to\mathcal X$ 只要求可测。先在有限维证明，所用常数与维数无关。写 $\|\cdot\|_b$ 表 Schatten $S_b$ 范数，算子范数写成 $\|\cdot\|_\infty$。均取实数。

用 $E_t$ 在 $\mathcal A$ 上给出互相正交的分块投影，用 $P_t$ 在 $\mathcal X$ 上、$Q_t$ 在 $\mathcal Y$ 上同样分块。四周的端点截断已计入矩阵。以下允许仅取一个块并把投影全取恒等。记 $K_t=K E_t$。要令两个指定位置落在相同或相邻的法向区间时，按两位置分别所在区间的编号差拆成有界份，每份就是这样的投影。

实际使用的一份结构为
$$
        G_i=\begin{pmatrix}0&1\end{pmatrix}
                  A_i\begin{pmatrix}1\\0\end{pmatrix},
       \qquad
          0\preccurlyeq A_i\preccurlyeq
                 \begin{pmatrix}C_{\mathcal Y}&0\\0&C_{\mathcal X}\end{pmatrix}
$$
于 $\mathcal Y\oplus\mathcal X$ 上。也允许先只知两个对角块分别由 $C_{\mathcal Y},C_{\mathcal X}$ 支配，因交叉块的 Cauchy 不等式，整个上界至多多出因子二。令
$$
       B=\sup_i\|G_i\|_4,\qquad
       B_t^{\rm l}=\sup_i\|P_tG_i\|_4,\qquad
       B_t^{\rm r}=\sup_i\|G_iQ_t\|_4 .
$$
在上述结构下有
$$
 \boxed{\quad
       B+\|B^{\rm l}\|_{\ell^8}+\|B^{\rm r}\|_{\ell^8}
                  \le C\|C_{\mathcal X}\|_4^{1/2}
                            \|C_{\mathcal Y}\|_4^{1/2}.
         \quad}                                                     \tag{1}
$$
确实 $G_i$ 可以写为 $C_{\mathcal X}^{1/2} U_i C_{\mathcal Y}^{1/2}$，中间矩阵算子范数至多一。这由双线性型的界给出，先定义在两边平方根的像空间上。故 $(B_t^{\rm l})^2\le\|P_t C_{\mathcal X} P_t\|_4\|C_{\mathcal Y}\|_4$，再用[按块求和](pinch.md#记号)，另一侧相同。

## 观察行在添入张量的另一侧

定义 $\mathcal A\otimes\mathcal Y\to\mathcal E\otimes\mathcal X$ 的核
$$
            H(i,x;a,y)=\sum_t (E_t k_i)(a)(G_i Q_t)(x,y).
$$
只须 $K\in S_4$，就有
$$
 \boxed{\qquad
         \|H\|_4^4\le
                B^2\sum_t\|K_t\|_4^4(B_t^{\rm r})^2 .
          \qquad}                                                  \tag{2}
$$
特别，无区间条件时至多付 $\|K\|_4 B$。加上区间条件以后可以用
$\mathcal J_q(K) B$，也可以用
$\|K\|_4(B\max_t B_t^{\rm r})^{1/2}$。这里 $\mathcal J_q$ 对已经把相位、噪声坐标堆成行的算子使用，因此受[相位积分后的范数](pinch.md#记号)控制。

为证明 (2)，令
$$
    A_t=K_tK_t^*,\qquad
    b_{i,t,r}=\|Q_t G_i^*G_i Q_r\|_2 .
$$
$HH^*$ 的 $(i,l)$ 块为 $\sum_t A_t(i,l) G_i Q_t G_l^*$。展开平方迹并用 Hilbert–Schmidt 内积的 Cauchy 不等式，得
$$
 \begin{aligned}
    \|H\|_4^4
       &\le\iint\sum_{t,r}|A_t(i,l) A_r(i,l)|
                                  b_{i,t,r} b_{l,t,r}\,di\,dl\\
       &\le\iint\sum_{t,r} A_t(i,l)^2 b_{i,t,r}^2\,di\,dl .
 \end{aligned}
$$

次行把 $(i,t)$ 和 $(l,r)$ 对换，两份交叉收益相同。最后
$$
        \sum_r b_{i,t,r}^2
                 \le\|Q_tG_i^*G_i\|_2^2
                 \le (B_t^{\rm r})^2 B^2 .
$$
代入即得。

## 观察行与添入张量在同侧

定义 $\mathcal Y\to\mathcal E\otimes\mathcal A\otimes\mathcal X$ 的核
$$
            H(i,a,x;y)=\sum_t (E_t k_i)(a)(P_t G_i)(x,y).
$$
此处用 $K\in S_2$。按 $H^* H$ 的表达式，
$$
 \boxed{\quad
       \|H\|_4^2
             \le\sum_t \|K_t\|_2^2(B_t^{\rm l})^2
             \le\min\left\{\|K\|_2^2\max_t (B_t^{\rm l})^2,\,
                \|K\|_2^{3/2}\big(\max_t\|K_t\|_2\big)^{1/2}
                                        \|B^{\rm l}\|_{\ell^8}^2\right\}.
             \quad}                                                \tag{3}
$$
确实先对每个 $(i,t)$ 上的非负矩阵
$\|E_tk_i\|^2 G_i^* P_t G_i$ 求 $S_2$ 范数，再作积分。最后一份用 Hölder 及
$\|(d_t)\|_{\ell^{8/3}}\le\|(d_t)\|_{\ell^2}^{3/4}\|(d_t)\|_{\ell^\infty}^{1/4}$。
在 (2)、(3) 中不要求把随 $i$ 变化的张量逐元取绝对值。

## 与一份已有的噪声矩阵收缩

此时给定 $H:\mathcal Y\to\mathcal E\otimes\mathcal X$。在观察行上用 $J_s$ 表时刻不超过 $s$ 的投影，并延拓到其它空间。取
$$
      Z_s=\sum_t
        (K_t^*\otimes P_t)J_s H,\qquad
          H_t=(1\otimes P_t)H .
$$
对每一族矩阵 $Z_s$，记 $\mathscr N(Z)$ 为分解为 $X^* J_s V$ 所需的费用 $\|X\|_\infty\|V\|_4$。若有多项分解，取费用之和的下确界，允许在行空间添上辅助分量。此费用的用途在于[所有前缀的共同上界 (5)](dominance.md#两个不同范数的因子)，同时可把任一侧再乘一个固定收缩。取一块时显然至多为 $\|K\|_4\|H\|_4$。一般情形有
$$
 \boxed{\qquad
      \mathscr N(Z)\le
      \min\left\{\big(\max_t\|K_t\|_4\big)\|H\|_4,\,
                     \|K\|_4
                         \left(\|H\|_4\max_t\|H_t\|_4\right)^{1/2}
              \right\}.
        \qquad}                                                    \tag{4}
$$
确实 $X^*=\sum K_t^*\otimes P_t$ 为分块算子，第一份估计直接得到。第二份估计改把各块除以 $a_t=\|K_t\|_4$，为零的块略去。将 $a_t$ 乘入相应的 $H_t$ 得到 $V$。

在平方迹展开时用 $2a_t^2a_r^2\le a_t^4+a_r^4$，得到
$$
      \|V\|_4^4
           \le\sum_t a_t^4\operatorname{tr}
                     \left(H_t^*H_t\sum_r H_r^*H_r\right)
           \le \|K\|_4^4\max_t\|H_t\|_4^2\|H\|_4^2 .
$$
这就是 (4)。若将 $\mathcal X$ 中各元再按标号区分，$P_t$ 只读其中一枚指定的标号即可。

## 两份低阶张量同时添入

再取一份低阶张量 $l_i$，对应矩阵 $L$。取与上节相同的前缀，
$$
         Z_s f=\int_{i\le s}\sum_t
                     E_t k_i\otimes l_i\otimes P_tG_i f\,di.
$$
其中 $i\le s$ 只比较时刻，不比较噪声编号。则
$$
       \boxed{\qquad
           \mathscr N(Z)\le \|L\|_4\left(
                         \sum_t\|K_t\|_4^2(B_t^{\rm l})^2
                                  \right)^{1/2}.
             \qquad}                                               \tag{5}
$$

为此记 $v_{i,t}=E_t k_i\otimes l_i$，并取
$$
       b_{i,t}^2=\int |\langle v_{i,t},v_{i',t}\rangle|\,di'.
$$
于是
$$
       \int b_{i,t}^2\,di
                     \le\|K_tK_t^*\|_2\|LL^*\|_2
                     =\|K_t\|_4^2\|L\|_4^2 .
$$
映射 $(f_{i,t})\mapsto\sum_t\int (v_{i,t}/b_{i,t})\otimes f_{i,t}\,di$ 是收缩。确实不同 $t$ 的像正交，同一块的平方直接以
$2\|f_i\|\|f_{i'}\|/(b_i b_{i'})\le\|f_i\|^2/b_i^2+\|f_{i'}\|^2/b_{i'}^2$ 控制。零分母取零，在有限维可从矩阵 $v_{i,t}$ 的二阶矩看出这只去掉了几乎处处为零的部分。将此收缩用作 $X^*$。余下的 $V$ 有行块 $b_{i,t}P_tG_i$，故
$$
         \|V\|_4^2
             \le\sum_t\int b_{i,t}^2\|P_tG_i\|_4^2\,di,
$$
证明 (5)。

特别，若能令 $K$ 为 Hilbert–Schmidt 范数受控的因子，(5) 中根号下的部分可直接调用 (3) 右边。对两份都来自三阶核的情形，还需要一份稍强的静态界。

### 三阶静态部分

令 $K$ 为[零场核 (2)](pinch.md#零场)中的 $b=3$ 展开，预先将任意一枚自由槽限制到 $I$，$K_t$ 再给任意一枚自由槽相对宽度 $q$ 的分块限制。两种限制可以在同一槽上，也可只用分块限制并置 $w(I)=1$。那么
$$
            \|K_t\|_4
              \lesssim v^{1/100}\,w(I)^{1/100}\,q^{0.45}.             \tag{6}
$$
首先，限制到任一宽度 $q$ 的区间，单独已有 $\|K_t\|_4\lesssim q^{0.49}$。确实按直径 $z$ 分档，$z\ge q$ 时用同一页的整体平移计数及[薄层界 (4)](bulk.md#低阶核)，每档的 Hilbert–Schmidt 范数至多 $C q^{1/2} z^{-0.001}$。$z<q$ 时全部槽都在宽度 $O(q)$ 的同一层内，直接对该部分用[薄层界 (5)](bulk.md#低阶核)。两者合计足够。对 $w(I)$ 同理，再与 $C v^{0.99}$ 作几何平均，即证 (6)。

实际堆行时，$i$ 包括相位和活动坐标。可多乘速率平方根、停时指示以及列的各自终点尚未结束的指示。对每个相位下的矩阵逐项用非负静态核支配，再对相位积分，其 $S_4$ 范数仍满足 (6)。列附带独立终点时，积分用对应的概率测度。

于是 (5) 的根号下可用 (1) 与
$$
       \sum_t\|K_t\|_4^2(B_t^{\rm l})^2
              \le C v^{1/50} w(I)^{1/50}\,
                      q^{0.9-3/4}\|B^{\rm l}\|_{\ell^8}^2 .
$$
这给出了一个正的区间幂，毋须三阶静态核的整个 Hilbert–Schmidt 范数在微观尺度上一致有界。
