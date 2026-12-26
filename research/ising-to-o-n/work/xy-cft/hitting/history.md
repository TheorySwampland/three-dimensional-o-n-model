# 普通桥前缀留下的可用面片

**原格推导，待复核。** 用[单面相对高矩](plane.md)的三维零场自由 XY、$\beta_\chi$、W 和复单位。记 $Q_r$ 为最大模半径 $r$ 的格盒，在 $Q_{4s}$ 中完整，外面可任意删弱原格键和振幅。取 $x\notin Q_{3s}$，$F$ 为 $Q_{\lfloor s/10\rfloor}$ 的均匀概率，
$$
       \mu=\mu_{xF},\qquad A=G(x,F)>0,\qquad
       \mathbb P=A^{-1}\mu,\qquad \Gamma_s=s^3b_s.
$$
末端按真实二点加权。$\gamma$ 是整条桥，$T$ 为其时间表。下文对任一逐点满足 $1-T\le p\le1$ 的内区平方振幅表同时成立。外区从原有平方振幅减至多 $T$。例如可取任意前缀消耗后的全图余表，允许该前缀已穿过正在检查的面。$G_p,C_p$ 带实际振幅。

## 结论

取 $1\ll l\le c_0s$，$c_0$ 固定充分小。在 $Q_{5s/2}$ 中用步长 $l$ 的格网，检查每个中心 $u$ 处边长 $10l$ 的立方格块 $D_u$，以 $f_u$ 为其中均匀概率。任给小常数 $\epsilon>0$，以
$$
     G(f_u,f_u)-G_p(f_u,f_u)>\epsilon g_l
$$
判作坏格。记其数目为 $N_l$。对任意 $0<\sigma<D_2$ 有
$$
            \boxed{\quad
              \mathbb E N_l\le C_\epsilon (s/l)^3 b_s/b_l
                      \le C_{\epsilon,\sigma}(s/l)^{3-\sigma}.
                    \quad}                                        \tag{1}
$$
特别可取 $3-\sigma<2$。在一张坐标格面中，取边长与 $s$ 同阶的正方形 $P\subset Q_{9s/4}\setminus Q_{5s/4}$，记 $m=|P|$。对每个 $i\in P$，$f_{i,l}$ 为 $Q_l(i)$ 中均匀概率。还有
$$
      \boxed{\quad
       \frac1{m g_l}\sum_{i\in P}
              \mathbb E[G(i,f_{i,l})-G_p(i,f_{i,l})]
                      \le C b_s/b_l .
              \quad}                                               \tag{2}
$$
把 $P$ 以有界重叠的边长 $l$ 正方形 $B\subset P$ 覆盖，取 $U_B,V_B$ 为距 $B$ 及彼此均在 $[c l,C l]$ 的两座立方格块上的均匀概率，边长与 $l$ 同阶。令
$$
            W_B^p(i)=C_p(2i-U_B-V_B),\qquad W_B(i)=W_B^1(i)
$$
其中 $1$ 指起图，重合标签位置的振幅不约去。则
$$
      \boxed{\quad
      \frac1{m g_l b_l}\sum_B\sum_{i\in B}
                 \mathbb E[W_B(i)-W_B^p(i)]
               \le C_\sigma(l/s)^\sigma .
             \quad}                                                \tag{3}
$$
可在所有式子左边使用任意前缀中的最大损失，因为 Ginibre 逐项给整路损失上界。$c_0$ 可依各固定几何倍数和 $\epsilon$ 取小。这里坏格只按磁矩损失计数，没有断言路径实际避开了其它格块。

## 一阶损失按时间计费

