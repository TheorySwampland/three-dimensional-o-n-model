# 一条层边收缩其余颜色

**研究推导，待复核。** 采用[单轴的角度积分](scalar.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点和周期热力学极限、W 及可积二荷纪录。仍用 $A,L_{ij},Y_i,M_i,v,\eta,\tau$。层权和颜色阵固定，各层原图独立。前一页要所有层边在后 $N-1$ 根轴上严格收缩。以下去掉其中除一条边以外的要求。

## 结论

设 $O_{ij}=1\oplus R_{ij}$，全部 $\|R_{ij}\|_{\rm op}\le1$，存在一条边 $e=ij$，
$$
                 A_{ij}>0,\qquad \|R_{ij}\|_{\rm op}<1 .
$$
反向取转置。记 $W_R$ 为[单轴页](scalar.md)的层作用，$\psi_1$ 用[颜色矩阵和行列式](turn.md#旋转和压强)的约定，则
$$
    \boxed{\qquad
       \lim\eta\,\mathbb E e^{W_R}
                         =(2\pi)^{-1/2}\int_{\mathbb R}\psi_1(x)\,dx .
           \qquad}                                                 \tag{1}
$$
确实层权不可约，只要一条正权边严格收缩，就不可能在后 $N-1$ 轴上有保持所有边的非零向量组。具体地，达到主模特征值一时各层向量的长度必须正比于 $a_i$，且每条边的内积都取 Cauchy 等号。这与所选边的收缩矛盾。故临界子空间恰为一维。

## 随机正交基的对角元

设 $T$ 为实对称 $l$ 阶阵，$l\ge2$，$U$ 为 Haar 正交阵。对所有 $b>0$，
$$
    \Pr\left\{\max_{2\le j\le l}
                    |(U^{\mathsf T} T U)_{jj}|\le b\right\}
                   \lesssim_l\min\left(1,(b/\|T\|_{\rm op})^{(l-1)/2}\right).
                                                                    \tag{2}
$$
零阵时取上界一。证明时归一 $\|T\|=1$，必要时反号使最大特征值为一。取 $x$ 为最后一列，$T_x$ 为压到 $x^\perp$ 的算子，记 $r=\|T_x\|$。单一对角元满足 $\Pr(|x^\top T x|\le b)\lesssim_l\sqrt b$。确实沿最大特征向量的投影长度平方有 Beta$(1/2,(l-1)/2)$ 分布，独立于其余投影的方向。固定该方向后，二次型关于长度平方是仿射函数，在区间内可取到绝对值小于 $1/2$ 时，斜率至少 $1/2$。Beta 密度在长 $O(b)$ 的区间上积分至多为 $O_l(\sqrt b)$。这也证明了 $l=2$。

另对固定充分小 $c_l>0$，$b,u\le c_l$，有
$$
           \Pr\{|x^\top T x|\le b,\ r\le u\}
                                     \lesssim_l b\, u^{l-2}.        \tag{3}
$$
此事件非空时，除最大、最小外的特征值绝对值均不超过 $u$，由交错可知。$\operatorname{tr}T$ 的绝对值至多 $b+(l-1)u$，故最小特征值 $-\lambda$ 满足 $1/2\le\lambda\le1$。取两极端特征向量 $e_+,e_-$ 的标准正交标架，写
$$
           x=\sqrt{1-z^2}\,(\cos\phi\,e_++\sin\phi\, e_-)+z y ,
$$
$0\le z\le1$，$y$ 是剩余方向上的单位列。此处只需 $l\ge3$。用
$w=-\sin\phi\,e_++\cos\phi\,e_-$ 测 $T_x$，有
$|\sin^2\phi-\lambda\cos^2\phi|\le u$，因而 $|\sin\phi\cos\phi|$ 有固定正下界。再取
$\widetilde w=z(\cos\phi\,e_++\sin\phi\,e_-)-\sqrt{1-z^2}\,y$，则
$$
                z(1+\lambda)|\sin\phi\cos\phi|
                       =|w^\top T\widetilde w|\le u .
$$
故 $z\lesssim u$，球面代价 $O_l(u^{l-2})$。给定 $z,y$，$\phi$ 均匀，在上述角区内 $x^\top T x$ 关于 $\phi$ 的导数绝对值有统一正底。单调区间数有界，再付 $O_l(b)$，得到 (3)。

给定 $x$，剩余列为 $x^\perp$ 的 Haar 标架。按维数归纳，费用为 $C_l\min(1,(b/r)^{(l-2)/2})$ 乘单对角元限制。在 $r>c_l$ 用单元上界。在 $r\le c_l$ 的每个二进档 $(u/2,u]$，由 (3) 付
$C_l b\, u^{l-2}(b/u)^{(l-2)/2}$，合计得到 (2)。

## 只动一条边的全部颜色

记 $W$ 为所有 $O_{ij}=I$ 的全耦合。用 $e=ij$ 写
$$
       T=\tfrac{A_{ij}}2
             \left(Y_i^{\mathsf T}L_{ij} Y_j+
                                 Y_j^{\mathsf T}L_{ji} Y_i\right),
          \qquad w=\operatorname{tr} T ,
$$
这里 $T$ 已是 $N$ 阶实对称阵。对充分小的固定 $\delta_0>0$ 有
$$
             \mathbb E e^{W-\delta w}
                          \lesssim (\tau+\delta)^{-N/2}
                                    \qquad(0\le\delta\le\delta_0).
                                                                    \tag{4}
$$
给出层权稍变时所用的一致性。只将 $A$ 上边 $e$ 的系数乘 $1-\delta$，新矩阵记为 $A_\delta$，其正主特征值 $q_\delta$ 满足 $1-q_\delta\asymp\delta$，由单特征值的一阶导数 $-2 A_{ij}a_i a_j$ 即得。若 $\delta=O(\tau)$，逐边配对系数非负，直接由全耦合压强上界。$\delta$ 有正极限时用[主模严格次临界](fock.md#主模以外的任意收缩)。

当 $\delta\to0,\ \delta/\tau\to\infty$，用[内部区间式 (5)](fixed.md#内部区间的导数)在 $d=N,\ u=0$ 的上界，层权取 $A_\delta/q_\delta$。为说明可变层权，这一应用中各正边有统一正下界，主列趋于 $a$，$V^\perp$ 谱隙一致。固定次临界起点由[余模实场 (3)](subspace.md#主模的任意临界子空间)允许矩阵变化。
在[小超额的内部比较](turn.md#一个有小超额的水平)中，用当前正主列作线性化，有限维主投影及余模夹心都收敛。截断正概率和层边系数的有界代价不变，单层高模及低模熵估计则根本不含层权除法。因此相同的首次上冲证明适用，给出 $O((1-q_\delta)^{-N/2})$。分三种子列即得 (4)。

对 $0<b\le1/\tau$，
$$
            \mathbb E[e^W\mathbf1_{\{\|T\|\le b\}}]
                                     \lesssim(1+b)^{N/2}.           \tag{5}
$$
确实取 $\delta=\delta_0/(1+b)$，事件内 $\delta |w|\le N\delta_0$，再用 (4)。对更大的 $b$ 用 $O(\eta^{-N})$。

## 单边各轴的符号

先只把所选边在后 $n=N-1$ 轴乘同一个固定系数 $0\le t<1$。相应作用写为 $W_t=W-(1-t)\sum_{a=2}^N T_{aa}$。在 $e^{W_t}$ 的律下，
$$
                 \Pr\{T_{22},\ldots,T_{NN}\ge0\}\ge c_N>0 .
                                                                    \tag{6}
$$
先固定所有点各轴的绝对值，各轴的符号图独立。暂把所选边在第 $a$ 轴全部删去，从该轴的其余铁磁 Ising 图抽 FK。给定这些开边，$T_{aa}$ 是非负系数的二次簇号式。对角项合为非负常数，非对角项 $P$ 均值零，有
$\mathbb E P^4\le C(\mathbb E P^2)^2$。
例如将所有非对角项合并成对称零对角阵，每个簇号换为标准实高斯只增加展开的四阶矩，二阶矩不变。实高斯二次型对角化后是独立的中心平方之和，直接给该界。若 $P$ 不恒零，插值即得 $\mathbb E P_+=\frac12\mathbb E |P|\gtrsim\|P\|_2$，故 $\Pr\{P\ge0\}$ 有统一正底。加回 $e^{t T_{aa}}$ 只增加 $T_{aa}$ 非负的概率。分别用于各轴，得 (6)。

在 (6) 的事件中按 $\max_{a\ge2}T_{aa}\in[k,k+1)$ 分档，$k$ 为非负整数，$e^{W_t}\le e^W e^{-(1-t)k}$。按共同旋转的 (2) 处理 $\max_{a\ge2}|T_{aa}|\le k+1$。这个旋转保持 $W$ 和 $\|T\|$。对 $\|T\|\in[b,2b)$，$b\ge1$ 二进，用 (5) 得
$$
 \begin{aligned}
  &\eta\,\mathbb E\left[
       e^{W_t}\mathbf1_{\{b\le\|T\|<2b,\ 0\le T_{aa}<k+1\ (a\ge2),\
                                              \max_{a\ge2} T_{aa}\ge k\}}
                        \right]\\
  &\hspace{10mm}\lesssim e^{-(1-t)k}(k+1)^{n/2}
                       \min\left(\sqrt{\tau b},(\tau b)^{-n/2}\right).
 \end{aligned}
$$
$\|T\|<1$ 部分直接为 $O(\eta)$。对两档求和并用 (6) 即得
$$
                        \eta\,\mathbb E e^{W_t}\lesssim_t1 .
                                                                    \tag{7}
$$

取 $0<t<1$。在 $\eta e^{W_t}$ 的有限测度中，$\max_{a\ge2}|T_{aa}|$ 有统一小指数尾。确实将任一轴上的 $t$ 改为 $t\pm c$，$c>0$ 充分小，使系数仍全在 $[0,1)$。配分不超过把后 $n$ 轴系数全改成 $t+c$ 的值，用实色展开各项非负及 (7)。所以可先限在 $\max_{a\ge2}|T_{aa}|\le k$。此时 $e^{W_t}\le e^{(1-t)nk} e^W$，再按同样的 (2)、(5) 的分档估计，可以继续限于 $\tau\|T\|\ge b_0>0$，所丢质量任意小，只须先取足够大 $k$，再取足够小 $b_0$。

## 在单轴主模律下取极限

以下量在共同旋转下不变，
$$
      J_*=\sum_{i<j} A_{ij}\|(P Y_i)^{\mathsf T}L_{ij}P Y_j\|_{\rm F}
                 +\sum_i |M_i-a_i\bar M|^2,\qquad
              \bar M=\sum_i a_i M_i,\quad P=I-vv^{\mathsf T}.
$$
在全耦合 $e^W$ 的概率律下，$J_*$ 紧。见[单轴页的余重叠](scalar.md#去掉第一轴的余重叠)，对第二项只需同时保留与层主列正交的有限个高斯读数。在上一节末的限制内，用 (2) 并保留 $J_*$ 事件，
$$
             \eta\,\mathbb E[e^{W_t}\mathbf1_{\{J_*>l\}}
                                   \mathbf1_{\rm 限制}]
                       \lesssim_{k,b_0}
                         \eta^N\mathbb E[e^W\mathbf1_{\{J_*>l\}}].
$$
故可再限于 $J_*\le l$。在这三项限制下，所有 $a\ge2$ 的 $|\bar M^a|$ 均有界。确实
$$
       T_{aa}=A_{ij} a_i a_j (\bar M^a)^2+
                                O_l(1+|\bar M^a|)
$$
且二次项系数严格为正。于是
$$
          W_t-\sum_{i<j} A_{ij}M_i^1 M_j^1
$$
也有界，故其指数在只按第一轴主模倾斜的概率下有一致可积性，使用 $\eta$ 乘该主模配分有正下界。这给出 $W_t$ 的精确极限 (1)，按[单轴主模](scalar.md#其余轴严格收缩)下的有限模式高斯积分即可。这里只需 $0<t<1$。

## 其余层边的任意颜色收缩

选 $0<t<1$ 使 $\|R_e\|\le t$。记 $\widehat R$ 在边 $e$ 为 $t I_n$，其它边为 $I_n$。将其余颜色的作用全部乘 $z\in[0,1]$。对有限图，
$$
   \left|\mathbb E e^{W_R}-\mathbb E e^{W_{zR}}\right|
                  \le \mathbb E e^{W_{\widehat R}}
                               -\mathbb E e^{W_{z\widehat R}} .      \tag{8}
$$
确实固定第一轴，在其余颜色上作非负标量边的配对展开。每个闭圈的迹逐次取模后由 $\widehat R$ 的对应迹上控。后 $n$ 色总层边次数为 $j$ 时，两值之差只乘 $1-z^j\ge0$。故可逐项求和，得到 (8)。

对 $z<1$，两边带 $z$ 的配分都有[逐边严格收缩的极限](scalar.md)。右边不带 $z$ 的值正是已处理的 $W_t$。先以 $\eta$ 为单位取格距极限，再令 $z\uparrow1$。主模在后 $n$ 轴的谱隙保持严格，余模式夹心在二范数下连续且有统一谱隙，故所有相应的高斯行列式都连续。这证明 (1)。

若各条边在后 $n$ 轴的范数均为一，(8) 的逐项优势不再给一条衰减边，闭路旋转积没有共同不动向量时仍需另一步。
