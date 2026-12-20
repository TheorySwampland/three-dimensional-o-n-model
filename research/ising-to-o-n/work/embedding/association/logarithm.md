# 局部折叠的对数代价与网络常返

在[两色无穷簇](recurrence.md)的三维 XY 设定下，仍取非参考的极端 Gibbs 态 $\eta$。沿用[局部交比](fold.md) $R(Q_n)$，记
$$
 \ell_n=-\log R(Q_n),\qquad m_n=m^+_{\lfloor n/2\rfloor},\qquad
 L_n=\min\{\lfloor n/4\rfloor,\lfloor m_n^{-2}\rfloor\}.
$$
这里 $m_n$ 读普通全对齐 XY 盒的中心磁化，故 $L_n\to\infty$。以下给出交比比 $m_n^2$ 小得多时仍然有效的常返判据。关键量是**负对数** $\ell_n$，不把交比的倒数直接当作能量上界。

## 结论

固定两色正边界符号均值 $M_i,N_i$，写
$$
   T_d(b)=\sum_{|i|_\infty\le b}
            \frac{M_i N_{i+d}}{(1+|i|_\infty)^2},
   \qquad
   H(b)=\inf_{n:\,L_n\ge b}\ell_n ,
   \quad d\in\mathbb Z^3 .
$$
则几乎必然对每个固定 $d$，一切充分大的 $b$ 满足
$$
                \boxed{\quad
          T_d(b)\le C_\beta\big(1+\log b+H(b)\big).
                       \quad}                                        \tag{1}
$$
充分大阈值可随样本和位移变化。由此，若
$$
       \boxed{\quad
         \sum_{j\ge1}\frac{4^j}{2^j+H(2^{2^j})}=\infty ,
                  \quad}                                             \tag{2}
