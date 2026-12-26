# 在同一条场腿路径上按相反顺序释放平面半径

研究推导，待复核。[两种传输](transfer.md)的两份权可以用同一条路径实现。即使按真实的磁化微分选择一个起点，也能保留[未交换权的紧性](shell.md)和[交换权的体积下界](volume.md)。同一条路径反向所见的二次谐波之和给出一个有界的费用。下文最后给出用它排除原幂同阶的一个充分条件，尚未证明该条件。

## 路径和长度

取齐次有限偶周期图，$V$ 为体积，$M$ 是正场磁化。取有向游走 $\sigma=(x_0,\ldots,x_n)$，首尾均对全图求和，首尾各接一条强度为 $h$ 的场腿。记 $n_l$ 为点 $l$ 被访问的次数，计入首尾，零步路计一次。每处改用 $N+2n_l$ 维球面，保留的前 $N$ 维仍以 $s_l$ 表示，每次访问 $k$ 对应另外一对坐标，平方长度记为 $b_k$。赋予概率
$$
        \frac{h^2}{V h M\mathcal Z}
          \prod_{e\in\sigma}J_e
          \prod_l\prod_{v=0}^{n_l-1}(N+2v)^{-1}\,
                          e^{H(s)}\,d\nu_\sigma .                  \tag{1}
