# 截断速度后只需一个概率尾

**研究推导，待复核。** 沿用[折线长度](length.md)的原格模型、自由盒 $Q_{DR}$、双副本开迹 $\gamma_0,\ldots,\gamma_N$ 及 $X_l,A_l$。下面的检验只计实际在路径上的步段，不含常值延伸。它不要求任何归一化速度的一阶矩上界。

## 一段相对增长失效时的备选

固定 $C_0\ge1$。取满足 $g_{2R}\ge c_0a_R$ 的二进母半径及二进 $l<R$，记
$$
 A=\max_{l\le s\le R,\ s\ {\rm 二进}} A_s,\qquad
          A\le C_0 A_R,\qquad k=\lfloor\log_2(R/l)\rfloor .
$$
对 $j=0,\ldots,k-1$，令 $m_j=2^j l A$，$T_j$ 是独立于路径、均值 $m_j$ 的正整数几何步长。写
$$
    p_j(H)=\frac{1}{X_R}
      E\sum_{0\le i<i+T_j\le N}
           \left(1+\frac{T_j}{m_j}\right)
              \mathbf1_{\{ A|\gamma_{i+T_j}-\gamma_i|>H T_j\}} .
$$
这里取 $m_j=(2^j l)A$，不是对每个 $j$ 分别换用 $X_{2^j l}$。由[单访切口](length.md#暂停与三处有序访问)有 $EN\lesssim X_R$，故 $p_j$ 一致有界。下文给出固定慢弦仍出现时的结论及不要求出现慢弦的推论。

给定 $0<d<D_1$、$L,c_1>0$，记 $\mathcal J$ 为满足[慢弦条件 (1)](pace.md#慢弦占正比例时的逐档长度亏损)的档，条件中 $m=m_j,r=2^j l$，弦长上界取 $Lr$。则
$$
        \boxed{\quad
           |\mathcal J|\le C H\left(1+\sum_{j=0}^{k-1} p_j(H)\right)
                       \qquad(H\ge H_0).
             \quad}                                                 \tag{1}
$$
常数允许依赖上述四个参数及 $C_0,c_0,D$，不依赖 $k,H$。特别地，若一列半径对满足 $k\to\infty$，则
$$
       \boxed{\quad
       \liminf_{H\to\infty} H\left(
          \limsup_{\rm 列}\frac1k\sum_{j=0}^{k-1}p_j(H)
                            \right)>0 .
       \quad}                                                       \tag{2}
$$
若另有一组固定慢弦条件使 $|\mathcal J|/k$ 下极限严格为正，则 (2) 中沿列的上极限可改成下极限。分档平均后，速度尾必须至少达到倒数级。

## 有界的凸函数截断

用 $\phi(v)=v-\log(1+v)$，$f_H(v)=\min(\phi(v),H)$。仍把 $\gamma$ 作常值延伸，取与[凸比较 (6)](length.md#按实际步数作凸比较)相同的
$$
        B_H(m)=E\sum_{i\in\mathbb Z}\frac Tm
                     f_H\!\left(\frac{A|\gamma_{i+T}-\gamma_i|}T\right).
$$

有 $0\le B_H(m)\lesssim H(X_R+m)$。确实 $EN\lesssim X_R$ 的全盒形式由指定一次访问的尾段反向得到，除两端外逐点代价至多为 $C G(x,u) G(y,u)/a_R$；对总和，至少一个距离不小于 $R$，另一腿在盒内求和付 $O_D(X_R)$。两端次数也只付常数，由有源边重数界。延伸后给定 $T$ 只多 $O(T)$ 个非零项，用 $ET^2\le2m^2$ 即可。

合并均值二的正几何数 $K$ 枚独立子段，步长 $T_b$ 均为均值 $m$ 的几何。记 $S_K=\sum_b T_b$，$v_b$ 为子段速度向量即位移乘 $A/T_b$，$v=\sum_b T_b v_b/S_K$。先固定起点，比较
$$
              \sum_b T_b f_H(|v_b|)- S_K f_H(|v|).
$$
当全部 $|v_b|\le H$ 时，每项都未截断，故差非负。总的负部至多
$$
                   S_K\sum_b \mathbf1_{\{|v_b|>H\}} .
$$
将起点在全整数上求和，每个子段都可移回原起点。固定 $K$ 和第 $b$ 段步长后，另外各步的总长条件均值是 $(K-1)m$。利用 $EK^2<\infty$，上述负部的期望总和按 $2m$ 除，便至多为
$$
                           C \big(X_R p_j(H)+m\big),\quad m=m_j.
$$
常值延伸中的非零弦另计 $O(T_b)$ 个，故只多 $O(m)$。在这里用 $f_H$ 本身有界，不以超出截断的速度乘其尾概率。

若 $j\in\mathcal J$ 且 $C'l\le 2^j l\le R/C'$，则在 $K=2$ 分支额外保留[一侧慢弦的正亏损](pace.md#只需一侧慢)。具体地，有 $c X_R$ 量级的起点（按次数期望计），其中第一段速度在固定紧区间，$\lambda=T_1/(T_1+T_2)$ 一致离开零和一，$\phi$ 的 Jensen 亏损至少为一个正常数。若使用反向的慢弦条件就对整条路反读。只要 $H$ 大于该紧区间的右端且两段速度都不超过 $H$，这项亏损不变。删除超速情形的次数期望仍至多为 $C(X_R p_j(H)+m)$，因为这里两步长均与 $m$ 可比。因此
$$
      B_H(m_j)-B_H(2m_j)\ge
         c X_R\mathbf1_{\{j\in\mathcal J,\ C'l\le 2^jl\le R/C'\}}
                                -C(X_R p_j(H)+m_j).
$$
用 $\sum m_j\le AR\le C_0 X_R$ 及 $B_H(m_0)\lesssim H X_R$ 求和得到 (1)。

若 (2) 失败，则存在任意大的固定 $L$，使沿列的平均 $p_j(L)$ 上极限任意小。在 $m_j\le T_j\le2m_j$ 且 $\gamma_i\in Q_{\lfloor R/4\rfloor}$ 的条件下，起点次数期望至少 $c X_R$，由[中心区域的一访](length.md#暂停与三处有序访问)和几何步长概率得出。去掉 $i+T_j>N$ 的项至多损失 $2m_j$。再去掉超速项损失至多 $X_R p_j(L)$。于是选一个这样的固定 $L$ 就使充分长的列上至少半数档满足 (1) 所需慢弦，取 $d=1,D_1=2$ 和弦长上界 $2Lr$，用每个步长值的概率至多 $1/m_j$ 即可。

此时 (1) 中的常数已固定，故对**每个**更大的 $H$，都有
$$
              \liminf_{\rm 列}\frac1k\sum_{j=0}^{k-1} p_j(H)
                                  \ge c/H .
$$
这与假设矛盾。若预先有正比例慢弦，最后一步直接给所述加强。

若已另证全部半径上 $A_l\lesssim A_R$ 对 $l\le R$ 成立，则[长平台取根](../kelvin/chord.md#长区间上的有界振幅比)表明，只需排除两端之间全部 $A_s$ 都在同一固定倍率内的长区间。此时 (2) 的检验速度可用 $A_{2^j l}$ 代替 $A$，只变动 $H$ 的固定倍数。现尚未在真实模型给出足以排除 (2) 的尾界。