先写 $h_i=C(2i-x-F)$。由[全表损失 (1)](../row/loss.md#保留同号两枚远腿)和[双窗合并](../wire/pair.md#结论)，在 $Q_{5s/2}$ 的小固定比例邻域中，对边长 $d\le C l$ 的格块 $D$ 及密度至多 $C/|D|$ 的两张概率 $U,V$，
$$
       \mathbb E[G(U,V)-G_p(U,V)]
          \le \frac{C(U+V-x-F)}A
          \lesssim \frac{g_d}{A b_d}\operatorname{Av}_{i\in D} h_i.
                                                                     \tag{4}
$$
此式右端使用原图，允许 $D$ 与 $F$ 相交。以有界多座较小固定比例的立方格块覆盖 $Q_{11s/4}$，每座可用[两枚任意弱端 (1)](../wire/pair.md#结论)，得该区的 $h_i$ 之和不超过 $C A s^3b_s$。对 $D_u$ 用 (4)，按重数求和得 (1)。

在 $P$ 周围还可固定第一枚位置 $i$。先对 $y\in\operatorname{supp}F$ 逐点考虑。对距 $i$ 至多 $C l$ 的 $j$，
$$
                     G(y,j)\asymp g_s .
$$
上界用补满格。下界沿初图内的完整格块链由[窗到单点 (2)](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)取得，所有格块边长为 $s$ 的一个小固定倍。故在以 $i$ 为心、尺度 $d\le C l$ 的格块中使用[局部合并 (6) 后的逐行式](../fractal/diagonal.md#在另一背景上合并同号腿)，取 $y$ 为该文的第一枚外腿。距离在 $[d/2,d]$ 的全部点都符合其 $F_i$ 中的响应上界与分离要求。于是
$$
       d^{-3}\sum_{d/2\le|j-i|_\infty\le d} C(i+j-x-y)
                \lesssim (g_d/b_d) C(2i-x-y).
$$
对 $y$ 平均，再用全表损失。$g_d/b_d$ 的正规变化指数 $D_2-2\Delta>0$，向内求和及同点项都可吸收，故
$$
       \mathbb E[G(i,f_{i,l})-G_p(i,f_{i,l})]
                \lesssim (g_l/b_l)h_i/A.
$$
用固定多座允许整倍放大的面块覆盖 $P$，按[单面相对高矩 (1)](plane.md#结论)有 $\sum_P h_i\lesssim m A b_s$。这就给出 (2)。

## 保留局部二荷

在 (3) 可只算整条桥后的表。在 $U_B,V_B$ 两窗之间取第二条普通桥 $\nu_B$，时间为 $S$。顺序交换用[带绝对时间的两桥密度](../../os/vector/suffix.md#时间密度)，两个桥的配偶保持指定，余配分与初配分之比不变。由一访恒等式，
$$
  \frac12\sum_{i\in B}\mathbb E[W_B(i)-W_B^{1-T}(i)]
             =\int S_B\left(1-\frac{G_{1-S}(x,F)}A\right)d\nu_B .
                                                                     \tag{5}
$$
括号在 $[0,1]$ 内。再次换序，其关于 $\nu_B$ 的积分正是
$\mathbb E[G(U_B,V_B)-G_{1-T}(U_B,V_B)]$。在 $B$ 上使用[单面高矩 (1)](plane.md#结论)，对任意固定 $k>1$，
$$
          \int S_B^k\,d\nu_B\le C_k g_l(l^2 b_l)^k.
$$
以 $\omega_B$ 表括号的积分除以 $g_l$，则 (5) 至多为 $C_k l^2 b_l g_l\omega_B^{1-1/k}$。

以 $D_B$ 表一座涵盖 $B$ 及两窗的边长 $O(l)$ 的立方格块，$D_B$ 的重叠数有界。按 (4)，
$$
    \frac1{\#\{B\}}\sum_B\omega_B
       \lesssim \frac1{m l A b_l}\sum_{i\in\cup D_B}h_i
       \lesssim b_s/b_l .
$$
末步把厚度 $O(l)$ 的区域分成各张平行面，在每张面上用 (1) 的单面时间版本。由凹性和固定足够大的 $k$ 得 (3)。直接在全表损失中去掉二荷的一枚腿会留下 $g_l/b_l$ 的额外费用，(5) 避免了此项。
