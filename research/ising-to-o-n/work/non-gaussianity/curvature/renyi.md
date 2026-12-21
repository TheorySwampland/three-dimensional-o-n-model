# 用精度凸性控制增长精度下的似然尾

取[磁窗附近的精度](../speed/curvature.md)所用的三维临界 XY 自由态，要求
$$
       X=X_R,\qquad X_r/X\le C_0(r/R)^{3/2}\quad(1\le r\le R).
                                                                    \tag{1}
$$
固定有界长方体放大 $R$ 倍后的格点表记作 $D$。按每点两个实坐标取
$$
        U=(s_i/\sqrt X)_{i\in D},\quad Y_t=\sqrt t\, U+Z,\qquad
        f_t=d\mathcal L(Y_t)/d\gamma ,
$$
$\gamma$ 是独立标准实高斯噪声 $Z$ 的律。此文始终以**纯噪声**为参考。置
$$
        L_R(T)=T^{5/2}+T^2\log(2R).
$$

## 结论

有常数 $c,C>0$，对 $1\le T\le cR$、$0\le t\le T$，
$$
    \boxed{\qquad
        \log\mathbb E f_t(Y_t)^{c/T}
                  \le (c/T)\, C L_R(T).
          \qquad}                                                    \tag{2}
$$
不需磁场高斯极限。特别，$D_{\rm KL}(\mathcal L(Y_T)\Vert\gamma)\le C L_R(T)$。证明时可以在整盒中先删去交替时间带，把保留带精度加倍，不用求导后迭代。这个做法适用于所有大于一的幂。

## 有限维精度凸性

取任意有界实随机向量 $U$。按坐标给精度 $a_i\ge0$，令 $f_a$ 为 $\sqrt a\,U+Z$ 的纯噪声似然。对每个 $q>1$，
$$
              a\longmapsto F_q(a)=\int f_a^q\,d\gamma
                   \quad\text{在整个非负正交域上凸}.                  \tag{3}
$$
具体地，取独立实布朗运动 $W_i$，在纯噪声律下写
$$
          f=\mathbb E_U\exp\left(\sum_i W_i(a_i)U_i
                                  -\tfrac12\sum_i a_i U_i^2\right).
$$
以括号中指数权归一化后，记 $U$ 的均值和协方差为 $m,B$。固定其它坐标的时间，只增加第 $j$ 个时间，$f$ 和 $f m_i$ 均为鞅，扩散系数分别为 $f m_j$ 和 $f(B_{ij}+m_i m_j)$。对 $f^q$ 和 $f^{q-2}(f m_i)^2$ 依次求导，得
$$
 \begin{aligned}
     \frac{2}{q(q-1)}\partial_i F_q
        &=\mathbb E_0 f^q m_i^2 ,\\
     \frac{2}{q(q-1)}\partial_j\partial_i F_q
        &=\mathbb E_0 f^q\left[B_{ij}^2+2(q-1)m_i m_j B_{ij}
                            +\tfrac12 q(q-1)m_i^2 m_j^2\right].
 \end{aligned}                                                       \tag{4}
$$
有限维有界输入在任意紧精度区间有全部所需矩，端点用连续性。最后三个矩阵依次是 Schur 平方、半正定合同及秩一矩阵，都半正定。故 (3) 成立，同时对每一坐标不减。

## 单带的条件二次矩

按时间格层分带，每带 $m=\lfloor c_1 R/T\rfloor$ 层，$c_1$ 充分小，缩小 (2) 的 $c$ 使 $m\ge1$。记 $l=m/R\asymp c_1/T$。奇偶带分开，只保留一类，在保留带用精度 $2T$。按 (3) 及单调性，整盒精度 $t$ 的幂积分至多为两类试验同一幂积分的平均。

固定其中一类。在每个保留带 $E$ 之前取一张完整格点面，位于此前保留带末时刻或更晚，与本带相距至少 $m$。最早一带之前也可这样取。记 $\mathcal P$ 为该面及以前全部真自旋。以 $p$ 表示带内报告给定 $\mathcal P$ 后相对于本带纯噪声的密度。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，在该面反射 $\theta$ 得
$$
      \mathbb E\int p^2\,d\gamma_E
        =\mathbb E\exp\left(\frac{2T}{X}
                           \sum_{i\in E}s_i\cdot s_{\theta i}\right).
                                                                    \tag{5}
$$
实际上先给定 $\mathcal P$，取条件独立两份带内自旋并作一次高斯积分。再按 $\mathcal P$ 平均，第二份正可用镜像替换。

令 $G_*$ 为 $E\cup\theta E$ 上点积核，$J$ 为两侧互换的置换矩阵，$M=G_*J$。矩阵 $M$ 实对称且逐项非负。指数为 $T z^*J z/X$，其中 $z_i=s_i^1+\mathrm i s_i^2$。按[复 Wick 界](../../sector/matching.md)，逐项展开后以同协方差圆复高斯的配对和作上界。由 (1) 下的[宏观核界](../mirror/layer.md#各圈与路径的积分)，
$$
    \|M\|_{\rm op}/X\le C l,\qquad
    \operatorname{tr} M/X\le C l^{-1/2},\qquad
    \operatorname{tr}(M^2)/X^2\le C l\log(2R).
$$
第一式在每个时刻的二维片层对 $G/X$ 求行和至多 $C/R$。第二式每项为反射点对，距离至少 $m$，共 $O(R^3 l)$ 项。第三式用 $M^2=G_*^2$ 和
$\max_i\sum_j G_{ij}^2/X^2\le C R^{-3}\log(2R)$。先取 $c_1$ 使 $T\|M\|/X\le1/2$，高斯积分及对数行列式展开给
$$
      \log\mathbb E\int p^2\,d\gamma_E
       \le -\log\det(I-TM/X)
       \le C\left(Tl^{-1/2}+T^2 l\log(2R)\right).                    \tag{6}
$$
一圈保留了跨面核，二圈允许全部平方泡图的对数损失。证明中可把所有反射面都选在固定倍数盒中。

## 按保留带相乘

令 $q_j$ 表示按时间顺序给定此前保留带报告后，第 $j$ 个保留带的条件纯噪声似然。由条件 Jensen，$\mathbb E\int q_j^2\,d\gamma_{E_j}$ 不超过 (6) 的指数上界，因为此前报告由 $\mathcal P$ 与独立噪声生成。在真实报告下该量是 $\mathbb E q_j(Y_{E_j})$。总带数 $n\le C_1 T$，真实联合似然为各个 $q_j$ 的乘积。若 $\alpha=c/T\le1/n$，Hölder 给
$$
       \log\mathbb E_{\rm true}\Big(\prod_{j=1}^n q_j\Big)^\alpha
        \le\alpha\sum_j\log\mathbb E_{\rm true}q_j
        \le \alpha C\left(T^{5/2}+T^2\log(2R)\right).
$$
空试验的似然为一。对两个保留方案取平均后由 (3) 得到 (2)。与[固定精度的相对熵](../posterior/entropy.md)相比，(2) 容许增长精度且控制幂积分，参考测度和是否保留平方泡图均有区别。
