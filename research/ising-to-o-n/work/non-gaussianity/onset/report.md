# 极点高斯报告的平方密度与任意有界单层检验

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限。假设 W，沿可积二荷纪录及磁根共同子列，用[全分量压强等式](../harmonic/terminal.md)的充分大有限周期逼近。本页把这个等式用在高斯报告上。对单层的任意有界量，预测时可统一删去报告的空间高频。

## 整份密度

取[主磁窗](../largefield/pressure.md#记号和结论)单位，单层 $\mathbb P$ 上 $Y$ 的单轴协方差为 $K$，正单位主向量 $v$ 满足 $Kv=v$。$P=I-vv^\top$，$M=v^\top Y$，$d=1-\mathbb E(M^1)^4/3=\eta^4$，$\tau=\eta^2$。记独立副本为 $Y'$，
$$
       U=M\cdot M',\quad B=\langle PY,PY'\rangle,\quad
       Z(q)=\mathbb E e^{U+qB},\quad
       \frac{d\mathbb Q_q}{d\mathbb P^{\otimes2}}=Z(q)^{-1}e^{U+qB}.
$$
在每份图上按特征值降序取空间正交本征基，首向量为 $v$。余下特征值补零后在 $\ell^2$ 中收敛至 $(\ell_j)_{j\ge2}$，$\ell_2<1$。以 $w=(w_j)_{j\ge2}$ 记余模上的标准独立 $N$ 维高斯列，律为 $\gamma$。有限图只读相应有限多项。

对原图上任意实量 $a$，$|a|\le1$，写
$$
 L_R^a(H)=\mathbb E_{\mathbb P} a\,
               \exp\{\langle H,Y\rangle-\|Y\|^2/2\},
 \qquad F_R^a(u,w)=e^{-|u|^2/\tau}\,L_R^a(2vu/\eta+w).
$$
全一测试略去上标。$L_R$ 是给出 $H=Y+\xi$ 时相对于纯噪声的密度，$\xi$ 为独立标准高斯。以 $\mathcal L(u)$ 表[磁根剖面](../continuation/response/ising.md#固定空间分块的双层窗口)，令
$$
     D=\prod_{j\ge2}(1-\ell_j^2)^{-1/2},\qquad
     L_\perp(w)=\prod_{j\ge2}
          (1+\ell_j)^{-N/2}
          \exp\!\left(\frac{\ell_j|w_j|^2}{2(1+\ell_j)}\right) .
$$
这个乘积按有限前段的二次均值极限取，因各因子均值一，乘积二次矩趋于 $D^N$。则
$$
       \boxed{\quad
           F_R(u,w)\longrightarrow
                 2^{-N/2}\mathcal L(u)L_\perp(w)
          \qquad\text{强收敛于 } L^2(du\,d\gamma).
              \quad}                                                 \tag{1}
$$

给定 $u$ 置 $h=u/\eta$，用下标 $h$ 表原单层以 $e^{h\cdot M}$ 倾斜归一。配方给
$$
 F_R(u,w)=\mathcal L_R(u)\,
      \mathbb E_h\left[
         e^{-|M-h|^2/2}
         \exp\{\langle w,PY\rangle-\|PY\|^2/2\}\right],
 \qquad \mathcal L_R(u)=e^{-|h|^2/2}\mathbb E e^{h\cdot M}.
$$
以 $u$ 上紧支和 $w$ 上只读固定个坐标的有界连续函数积分。后一指数只把这些高斯坐标平移到相应的 $PY$。用[强场联合收敛 (2)–(3)](../largefield/pressure.md#初始强场的重叠)，$M-h$ 趋于标准高斯，独立于非主模的有限组读数，各后者独立且每色方差为相应的 $\ell_j$。极限特征值为零的模由同文 (2) 直接趋零。$\mathcal L_R\le1$ 且趋于 $\mathcal L$，得到 (1) 所需的弱收敛测试。另一方面
$$
 \begin{aligned}
   \|F_R\|_2^2
       &=(\pi/2)^{N/2}\eta^N \mathbb E e^{U+B}\\
       &\longrightarrow 2^{-N}D^N\int\mathcal L(u)^2\,du .
 \end{aligned}
$$
第一式由 $H_v=2u/\eta$ 换元并对报告积分，第二式由[内部区间](../harmonic/interior.md)、[极点高频](../harmonic/terminal.md)及[低模熵费用](entropy.md)。测试类稠密且平方范数极限正是候选的平方范数，得 (1)。

因此在 $\mathbb Q_1$ 抽两层，另给共同报告
$$
      H=Y+Y'+\xi,\qquad u=\eta H_v/2,\qquad w=PH ,
$$
则 $(u,w)$ 的联合律按总变差趋于乘积。$u$ 的密度正比于 $\mathcal L^2$，各 $w_j$ 为独立中心高斯，每色方差 $(1+\ell_j)/(1-\ell_j)$。确实联合密度相对 $du\,d\gamma$ 为 $F_R^2/\|F_R\|_2^2$，且给定全部 $H$ 两层条件独立同律，恰为单层 $Y+\xi$ 实验在 $H$ 处的后验。此处的全报告律用了双层权。

## 未缩放的余重叠

若 $P_j$ 为第 $2$ 至第 $j$ 模的投影，写 $B_j=\langle P_jY,P_jY'\rangle$。则
$$
   \boxed{\quad
      \lim_{j\to\infty}\limsup_R
       \mathbb E_{\mathbb Q_0}\left|e^B-e^{B_j}\right|=0 .
    \quad}                                                         \tag{2}
$$
特别地，临界双层原自旋律和只保留这些模式及主模的双层律，在总变差下具有同样的逼近，允许读全格。

事实上在 $\mathbb Q_0$ 下，$B$ 与每个 $B_j$ 联合趋于
$$
       B_\infty=\sum_{k\ge2}\ell_k G_k\cdot G'_k
                   \quad\text{及其相应部分和},
$$
其中全部 $G_k,G'_k$ 独立标准高斯，见[主模线性化与初始重叠](../largefield/level.md#先取压强的一个水平)。$B-B_j$ 在先格距后 $j$ 的极限下依概率趋零。这也可在主模线性化中先把辅助源限在紧集，再用平方尾。又 $\mathbb E_{\mathbb Q_0} e^B\to D^N=\mathbb E e^{B_\infty}$。非负随机量依律收敛且一次矩收敛给一致可积。对有限 $j$ 的指数，按 $U$ 及 $B$ 两组分别展开同一矩张量的平方得
$$
       \mathbb E_{\mathbb Q_0} e^{\pm B_j}
                \le\mathbb E_{\mathbb Q_0} e^B .
$$
因此沿 $R,j$ 共同趋于无穷且 $B-B_j\to0$ 于概率的任一列，两个符号的一次矩都趋于 $D^N$，因为 $B_\infty$ 分布对称。沿反例对角列即得 (2)。同理 $e^{|B|}$ 在 $\mathbb Q_0$ 下也一致可积。

## 测试可以先看保留的报告

令 $\mathcal H_j=\sigma(u,w_2,\ldots,w_j)$。以下都在上面的双层共同报告律。对任意 $|a|\le1$，允许 $a$ 是第一层原自旋和 $\mathcal H_j$ 的任意可测函数，不读余下噪声。还有
$$
 \boxed{\qquad
  \lim_{j\to\infty}\limsup_R\sup_a
     \mathbb E_{\mathbb Q_1}
       \left|\mathbb E_{\mathbb Q_1}[a\mid H]
                          -\mathbb E_{\mathbb Q_1}[a\mid\mathcal H_j]\right|^2=0 .
             \qquad}                                                \tag{3}
$$
可以给单层附加任何按原自旋取样的独立随机标记。结论对一组这样的检验逐个一致，不把上确界移入全部报告的期望。

以 $D_j$ 表对 $\gamma$ 只积掉第 $j$ 模以后的坐标。把 $a$ 的保留报告参数代入 $F_R^a$。有
$$
   \|F_R^a-D_j F_R^a\|_2^2
     \le (\pi/2)^{N/2}\eta^N\,\mathbb E e^{U+B_j}
                             \left|e^{B-B_j}-1\right| .              \tag{4}
$$
这里右端是两份原图独立时对整个乘积的期望。确实，固定保留坐标，把条件方差展开成两层，积掉高斯尾后给因子 $e^{B-B_j}-1$，前面有两份 $a$ 和两份非负的低模指数。先取绝对值删去 $a$，再积全部保留坐标，就得到右端。它由 (2) 及 $\eta^N Z(0)$ 有界趋零。

在 (3) 用 $\mathcal H_j$ 可测的 $D_j F_R^a/D_j F_R$ 作估计量，其模至多一。这就是独立单层先验只读保留坐标的后验均值。全报告的均值为 $F_R^a/F_R$。按双层报告的平方密度积分，二者之差的二阶范数至多
$$
       \big(\|F_R^a-D_j F_R^a\|_2+
                  \|F_R-D_j F_R\|_2\big)/\|F_R\|_2 .
$$
(4) 给出所需。最后换成该律下的最佳条件均值只会减小误差。

另有不局限于乘积测试的两层结论。记 $\nu_j$ 为单层先验只读保留坐标后的条件律，则
$$
   \lim_{j\to\infty}\limsup_R
       \mathbb E_{\mathbb Q_1}
           \left\|\mathcal L_{\mathbb Q_1}(Y,Y'\mid\mathcal H_j)
                                -\nu_j\otimes\nu_j\right\|_{\rm TV}=0 .
                                                                    \tag{5}
$$
也可把 $(Y,Y')$ 换成两层全自旋。确实，把相互作用换成 $U+B_j$，两层上再按同一通道给出保留坐标。由 (2)，这份三者的联合律和原联合律之差按总变差趋零。改动后给定报告恰好条件独立，且边缘为 $\nu_j$。将报告边缘再换回，只须多付同一份总变差。(5) 不是单层后验在给定**全报告**时的总变差比较。

## 保留磁读数的后验

任取固定 $l$，将首 $l$ 根空间模式下的读数写成
$$
          (M-u/\eta, Y_2,\ldots,Y_l).
$$
对它们取任意固定有界连续测试。全报告下的条件均值在双层报告的二次均值中可以换成下列独立高斯律对该测试的积分，
$$
        \mathcal N(0,I_N/2),\qquad
        \mathcal N\left(\frac{\ell_j}{1+\ell_j} w_j,\
                         \frac{\ell_j}{1+\ell_j}I_N\right)
                     \quad(2\le j\le l).                            \tag{6}
$$
证明时先固定 $j_0\ge l$，用 (4) 后面的单层估计量，只读首 $j_0$ 个坐标。由 (1) 的配方，给定任意固定 $u,w_2,\ldots,w_{j_0}$，其分子分母中除 $\mathcal L_R$ 以外的权对中心化主模和这些余模均有界连续。过单层实场极限，分母严格正，直接给 (6)。估计量有一致界，固定坐标的报告律按总变差收敛，可以在极限报告律下用支配收敛。最后送 $j_0\to\infty$。这一证明不把 (1) 的 $du$ 积分去掉，也不要求对指定的 $u$ 有平方密度收敛。
