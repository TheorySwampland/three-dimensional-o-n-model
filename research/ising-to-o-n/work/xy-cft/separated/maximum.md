# 看过整面后选取的方向与二阶预测梯度

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 的 $\beta_\chi$。以 $X$ 记时间零整面，$Y$ 记时间一整面，各点取实二维单位自旋。令 $G(i,j)$ 为全格点积二点，取 $0<\epsilon<1/3$ 使
$$
                    G(i,j)\le C(1+|i-j|_\infty)^{-1-\epsilon},
$$
见[严格普通磁幂](../../large-charge/magneticpower.md)。不设柱曲率或标度极限。

## 结论

对 $Y$ 的任意预定有限非空点集 $I$，把两种分量合成一张表，记
$$
        \Gamma_I=\operatorname{Cov}(Y_I\mid X),\qquad
        \Lambda_I=\|\Gamma_I\|_{\rm op},\qquad R_I=\sqrt{|I|}.
$$
有一致指数尾
$$
     \boxed{\qquad
         \Pr\{\Lambda_I> u R_I^{1-\epsilon}\}\le C e^{-c u}
                              \qquad(u\ge0).
         \qquad}                                                     \tag{1}
$$
因而对时间 $\ge R$ 的任意 $L^p$ 读数 $F$，$2<p\le\infty$，若 $|I|\le C_0 R^2$，则
$$
     \boxed{\qquad
          E\big|\nabla_I E[F\mid X]\big|^2
                \le C_{p,C_0} R^{-\epsilon}\log(2R)\,\|F\|_p^2 .
        \qquad}                                                      \tag{2}