$$
则[共同邻域及符号均值网络](recurrence.md#常返结论)全部常返。只要求 (2) 在正概率上成立即可。以下任一条件都足够，
$$
     \liminf_n\frac{\ell_n}{(\log L_n)^2}<\infty ,
     \qquad
     H(b)=O\big((\log b)^2\log\log b\big) .
$$
对第一项，每个大的 $L_n$ 取不超过它的最大 $2^{2^j}$，则 $\log L_n$ 与 $2^j$ 只差固定倍数。第二项给出调和级数的下界。这里不假设 $m_n$ 有幂律。

## 有限图中的非中心高斯上界

在任意有限 XY 铁磁图加非负同轴场 $h_i X_i$，磁化为 $\mu_i$，零场单分量二点为 $G_{ij}$。取高斯向量 $Z$，均值为 $\mu$，协方差为 $G$。则对任意有限的带编号点表 $I$，允许重复，
$$
            0\le\left\langle\prod_{i\in I}X_i\right\rangle_h
                \le\mathbb E\prod_{i\in I} Z_i .                     \tag{3}
$$

选出其中一枚标号 $i$，其余记为 $J$。用共同旋转 $Y'=X,X'=-Y$ 对 $Y_i\prod_J X$ 分部积分，得到
$$
 \left\langle\prod_I X\right\rangle_h
   =\sum_{j\in J}\left\langle Y_iY_j
                              \prod_{J\setminus j}X\right\rangle_h
     +\sum_x h_x\left\langle Y_iY_x\prod_J X\right\rangle_h .
$$
给定第一色的振幅，两个方向符号独立。第一色任意乘积的条件均值非负递增，第二色二点的条件均值非负递减。由[振幅 FKG](../../ising-ii/prism/quadrant.md#同一盒两种符号)，每项至多为分开两个颜色后的期望之积。横向二点 $T_{ij}=\langle Y_iY_j\rangle_h$ 至多为 $G_{ij}$，
因为第一色由零场到正场的配分比随各个振幅递增，可将场接到共同的鬼点再用 Ising Griffiths。又 $\sum_x h_x T_{ix}=\mu_i$，由上式取 $J$ 为空。故得到以 $T$ 配对、以 $\mu$ 留单点的上界递推。将 $T$ 换成 $G$ 再归纳，即得 (3)。

## 去掉两个振幅因子

在 $W=Q_n$ 中用[四种折叠](fold.md#有限区域的四个配分)及该文的条件域 $\mathcal G_W$。对任意两张点表 $I,J$ 都支在 $Q_{\lceil n/2\rceil}$，有
$$
 R(W)\,\eta\left(\prod_{i\in I} M_i
                     \prod_{j\in J} N_j\ \middle|\ \mathcal G_W\right)
  \le C_\beta^{|I|+|J|}
             \left\langle\prod_{i\in I} X_i\right\rangle_{+}
             \left\langle\prod_{j\in J} X_j\right\rangle_{+}.          \tag{4}
$$
右端用两个相同的普通全对齐 $Q_n$ 盒。

确实左边的符号乘积是一个递增函数乘一个递减函数，由[局部交比的证明](fold.md#局部交比)以上界
$\lambda_{+0}^W(\prod_I M_i)\lambda_{0+}^W(\prod_J N_j)$ 控制。对第一项，每次以 $r_iM_i$ 替换一个 $M_i$ 至多付常数因子。具体地，给定其余振幅，在第一项中 $r_i\ge1/2$ 的概率有统一正下界，因为给定邻自旋后的单点角密度在盒内有统一正下界。已改和未改因子的总积均随 $r_i$ 不减，对单变量用正关联即可逐项插入。这个理由不要求单折叠振幅律满足整个格条件，对重复位置也有效。

插完振幅后，给定它们用正边界 Ising Griffiths 合并各单点期望，再对盒外任意自旋用[任意电荷比较](../../continuity/order.md#正边界的极端性与四单位电荷)，就得 (4) 第一项的上界。第二项只须交换颜色。

## 对数权的指数矩

设 $2\le b\le\lfloor n/4\rfloor$ 且 $|d|_\infty\le\lfloor n/4\rfloor$。对某个 $c>0$ 有
$$
 \boxed{\quad
 R(Q_n)\,\eta\left(e^{c T_d(b)}\mid\mathcal G_{Q_n}\right)
       \le \exp\big(C\log b+C b m_n^2\big).
 \quad}                                                             \tag{5}
$$
常数只依赖 $\beta$。在 (4) 展开指数，第一张表取 $i$，第二张表逐项取 $i+d$。利用 (3) 对每份盒内矩作比较。磁化由以相应点为中心的子盒上界控制在 $m_n$，自由盒协方差逐项至多为无限自由态的 $G_{ij}=\pi(X_iX_j)$，由 XY Ginibre 及[两种参考态相同](../../continuity/order.md)。高斯矩对非负均值和非负协方差条目逐项递增，平移后协方差不变。故只须估计
$$
                \mathbb E\exp\left(t\sum_{i\in Q_b}w_i Z_i Z'_i\right),
       \qquad w_i=(1+|i|_\infty)^{-2},\quad t=cC_\beta^2,
$$
其中 $Z,Z'$ 独立，均值是常数 $m_n$，协方差为 $G$。

置 $W_b=\operatorname{diag}(w_i)$，$K=W_b^{1/2}GW_b^{1/2}$，$v=m_n(\sqrt{w_i})_i$。则
$$
   \|K\|_{\rm op}\le C,\qquad
   \operatorname{tr}K^2\le C\log b,\qquad
   \|v\|^2\le C b m_n^2.
$$
确实由[点态估计](../../continuity/maximal.md)，$G_{ij}\le C/(1+|i-j|_\infty)$。按 $1+|i|_\infty$ 作二进分层。在半径 $R,S$ 的两层间，若 $S\ge4R$，该块的 Hilbert–Schmidt 范数平方至多 $C R^3 S^3/(R^2 S^4)=CR/S$，相近的两层上用
$\sum_{|i-j|_\infty\le C R}(1+|i-j|_\infty)^{-2}\le C'R$
得到常数上界。逐块平方求和得到第二项。对各块的算子范数用 Hilbert–Schmidt 范数支配，作用在分层二阶范数列上的矩阵有可和的几何衰减，给出第一项。

将两个高斯向量乘 $W_b^{1/2}$ 后作正交和差，对足够小的 $t$，
$$
  \mathbb E e^{t Z^{\mathsf T} W_b Z'}
       =\det(I-t^2 K^2)^{-1/2}
               \exp\{t\, v^{\mathsf T}(I-tK)^{-1}v\}.
$$
此时两个符号的参数都可积，前面按阶展开后再取期望合法。行列式的对数代价至多 $C t^2\operatorname{tr}K^2$，均值代价至多 $2t\|v\|^2$，证明 (5)。

## 在所有更大盒上取下确界

固定 $d$，取 $b\ge2+|d|_\infty$。对于任意 $n$ 使 $L_n\ge b$，(5) 给出
$$
        \eta(e^{cT_d(b)}\mid\mathcal G_{Q_n})
                         \le\exp(C'\log b+\ell_n).
$$
要选到任意多个更大盒中代价最小的一个，不能把事后选择的盒直接代入这个条件式。先固定 $N$ 和整数 $h\ge1$。在 $n\le N$ 中取最后一个满足 $L_n\ge b,\ \ell_n<h$ 的 $n$，有可能不存在。选中 $n$ 的事件属于 $\mathcal G_{Q_n}$，因为这些条件域随 $n$ 下降。因此
$$
  \Pr_\eta\big(cT_d(b)>(C'+3)\log b+2h,\ \text{有选择}\big)
                       \le b^{-3}e^{-h} .
$$
只需对各个选中事件用条件 Markov 不等式再相加。让 $N$ 增大，对所有整数 $h,b$ 求和。由 Borel–Cantelli，几乎必然在一切充分大的 $b$ 上可取 $h=\lfloor H(b)\rfloor+1$，这就给出 (1)。

## 电阻的求和

令 $b_j=2^{2^j}$，在 $Q_{b_{j-1}}$ 为一、$Q_{\lfloor b_j/2\rfloor}$ 外为零，取对数半径线性截断。对固定作用范围的每条边，其端点差至多为 $C/(2^j(1+|i|_\infty))$，其中 $i$ 为任一端点。对 $M_i N_{i+d}$ 作固定有限个平移、位移与求和后，由 (1) 其能量上界为
$$
                       C\frac{2^j+H(b_j)}{4^j}.                     \tag{6}
$$
把外半径减半保证这些平移及固定长边在充分大时均由 $T_d(b_j)$ 覆盖，相邻截断的非零边差也不相交。

对固定样本，取任意足够晚的一段截断作凸组合，系数与 (6) 右侧的倒数成正比，能量至多为这些倒数之和的倒数。由 (2) 得任意固定盒到无穷远电导为零。对真实随机簇，给定振幅及符号尾，两色分别有点出到无穷远的概率至多为 $M_i,N_i$，且条件独立，见[无穷簇计数](recurrence.md#无穷簇的计数)。所以对两色无穷簇的固定共同邻域，给定这些数据的**平均能量**也受 (6) 控制。凸组合只依赖给定数据，对能量用条件 Fatou，即知实际网络也几乎必然常返。最后 (2) 是原态尾事件，因为其成立与否不受删去有限个 $n$ 的影响，$\eta$ 极端故正概率即足够。

因此在任一上述网络出现正概率暂态的分支中，必有 $H(b)/(\log b)^2\to\infty$ 且 (2) 的级数收敛。单凭交比比磁化平方小，不能作此结论。相反，(2) 即使成立也只给共同网络的常返，还没有从中排除非参考 XY 极端态。