$$
这里 $d\nu_\sigma$ 是所述独立球面先验，$H,\mathcal Z$ 见[投影前缀](prefix.md#前缀测度)。沿路计步，不压去重访。取出两枚横向 $Y$ 外腿之间的指定路径，先验每过一次多两维，说明分子积分为 $\mathcal Z h^2\sum_{i,d}G_{id}$，即所写分母。概率在反向下不变，反向时连同新增的坐标对一起反向编号。

写 $a^0_l=X_l^2+Y_l^2$，对访问编号的子集 $I$ 写
$$
                 a^I=a^0+\sum_{k\in I} b_k e_{x_k}.
$$
以下的 $m_i(a),A_i(a)$ 分别是活动半径为 $\sqrt a$ 的角模型在 $i$ 处带半径的一次和二次谐波，$Q_i(a)=A_i(a)/a_i$ 为单位圆上的二次谐波。它们随全部半径不减。记角配分为 $Z_{\rm ang}(a)$。沿路径正向逐次取走坐标对，定义
$$
       \kappa_k=
          -h\partial_h\log\frac{Z_{\rm ang}(a^{(k,n]})}
                                    {Z_{\rm ang}(a^{[k,n]})},
       \qquad
       H_+=\sum_k\kappa_k,\qquad
       B_-=\sum_k Q_{x_k}(a^{[0,k]}).
$$
场强微分时半径不动。$\kappa_k\ge0$，$B_-$ 则在反向遍历时逐步读出。

## 两个方向上的总量

以 $\mathbb E_\sigma$ 表示 (1) 的期望。则
$$
 \boxed{\quad
    \frac{M-hM'}{M}\le\mathbb E_\sigma H_+\le1,\qquad
      \mathbb E_\sigma H_+^2\le C,\qquad
      \mathbb E_\sigma B_-\le C M^{11/5}/h .
             \quad}                                                \tag{2}
$$

为看出前两项，把全部访问坐标对先归到活动平面。按球面平方长度的 Dirichlet 分解，这样得到的初始活动平方半径 $a^{[0,n]}$ 按原来的半径律乘以角模型总磁化，再除以 $VM$。给定初始表，路径就是[角模型递推](../disorder/average.md#微分后的路径传播)里从一枚角外腿走到场腿的路，起点按各处带半径的磁化选。具体地，在当前表 $a$、当前点 $i$ 把 $a_i$ 改成 $v a_i$，$0<v<1$，记新表 $a'$。一步的未归一转移为
$$
       \frac{a_i}{2}\frac{Z_{\rm ang}(a')}{Z_{\rm ang}(a)}
          \left[h+\sum_j J_{ij}m_j(a')\right]\,dv .
$$
以 $m_i(a)$ 为归一量，第一项终止，第二项移到 $j$。这来自圆盘散度公式。乘开各步，某处 $q$ 次访问的体积因子和变量替换为
$$
    2^{-q}(a_l^{[0,n]})^q\prod_{p=1}^q v_p^{q-p}\,dv_p
                  =2^{-q}\prod_{k:x_k=l}db_k ,
$$
其中 $b_k$ 是该次取下的平方长度。配分比只剩首尾；乘回原半径先验就得到 (1)。所以正向读路径时确有上述条件转移。

固定任何起点和当前表，对整条余路求和的公式除以 $h$ 再求场导数，得到
$$
       \mathbb E\left[\sum_{\rm 余路}\kappa_k\right]
                  =1-h\partial_h\log m_i(a)\in[0,1].
$$
这是因为沿路的配分比相消，除去最后一枚场腿后没有其它显式场强。固定有限图上求导可用[路径迭代的阶乘界](../disorder/charge.md#正场削弱)，或先用有限步截断再取极限。由[条件方差分解](../disorder/average.md#在当前场强下平均)得 (2) 的第一组比较。给定截至某步的路径，尚未读的 $\kappa$ 之和的条件均值至多一。沿任何削弱由[局部导数估计](../disorder/average.md#微分后的路径传播)，$0\le\kappa_k\le C Q_{x_k}(a^{[k,n]})\le C$。在二阶矩中，平方项用逐步上界，混合项先给定较早一步，即有
$$
           \mathbb E_\sigma H_+^2
          \le (C+2)\mathbb E_\sigma H_+\le C+2 .
$$

记 $P_i^\circ$ 为[前缀式 (1)](prefix.md#前缀测度)去掉最后乘子 $N+2v_i$ 的测度。对任意只看当前活动半径的非负函数 $f$，
$$
 \begin{aligned}
    \mathbb E_\sigma\sum_{k:x_k=i} f(a^{[k,n]})
           &=\frac{P_i^\circ(m_i f)}{VhM},\\
    \mathbb E_\sigma\sum_{k:x_k=i} f(a^0)
           &=\frac{P_i^\circ(w_i f)}{VhM},
                 \qquad w_i=h\sum_d K_{id}.
 \end{aligned}                                                       \tag{3}
$$
在 $k$ 处切开，余路先用活动 $Y$ 轴、再用正交补 $Z$ 轴读出。这两种读法中，余路被抽走的两维分别取自活动平面和正交补，推导同[圆周前缀](prefix.md#从圆周到改变维数)和[正交补前缀](shell.md#给正交补路径标一个点)。

写 $C_l^{\rm unit}$ 为点 $i$ 的单位角 $l$ 次谐波，则
$$
              P_i^\circ(C_l^{\rm unit})\le C_l M^{l+1} .            \tag{4}
$$
按[半径和度数](volume.md#半径和度数)的同一 Beta 比值去除 $r_i^{-l}$，接回前缀再用有限荷度数矩即可。单位角上 $Q_i\ge (C_1^{\rm unit})^4$ 和 $C_3^{\rm unit}\ge C_1^{\rm unit} Q_i^2$ 给
$m_i Q_i\le Q_i^{4/5}(C_3^{\rm unit})^{1/5}$。所以 (3)、(4) 及反向不变性给出 (2) 的末项。

## 相反的释放顺序

给定 (1) 中的一次访问 $k$，令 $i=x_k$。把从 $k$ 到 $n$ 的访问坐标对按任一顺序从空集开始加到 $a^0$ 上。取光滑的递增函数 $F(a)$。令 $J^+_{k,l}$ 是按 $k,k+1,\ldots,n$ 顺序加入第 $l$ 对时 $F$ 的增量，$J^-_{k,l}$ 则按 $n,\ldots,k$ 的顺序。精确地，
$$
  J^+_{k,l}=F(a^{[k,l]})-F(a^{[k,l)}),\qquad
  J^-_{k,l}=F(a^{[l,n]})-F(a^{(l,n]}).
$$
对每个 $i,j$ 有
$$
 \boxed{\begin{aligned}
    VhM\,\mathbb E_\sigma
       \sum_{k:x_k=i}\sum_{l\ge k:x_l=j} J^+_{k,l}
        &=2 P_i^\circ(T_{ij} w_j\,\partial_jF),\\
    VhM\,\mathbb E_\sigma
       \sum_{k:x_k=i}\sum_{l\ge k:x_l=j} J^-_{k,l}
        &=2 P_i^\circ(K_{ij} m_j\,\partial_jF).
 \end{aligned}}                                                       \tag{5}
$$
这些是[两种传输](transfer.md#结论)里的未归一权，只是前缀测度换成了 $P_i^\circ$。

证明时在右侧展开两条路。第一行中从 $i$ 到 $j$ 的一段用活动 $Y$ 色，从 $j$ 到场端用正交补 $Z$ 色。第二行恰好交换两段的颜色。原前缀的额外长度始终不计入活动平面。两段在 $l$ 处分别有一次访问，故和 (1) 相比多用一对坐标。设 (1) 在该处的维数为 $D$。新分母多出 $D$，而原来第 $l$ 对的平方长度 $b$ 改为两对长度 $v,b-v$。由 Dirichlet 密度，增维后这两对的联合积分相对原来一对恰好多出 $(D/2)\,dv$，$0<v<b$。连同前面的 $2/D$，正好给 $\partial_jF$ 在这段长度上的积分。其它访问按颜色把新增的长度归到相应块。两张开路图按顺序连接即为原路径和标记 $l$，反向恢复唯一，端点或零步也成立。对 $F=(m_i-t)_+\wedge t$ 可用光滑递增逼近，或在每段上用绝对连续性。

## 按实际导数选择访问

取[弱场同阶序列](shell.md#从热力学弱场取样)的有限图，$u=M^{1/5}$，$h\asymp u^{11}$ 且 $(M-hM')/M$ 有统一正下界。在 (1) 上给每次访问 $k$ 以质量 $\kappa_k$，除以 $\mathbb E_\sigma H_+$ 得到带标记的概率 $\mathbb P_*$。在此概率下 $B_-$ 紧，确实
$$
      \mathbb P_*(B_->L)
           \le \frac{(\mathbb E_\sigma H_+^2)^{1/2}}
                     {\mathbb E_\sigma H_+}
                  \sqrt{\mathbb E_\sigma B_-/L}.
$$
记 $x^+=m_i(a^{[k,n]})$，$x^0=m_i(a^0)$，$i=x_k$。对任意 $\epsilon>0$，取固定 $0<c_0<1<C_0$ 后，除去质量至多 $\epsilon$ 有
$$
           2c_0 u\le x^+\le C_0 u,\quad
           Q_i(a^{[k,n]})\le C_0 u^4,\qquad B_-\le C_0 .            \tag{6}
$$
并且 $x^0/u\to0$ 依概率成立。事实上由 $\kappa_k\le C Q_i$、(3) 和 (4)，$x^+\le 2c_0 u$ 的质量至多为
$C c_0 u M^3/(hM)\le C'c_0$。在 $x^+>C_0u$ 及 $Q_i>C_0u^4$ 上，分别用 $m_i Q_i\le C_3^{\rm unit}/m_i^4$ 和 $m_i Q_i\le C_3^{\rm unit}/Q_i$，得 $O(C_0^{-4}+C_0^{-1})$。在 (6) 中 $\kappa_k\le C C_0u^4$，故对固定 $\delta>0$ 用 (3) 第二式及带荷转动，
$$
    \mathbb P_*(x^0\ge\delta u,\ \text{满足 (6)})
       \le\frac{C C_0 u^4}{hM(\delta u)^4}
                          P_i^\circ(w_i A_i)
       \le C_{C_0,\delta} u^4 .
$$
这里对 $i$ 求和后用平移，$P_i^\circ(w_i A_i)=P_i^\circ(C_3(i))\le C M^4$。最后可任意减小 $\epsilon$。

固定 $0<c<c_0$，在 (6) 和 $x^0<c u$ 上，从 $[c u,2c u]$ 均匀取同一水平，记录两种顺序下第一次越过它的访问。按 $J^+_{k,l}$ 给出的点逃出任意大小 $o(u^{-16})$ 的确定集合，按 $J^-_{k,l}$ 的点相对 $i$ 紧。这里集合允许随 $i$ 一起平移。确实取上面的截断 $t=cu$，越过概率为相应增量除以 $cu$。用 (5)、$\kappa_k\le C C_0u^4$ 和 $P_i^\circ\le P_i$，所得两份分布被[交换与未交换的概率](transfer.md#结论)分别按固定倍控制，因为
$$
               \frac{u^4 P_i(1) D}{u\,hM}\asymp1.
$$
所引论证允许任意固定的更小 $c$。再用[格点壳](shell.md)及[压力盒体积](volume.md)即得。

## 一个足够的角模型估计

沿正向释放，每段按 $0<v<b_l$ 连续加入，记当前表为 $a$，$j=x_l$。于是
$$
            \sum_{l\ge k}\int_0^{b_l} Q_j(a)\,dv
                  \le \sum_{l\ge k} Q_{x_l}(a^{[0,l]})\le B_- .
$$
第一步只用反向读路径时保留了更多的活动长度。若能在从 $cu$ 到 $c_0u$ 的释放中控制
$$
     \partial_j\log m_i(a)
       \le C\left[Q_j(a)+
                \sqrt{Q_j(a)\,\partial_j\log A_i(a)}\right],          \tag{7}
$$
就足以排除同阶序列。这里常数须独立于 $c$，且只需在 (6) 的某个正概率部分上，允许去掉对总对数增量贡献有界的一组段。例如对任意固定 $c$ 和固定近邻范围，范围内的全部段贡献依概率趋零，由上面的正向越过位置及有限个二进水平带即可。这个极限次序是先固定 $c$，再送场到零。

确实由 $A_i\ge m_i^4$ 和 (6)，左端积分为 $\log(c_0/c)$，而 $\partial_j\log A_i$ 的积分至多为 $\log(C_0/c^4)$。故若 (7) 可用，Cauchy 给
$$
       \log(c_0/c)
          \le C'\left[1+C_0+\sqrt{C_0\log(C_0/c^4)}\right],
$$
令 $c$ 充分小即矛盾。这里没有提出全图逐点的 (7)，在 $j=i$ 且局部磁化小的时候，它本身就不能成立。目前缺少的是对远处释放的积分控制。