$$
$\nabla_I$ 是时间零相应点的角梯度。由此将[整片梯度](kinetic.md#整张面片)推至二阶，且指数 $\epsilon$ 只损失一个对数。时间一在 (1) 可换成任意固定正高度，常数不变。

(1) 的关键是选出的最大特征向量在每一小块上的质量受该小块最大特征值约束。先用[相反实场的有限平移](finite.md)同时估计满足这些质量限制的全部方向，再由小块向大块归纳。

## 自适应的线性读数

在时间反射对称有限自由盒中，令
$$
      M_X(v)=E[e^{v\cdot Y_I}\mid X].
$$
给定 $X$ 的正开半图使用 $X$ 所给实外场。在其中用[指定配对开路](finite.md#结论)，位置取于 $I$。按[同侧任意多对](../screen/cross.md#同侧任意多对)有
$$
       \|K_\pi(X;\mathbf i)\|_{2}
           \le 2^{-n}\prod_{\alpha\beta\in\pi} G(i_\alpha,i_\beta),     \tag{3}
$$
确实两份开路分母正由整面律消去，余下正、负两侧各 $n$ 条指定开路都不碰面。在全图放开路径的限制，固定配对权由[逐路削弱和零场 Ginibre](../../dimer-hit/chain.md#xy-的单层界)至多为各自二点单色权之积。盒内的 $G$ 还能用全格上盖。

分二进档 $\mathcal D_r=\{(i,j):r\le1+|i-j|_\infty<2r\}$，$r=1,2,4,\ldots$。令 $\mathcal V$ 是单位向量 $v=(v_i)_{i\in I}$ 的确定紧集，置
$$
        b_r^2=\sup_{v\in\mathcal V}\sum_{(i,j)\in\mathcal D_r}|v_i|^2|v_j|^2,
    \qquad
        W=\sum_r b_r\left(\sum_{(i,j)\in\mathcal D_r}
                                   G(i,j)^2/4\right)^{1/2}.
$$
所有点对都限于 $I^2$。对 $t\ge0$，
$$
 \boxed{\quad
 \left\|\sup_{v\in\mathcal V}
          \sqrt{M_X(tv)M_X(-tv)}\right\|_2
             \le \exp(t^2W/2).
 \quad}                                                              \tag{4}
$$

由[相反外场 (1)](finite.md#结论)，只须逐一控制指定 $\pi$ 的非负和。给每对 $\alpha\beta\in\pi$ 指定档 $r_{\alpha\beta}$。按全部 $2n$ 个位置同时 Cauchy，在这些档上
$$
       \sup_{v\in\mathcal V} \sum_{\mathbf i} K_\pi(X;\mathbf i)
                          \prod_\alpha |v_{i_\alpha}|
            \le \Big(\sum_{\mathbf i} K_\pi(X;\mathbf i)^2\Big)^{1/2}
                               \prod_{\alpha\beta\in\pi}b_{r_{\alpha\beta}} .
$$
取 $L^2$ 用 (3)，不同对的位置求和完全分解。再对分档求和得到 $W^n$。配对数 $(2n-1)!!$，计入 $t^{2n}/(2n)!$ 便有 (4)。

全格中沿大盒极限保留 (4)。对每一有限组固定 $t,v$，相应预测的平方范数由镜像测试之积给出，在大盒和全格均成立，后者用[整层 Markov 性](../../ising-ii/plane.md)。因此可用同一组连续有限表函数同时在全格和最终所有大盒中作任意精度的二阶逼近，只须展开误差平方。对有限组取最大后由有界性仍可传递。最后用紧集的可数稠密子集和条件矩母函数的连续性。后者在有限组单位自旋上由确定的指数界得到。

取给定 $X$ 后的独立同律副本 $Y'_I$。由双曲余弦对自变量平方的凸性，
$$
       M_X(tv)M_X(-tv)=
                 E[\cosh(t\,v\cdot(Y_I-Y'_I))\mid X]
           \ge \cosh(t\sqrt{2 v^\mathsf T\Gamma_I v}) .
$$
因此用 (4) 和 Markov，取 $t=\sqrt{2L}/(2W)$，有
$$
             \Pr\{\sup_{v\in\mathcal V} v^\mathsf T\Gamma_I v>L\}
                    \le 2e^{-L/(2W)} .                             \tag{5}
$$

## 特征向量的小块质量

写 $D=R_I$，$a=1-\epsilon$，固定 $0<\eta<a-2\epsilon$。我们对 $|I|$ 归纳，证明可以一致地选 $A,u_0$，使
$$
          \Pr\{\Lambda_I>A u D^a\}\le e^{-u}
                                   \qquad(u\ge u_0).                \tag{6}
$$
单点由 $\Lambda_I\le1$ 得到。

对每个二进 $r\le D/4$，以固定网格把平面分成边长为 $r$ 的半开正方形，令 $B$ 遍历相交非空的 $I$ 子块，$d_B=\sqrt{|B|}\le r$。同时要求
$$
            \Lambda_B\le A u d_B^a(D/d_B)^\eta .                   \tag{7}
$$
每个子块更小，由归纳，违反 (7) 的概率至多为 $\exp(-u(D/d_B)^\eta)$。对 $2^k\le D/d_B<2^{k+1}$ 的块，$k\ge2$，固定 $r$ 至多 $2^{2k+2}$ 块，因为它们不交。这样的 $r$ 只可能在 $D/2^{k+1}$ 与 $D/4$ 之间，故总坏概率至多为
$$
            \sum_{k\ge2}(k+1)2^{2k+2}e^{-u2^{k\eta}}\le e^{-u}/2
$$
只须将 $u_0$ 取得充分大。

假定 (7) 全成立而 $\Lambda_I>A u D^a$，取单位最大特征向量 $v$。半正定比较 $\Gamma_I\succeq\Lambda_I vv^\mathsf T$ 在 $B$ 上限制后给
$$
           \sum_{i\in B}|v_i|^2
                \le \Lambda_B/\Lambda_I
                \le (d_B/D)^{a-\eta}\le(r/D)^{a-\eta}.             \tag{8}
$$

取满足 (8) 末个界的全部单位向量为 $\mathcal V$，即只用确定的小块质量限制。若为空，所考察事件不可能。每个半径 $2r$ 的方片至多碰有界个相应小块，所以 $b_r\le C(r/D)^{(a-\eta)/2}$ 于 $r\le D/4$，其余档用 $1$。由 $G$ 的上幂及每行至多 $C r^2$ 项，
$$
     W\le C D\sum_r r^{-\epsilon}
                      \min\{1,(r/D)^{(a-\eta)/2}\}
             \le C' D^{1-\epsilon}.
$$
小档收敛正由 $a-\eta>2\epsilon$。故 (5) 给余下事件的概率至多为 $2\exp(-A u/(2C'))$。把 $A$ 取足够大便得 (6)，从而有 (1)。此处从未要求小块覆盖大块中的固定比例，也不需要小块之间独立。

## 远半空间预测

平稳转移记为 $P$，令 $h$ 为 $F$ 给定时间 $R$ 整面后的预测移回时间零，$v=P^{R-1}h$。由[一步条件波动](../smoothing/slit.md#一步条件波动)，
$$
       V=\operatorname{Var}(v(Y)\mid X),\qquad
       E V\le C R^{-1}\|F\|_2^2,\qquad
       |\nabla_I E[F\mid X]|^2\le\beta_\chi^2\Lambda_I V .
$$
另由收缩 $\|V\|_{p/2}\le\|F\|_p^2$。对 $\Lambda_I\le M R_I^{1-\epsilon}$ 部分用 $EV$，其余用 Hölder 及 (1)，得
$$
     E[\Lambda_I V]\le C_p R_I^{1-\epsilon}
                      \big(M/R+e^{-c_p M}\big)\|F\|_p^2.
$$
取 $M=C'_p\log(2R)$ 即有 (2)。对未必有界的 $F$ 可先截断，由此同一界和角导数的闭性取极限。
