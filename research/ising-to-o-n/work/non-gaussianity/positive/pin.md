# 分别钉住相隔趋远的有限个自旋

**研究推导，待复核。** 用[先送远端](mean.md)的 $N\ge3$、$\beta_*$ 偶周期端点、$V,z,w_R,H_m,a_m$，记 $\kappa=N/2$、$(\kappa)_j=\kappa(\kappa+1)\cdots(\kappa+j-1)$。本页实际只需 $V(x,y)\to0$ 当 $|x-y|\to\infty$、每个固定 $x$ 有 $V(x,w_R)\to1$，且已取齐平移不变的固定位置极限 $H_m$。特别不要求 $R g_R$ 的下界。

## 结论

固定 $n$。令 $x_1,\ldots,x_n$ 在 $H_m$ 内相互远离，即先在每张固定位置表上把反号腿送到无穷，再让 $\min_{i\ne j}|x_i-x_j|\to\infty$。上标表示标签的重复数。对 $k_j\ge0,\ k=\sum_j k_j$，
$$
    \boxed{\qquad
       \frac{(\kappa)_k a_k}{\prod_j(\kappa)_{k_j}}
          \ \le\ \liminf H_k(x_1^{k_1},\ldots,x_n^{k_n})
          \ \le\ \limsup H_k(x_1^{k_1},\ldots,x_n^{k_n})
          \ \le\ \prod_j a_{k_j}.
          \qquad}                                                     \tag{1}
