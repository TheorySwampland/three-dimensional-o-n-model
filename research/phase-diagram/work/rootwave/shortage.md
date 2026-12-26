# 有序时块磁化模长的负指数矩

研究推导，待复核。固定有限 $N\ge2$，三维最近邻单位球面，$\beta$ 在有序集内的任一紧区间。写 $m=m_*(\beta)$。令 $L$ 为二次幂，边长 $M$ 为 $2L$ 的正整数倍，$V=M^3$。在零场无偏移的周期环面上，用边长 $L$ 的立方块 $B$ 铺砌，记
$$
                  S_B=\sum_{i\in B}s_i,\qquad u_B=S_B/|B|.
$$

## 结论

对任意 $0<\delta<1/4$ 和任意 $D>0$，在 $0\le t\le L^{-2-2\delta}$ 一致有
$$
 \boxed{\quad
    \frac1V\log\mathbb E_0\exp\left[
           t\sum_B |B|\, (m-|u_B|)_+\right]
             \le C_\delta t L^{-1+\delta}
                       + C_{\delta,D}L^{-D}.
        \quad}                                                       \tag{1}
$$
进而
$$
       \frac1V\log\mathbb E_0 e^{-t\sum_B |S_B|}
          \le -m t+C_\delta t L^{-1+\delta}+C_{\delta,D}L^{-D}.
                                                                    \tag{2}
$$
下文通过多层棋盘将[单盒全阶矩](../thermal/round.md#结论)用于同一大环面中的多个小块。仅控制一个盒的低阶矩，不能直接令其体积乘 $t$ 后进指数。下页用于[零场化学势的余项](expense.md)。

## 全部指定块偏短

对任意二次幂 $l\le L$，取同一网格细分所得的 $l$ 块。记
$$
      D_B=\frac{(m^2-|u_B|^2)_+}{m},\qquad
      d_l=l^{-1+\delta},\qquad E_B=\{D_B>d_l\}.
$$
对给定的 $l$ 块集合 $\mathcal S$ 和任意 $K>0$，有
$$
        \Pr_0\Big(\bigcap_{B\in\mathcal S} E_B\Big)
                      \le (C_{\delta,K}l^{-K})^{|\mathcal S|}.        \tag{3}
$$
只须处理 $l\ge2$。按坐标半整面的棋盘不等式，左侧至多为全体块都满足事件的概率的 $|\mathcal S|l^3/V$ 次幂。事件对单块反射不变，所有切面都取在块之间。

记 $Z_M^E$ 为全铺事件的未归一配分，$p_\infty$ 为通常的零场绝对体压强。取沿第一轴每 $l$ 层一带，$G$ 是单带在首末两层固定下对中间层积分的核，计入带内所有块事件和带内全部边，$K_0$ 为跨带核。$G$ 实对称、$K_0$ 正自伴，两者为有界积分核。配分为
$\operatorname{Tr}(K_0^{1/2}G K_0^{1/2})^{M/l}$。
指数为偶数，至多为二次幂迹的 $M/(2l)$ 次方，即把第一边长换为 $2l$ 后的同一配分的这个幂次。按另两轴重复可得
$$
         Z_M^E\le (Z_{2l}^E)^{V/(2l)^3},\qquad
         Z_M\ge e^{Vp_\infty}.
$$
第二式沿各轴用无事件的正转移即可。由[零场周期压强 (1)](../thermal/casimir.md#结论)，$\log Z_{2l}-(2l)^3 p_\infty=O(\log(2l))$。在边长 $2l$ 的环面上，八块都满足事件迫使整盒均值的平方低于 $m^2-m d_l$，因为平方范数为凸。其均值为 $m^2+O(1/l)$，见同一周期压强式。其中心化 $L^p$ 范数对每个固定 $p<\infty$ 至多为 $C_p/l$，见[零场模长矩 (1)](../thermal/round.md#结论)。因此
$$
                   Z_{2l}^E/Z_{2l}\le C_{p,\delta}l^{-p\delta}.
$$
选取足够大的固定 $p$ 可吸收周期压强的对数代价和所需的 $8K\log l$，由此得 (3)。

## 只在偏短的父块支付相邻两级差

设 $l_0$ 为不超过 $\sqrt L$ 的最大二次幂。对 $l>l_0$ 的 $l$ 块 $B$，记其八个边长 $l/2$ 子块为 $C\prec B$，写
$$
       A_B=\sum_{C\prec B}|C||u_C-u_B|^2,\qquad
       Y_B=(D_B-d_l)_+.
$$
由平方差恒等式，
$$
        |B|Y_B
           \le\mathbf1_{E_B}\big[ |B|d_{l/2}+A_B/m\big]
                     +\sum_{C\prec B}|C|Y_C .
$$
在底层 $|B|Y_B\le |B|\mathbf1_{E_B}$。令 $Z_l$ 为右侧首项对所有 $l$ 块的和，底层用刚写的单项。因 $(m-|u_B|)_+\le D_B$，迭代给
$$
        \sum_{B:\,l=L}|B|(m-|u_B|)_+
                         \le V d_L+\sum_{l_0\le l\le L} Z_l.         \tag{4}
$$
此后和均按二次幂。设总级数为 $q\le C\log(2L)$，用 Hölder 将右端各级的系数换为 $qt$。

对固定一级 $l>l_0$ 和指定的 $r$ 个互不相交块 $\mathcal S$，有
$$
       \log\mathbb E_0\exp\Big[
            (2qt/m)\sum_{B\in\mathcal S} A_B\Big]\le C r.            \tag{5}
$$
事实上对每个自旋分量 $X$，这部分平方和是 $\|QX\|_2^2$。$Q$ 是正交投影，各指定块上取子块常值且本块均值零的空间，别处为零，秩为 $7r$。周期最近邻负 Laplace 的零均值逆记为 $(-\Delta)^\dagger$。逐块的离散 Poincaré 不等式给
$$
        \|Qf\|^2\le C l^2(f,-\Delta f),\qquad
         \|Q(-\Delta)^\dagger Q\|\le C l^2 .
$$
用[周期位移高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)及独立高斯线性化，单分量的指数系数 $u\le c/l^2$ 时，对数期望至多为
$$
      -\tfrac12\log\det(I-Cu Q(-\Delta)^\dagger Q)
                      \le C' u l^2 r .
$$
对分量用 Hölder 后 $u=2Nqt/m$ 仍在此范围，因为 $m$ 一致离零、$qtL^2\to0$。得 (5)。

现在展开各块乘积，偏短块的附加因子上界为 $\mathbf1_{E_B}\exp(qt[|B|d_{l/2}+A_B/m])$，另留常数一。选中 $\mathcal S$ 时按 Cauchy、(3)、(5) 计算，所得项至多为
$$
          (C_{\delta,K}l^{-K})^{r/2}
                     e^{Cr+qt r l^3 d_{l/2}}
                  \le (C'_{\delta,K}l^{-K/2})^r .
$$
因为 $qtL^{2+\delta}$ 有界。底层同理，只需 $qt l_0^3$ 有界。故每一级有
$$
           \frac1V\log\mathbb E_0 e^{qtZ_l}
                      \le C'_{\delta,K} l^{-3-K/2}.
$$
取足够大的 $K$，由 $l_0\asymp\sqrt L$ 和 (4) 得 (1)。有限多个小 $L$ 由有界性调常数。式 (2) 随即成立。
