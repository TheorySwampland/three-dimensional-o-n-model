# 全部有限图的单列最佳比值在加倍点数时严格增加

**研究推导，待复核。** 接[单列判据](column.md)、[长圈的校正](bend.md)、[强键团收缩](collapse.md)与[拆开一点](split.md)。下文图和耦合都任意，测试允许全部非边上的实系数。

## 结论

固定 $d\ge2$，写
$$
      R_{d,n}=\sup_{|V|\le n}\sup_{A=A^{\mathsf T},\ W>0}
                             \frac{\operatorname{Var} C}{d(d+2)W},
           \qquad r_*=\frac{2(d-1)}{d^2-2}.
$$
前一上确界遍历有限零场球面铁磁图。则
$$
     \boxed{\qquad
        R_{d,n}>r_*\quad\Longrightarrow\quad
             R_{d,2n}>R_{d,n}.
          \qquad}                                                  \tag{1}
$$
特别对所有充分大的 $n$，右式严格成立。因此全部有限图的上确界不能由一张固定有限图达到。这里没有得到严格增量的一致下界，故在 $d\ge3$ 时仍不能推断其极限与一的大小关系。

有限 $n$ 时上确界有限，可由[强键团收缩](collapse.md#结论)归纳。若超过 $r_*$，选择达到相同上确界的最小点数 $n_0\le n$，则有[有限强度极值图](collapse.md#结论)及非零测试 $A$ 达到此值。以上收缩证明也适用于 $d=2$。

## 在两份图之间加两条弱键

令 $r=R_{d,n}$，$p=d-1$，$\ell=p/(dr)$。沿用[拆开一点的记号](split.md#极值和一阶条件)，再记
$$
       \Theta=S-I C/d,\qquad
       \mathcal D=E\|\Theta\|_{\rm HS}^2-\ell\,\operatorname{Var} C,
       \qquad
       a_{ij}=\operatorname{Cov}(C,G_{ij}),\quad G_{ij}=s_i\cdot s_j .
$$
在所取极值处 $\mathcal D=0$。对测试矩阵的一阶条件给出
$$
                    E[s_i^{\mathsf T}\Theta s_j]=\ell\, a_{ij}.       \tag{2}
$$
设 $i,j$ 为某条实际正键的两端，$a_{ij}\ne0$。取两份独立副本，以撇号区分。新增两条同强度 $\epsilon>0$ 的边，作用为
$$
                     \epsilon V=\epsilon(s_i\cdot s'_i+s_j\cdot s'_j).
$$
测试取两份 $A$ 的直和，不给新增键任何测试系数。

只读第一份时，积分第二份后的一阶项为零，二阶改权在归一前为
$$
                 \tfrac12 E'[V^2]=
                         d^{-1}(1+E G_{ij}\,G_{ij}),
$$
这里 $E G_{ij}$ 表示原图该键均值，最后一项再乘实际的 $G_{ij}$。这只是常数与真实键的一阶微扰。由[正强度边上的一阶驻点](split.md#极值和一阶条件)，第一份单独的 $\mathcal D$ 在新图中的二阶项为零。第二份相同。

还须计算
$$
          E_\epsilon\langle\Theta,\Theta'\rangle
                              -\ell\operatorname{Cov}_\epsilon(C,C').
$$
记 $m=p(d+2)/2$ 为对称无迹阵维数，$\Pi^0$ 为该空间的正交投影核，
$$
       \Pi^0_{\alpha\beta,uv}=
          \tfrac12(\delta_{\alpha u}\delta_{\beta v}
                   +\delta_{\alpha v}\delta_{\beta u})
                              -\delta_{\alpha\beta}\delta_{uv}/d .
$$
整体正交不变性与 (2) 给
$$
  E[\Theta_{\alpha\beta}s_k^u s_l^v]
          =\frac{\ell a_{kl}}m\,\Pi^0_{\alpha\beta,uv},\qquad
  E[(C-EC)s_k^u s_l^v]
          =\frac{a_{kl}}d\,\delta_{uv}.
$$
确实第一式左侧是四阶不变张量，前两指标对称无迹，只能是该核的倍数，收缩便是 (2)。一阶项均由反号消失；二阶用 $V^2/2$，同一位置的两腿因 $a_{kk}=0$ 无贡献。交叉腿各出现一次。故上述交叉差为
$$
                \epsilon^2 a_{ij}^2
                    \left(\frac{\ell^2}{m}-\frac{\ell}{d}\right)
                      +O(\epsilon^4) .
$$
每份 $C$ 的均值改动为 $O(\epsilon^2)$，故先减原均值不改变二阶结果。加回两个单独部分，整张直和测试的缺口为
$$
       \boxed{\quad
          \mathcal D_{\rm new}
            =-2\epsilon^2 a_{ij}^2\frac{\ell}{d}
                    \left(1-\frac{2}{(d+2)r}\right)+O(\epsilon^4).
           \quad}                                                  \tag{3}
$$
因 $r>r_*>2/(d+2)$，小 $\epsilon$ 时缺口严格负，即证所求。

## 若没有响应的实际键

反设 $R_{d,2n}=R_{d,n}$，则至多 $n_0+1$ 个点时同一上界仍成立。由 (3)，所有真实正键必有 $a_{ij}=0$。在任一非孤立点 $i$，用[星形邻域二阶式 (2)](split.md#结论)，该星上 $Q=0$ 且 $L=0$，因为这里的向量 $a$ 全零，而 $L$ 对角为零、半正定。于是对任何星上组合 $V=\sum_{j:J_{ij}>0}h_j s_j$ 都有
$$
                 E[D |P V|^2]=0,\qquad P=I-s_i s_i^{\mathsf T}.
$$
[拆分二次式 (5)](split.md#用一根强键分开一个点)因此没有纯 $h$ 项。它在所有实 $h,w$ 上非负，只能连混合项也为零，于是只余正定的 $\mathcal H_i(w)$。但[整点移到新增位置](split.md#为什么可以用有号-h)给出该式在 $h_j=J_{ij}$、$w=\sum_j A_{ij}s_j$ 处为零，故这一行系数全零。这里用到联合密度严格正和 $2d-4\alpha>0$。拆分证明即使 $d=2$ 仍成立，单球面的 Gamma 形状为 $1/2$。

极值图可以取连通，点数至少为二。逐行即得 $A=0$，矛盾，(1) 得证。若不预设 $R_{d,2n}=R_{d,n}$，以上两种方式中至少一种能在至多 $2n$ 点产生更大的比值。