$$
特别是[平移平均](mean.md#一元整函数的次数)的各阶极限 $\overline a_k$ 满足
$$
        \overline a_k\ge\frac{(\kappa)_k}{\kappa^k}a_k,\qquad
        1-\gamma=\overline a_2\ge\frac{N+2}N a_2 .                    \tag{2}
$$
上界来自[逐组同号比较](../traceaxis/direction.md#一条可用的多标签比较)，固定反号源时把各处正标签分别归成一组即可。下界的球面因子来自真自旋的方向积分，允许任意有限整数表。若 $a_4=0$，这里的四阶下界仍为零。

## 带弱腿的多个局部谐波

任选取到所有混合系数极限的进一步子列，记
$$
       b_{\mathbf k}=\lim H_k(x_1^{k_1},\ldots,x_n^{k_n}).
$$
定义整函数
$$
       T(t_1,\ldots,t_n)=
          \sum_{\mathbf k} b_{\mathbf k}
                          \prod_j\frac{(\kappa)_{k_j}}{k_j!}t_j^{k_j}.
                                                                    \tag{3}
$$
确实 (1) 上界及[钉住一点的同号荷源 (2)](../reconnect/pin.md#钉点后的同号源)给
$a_j\le\kappa^j/(\kappa)_j$，故绝对和至多为 $\exp(\kappa\sum |t_j|)$。

令 $\sigma$ 为均匀球面概率，$h_j$ 为固定实向量，$e_\pm=e_1\pm\mathrm i e_2$。在上述两步极限中有
$$
 \begin{split}
   &\left\langle\exp\left(\lambda\bar z_{w_R}
                                 +\sum_j h_j\cdot s_{x_j}\right)\right\rangle\\
   &\qquad\longrightarrow
      \int T\big((\lambda\,e_-\cdot n_j)_j\big)
                   e^{\sum_j h_j\cdot n_j}\prod_j d\sigma(n_j).
 \end{split}                                                        \tag{4}
$$
左端可沿取齐每个固定位置读数的子列先取内层极限，也可对选定位置取充分远的对角列。下面给出不需要任何统一的跨倍率收敛速度的理由。

先看两边在 $\lambda,h$ 上的 Taylor 系数。每个局部自旋上的普通多项式分解为球谐函数，任一 $d$ 次球谐是 $(v\cdot s)^d,\ v\cdot v=0$ 的线性组合。这一点也可用齐次多项式的对偶验证。若无迹对称张量与每个上述张量幂的收缩都为零，其调和多项式在复零锥上为零，故被 $\sum v_i^2$ 整除，用最后一坐标的两个根作多项式除法即可。无迹张量与所有带迹因子的张量正交，故它为零。

在第 $j$ 个位置取次数 $d_j$ 的上述谐波，令 $d=\sum d_j$，并取 $m$ 枚 $\bar z_{w_R}$。按球面配对，相同位置的两枚局部腿内积为零，两枚弱腿也不能互接。若 $d<m$ 期望为零。若 $d=m$，每根局部腿必接一根弱腿，故左侧的 $\lambda^m$ 系数在极限为
$$
                  b_{\mathbf d}\prod_j
                            \big((v_j\cdot e_-)/2\big)^{d_j}.
$$
右侧完全相同，由球面矩
$$
         \int(v\cdot n)^l(e_-\cdot n)^k\,d\sigma(n)
           =\mathbf1_{\{l=k\}}\frac{k!}{(\kappa)_k}
                                     \big((v\cdot e_-)/2\big)^k.
$$

若 $d>m$，左侧也趋零。令 $\epsilon=\max_{i\ne j} V(x_i,x_j)$，可假设 $n\ge2$。选 $n+1$ 个共同纵轴的零向量 $u_j=e_1+\mathrm i a_j$，其中实 $a_j\perp e_1$ 为互异单位向量，$u_0=e_-$。所有不同组间的内积都严格正。取
$$
             L=\sqrt\epsilon\,\bar z_{w_R}
                         +\epsilon^{-1/2}\sum_j u_j\cdot s_{x_j}.
$$
二次矩有界，因为跨点代价至多 $\epsilon$，各根局部腿到远窗的响应先趋一。由[实锥中的虚根级数](../symmetric/exponential.md#给每种访问次序自己的边权)，$\langle e^{tL}\rangle$ 的非负系数受 $\exp(t^2\langle L^2\rangle/2)$ 的对应系数上控。保留给定各组次数的一项，把 $u_j$ 改为 $v_j$ 时各非零配对只付固定倍数，故原期望为 $O_{d,m}(\epsilon^{(d-m)/2})$。该处常数允许依赖选定的谐波。

最后说明从系数到整个 (4)。在任意给定的参数复紧集上，把有限图中每个局部向量按范数上界换成纵轴方向 $e_1$ 乘固定正数，弱腿仍用 $e_-$，系数取模。物理配对中所有非零项因而逐项得到上界。该非负级数的二次项一致有界，仍用上述虚根级数控制整函数。其适用性也可先在严格锥内取极限，因为 $e_1$ 是锥内方向，$e_-$ 是闭锥方向。于是有复紧集一致收敛，得 (4)。

## 钉点和齐次项

对 $\operatorname{Re}t_j>0,\ |t_j|<1$，选实单位向量 $n_j$ 使 $e_-\cdot n_j=t_j$。这里使用了第三色。取 $h_j=A n_j$，$A>0$。对 $\operatorname{Re}\lambda>0$，(4) 左侧在有限图无零，使用[实铁磁锥管](../../continuity/cone-source.md#实铁磁图)，在未给场或仅有闭锥场的位置先加小的严格正纵场，再用 Hurwitz 和 $\lambda=0$ 的值排除恒零。除以 $\lambda=0$ 的配分，先作 (4) 的两步极限，再让 $A\to\infty$。右侧各独立球面方向集中到相应 $n_j$。因此
$$
        T(\lambda\mathbf t)\ne0
              \qquad(\operatorname{Re}\lambda>0,\quad
                            \operatorname{Re}t_j>0).
                                                                    \tag{5}
$$
已用共同正倍数缩小 $\mathbf t$、放大 $\lambda$ 去掉 $|t_j|<1$ 的限制。每次取极限都在 $\lambda$ 的复紧集上一致，且归一后常数项始终为一。

写 $P_k(\mathbf t)=[\lambda^k]T(\lambda\mathbf t)$。各个非零的 $P_k$ 在 $\operatorname{Re}t_j>0$ 上无零。给出证明以免把任意整函数的无零性直接用于取导。点态地对固定的上述外场，(4) 左侧有关于 $\lambda$ 的多项式逼近，所有零点均在闭左半平面，由同一锥管的多项式逼近先加严格正纵场即可。对这样的多项式 $p$，
$$
     \operatorname{Re}\left(p^{(j+1)}(\lambda)
                           \overline{p^{(j)}(\lambda)}\right)\ge0
                 \qquad(\operatorname{Re}\lambda>0,\ j\ge0).
$$
确实对数导数中每项 $1/(\lambda-r)$ 的实部严格正，求导后保留无零或恒零，再作下一次。这个不等式经上述各次取限及正倍数缩放后，对 $T(\lambda\mathbf t)$ 仍成立。

从 (5) 起，若 $\partial_\lambda^j T$ 在积域无零，则 $\partial_\lambda^{j+1}T/\partial_\lambda^jT$ 的实部非负。若分子不恒零，在全部变量严格为正实数时该实部严格正，故在整个连通积域严格正。由此逐次得到 $\partial_\lambda^k T$ 在积域无零或恒零。最后令 $\lambda\downarrow0$ 用 Hurwitz，得到 $P_k$ 的断言。

## 任意重复数

若 $a_k>0$，$P_k$ 的各个纯幂系数都是 $(\kappa)_k a_k/k!$。每取 $k-2$ 次非负坐标偏导，剩下的二次齐次式在右半平面无零或恒零。这里对多项式使用一元根的对数导数及上节同一复变量论证即可。于是其对两枚坐标的限制若为 $A u^2+2Buv+C v^2$，则 $B^2\ge AC$，因为 $u/v$ 在两变量都在开右半平面时遍历负实半轴以外的全部非零复数。

将 $P_k$ 在零处的各个 $k$ 阶混合导数记作 $p_{\mathbf d}$。上式就是任意两个坐标之间移动一枚标签的相邻对数凹。为排除中间的零项，先对 $P_k$ 每个变量作代换 $t_i\mapsto t_i+\epsilon\sum_j t_j$，这样各项严格正且保持 (5) 的半平面。固定其它坐标的次数，在一对坐标之间重新分配次数，其最小值必在两个端点之一。反复合并非零次数，最后只余一个纯幂。因此每个混合导数至少等于所有纯导数中的最小值。令 $\epsilon\downarrow0$ 即得
$$
          b_{\mathbf k}\prod_j(\kappa)_{k_j}
                   \ge (\kappa)_k a_k .
$$
当 $a_k=0$ 时由非负性也成立。这就证明了 (1)。取 $k$ 枚格点按同一盒平均独立抽样，互距小于任意固定常数的概率趋零。只用 (1) 在各处一次的情形即可得到 (2)。
