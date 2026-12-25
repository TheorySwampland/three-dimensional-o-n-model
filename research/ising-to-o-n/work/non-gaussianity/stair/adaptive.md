# 末图磁能量允许读完以后再选探针

**研究推导，待复核。** 采用[活动点径向变化](energy.md#应用到径向变化)的有限图、$N=3,4$、实际桥 $\mu_{w f}$。令 $W=G(w,f)>0$，$\mathbb P=\mu_{w f}/W$，$i_t=I_t$，$q_t$ 为当前平方半径，$h_t=G_{q_t}(i_t,f)$，$G_*$ 为末图二点。写
$$
          \mathcal D(v)=\sum_{i,j}v_i G(w,i)K(i,j)v_j G(j,f).
$$

## 结论

任取有限个非负测试 $a_j$，$1\le j\le J$，满足 $G(a_j,a_j)\le1$。$v$ 为确定非负权，可取任一适应过程 $0\le\chi_t\le1$。则
$$
 \boxed{\quad
     \mathbb E\max_{1\le j\le J}
         \int_0^\tau \chi_t v_{i_t}
                \frac{q_{t,i_t}}{h_t}\,
               \left|\frac{d}{dt}G_{q_t}(a_j,f)\right|dt
          \le C \log^{3/2}(2J)\sqrt{\mathcal D(v)/W}.
       \quad}                                                       \tag{1}
$$
桥上未停止时 $h_t>0$。如果只计 $h_t/q_{t,i_t}\le H$ 的时间，则也可去掉左侧的比值并在右侧乘 $H$。这里多付的是候选数的对数幂，候选之间不要求分离，也允许每份探针本身只有一个位置。

## 一批概率鞅

设 $\mathcal H_t$ 为实际桥历史，$Y$ 是最后从 $1,\ldots,J$ 中选出的一个指标。写
$$
      p_t(j)=\Pr(Y=j\mid\mathcal H_t),\qquad
      p^*(j)=\sup_t p_t(j).
$$
则
$$
                      \left\|\sum_j p^*(j)\right\|_4
                                   \le C\log(2J).                  \tag{2}
$$
事实上令 $g\ge0$，$\|g\|_{4/3}\le1$，$g^*=\sup_t\mathbb E[g\mid\mathcal H_t]$。先在有限时间网格上计算。对每个 $\lambda>0$，在 $p_t(j)$ 首次大于 $\lambda$ 的网格点取条件期望，
$$
 \lambda\mathbb E[g\mathbf1_{\{p^*(j)>\lambda\}}]
        \le \mathbb E[g^*\mathbf1_{\{Y=j\}}
                                  \mathbf1_{\{p^*(j)>\lambda\}}].
$$
乘 $a\lambda^{a-2}$ 积分并对 $j$ 求和，$a>1$，由 $p^*(j)\le1$ 和 Doob 不等式得到
$$
      \mathbb E\left[g\sum_j p^*(j)^a\right]
                 \le\frac{a}{a-1}\mathbb E g^*\le\frac{4a}{a-1}.
$$
令 $a=1+1/\log(2J)$，用对偶及 $\sum p^*(j)\le J^{1-1/a}(\sum p^*(j)^a)^{1/a}$ 即得。取通常增广的右连续版本并加密网格，结论不变。

## 一份随机非负权

在 (1) 取 $Y$ 为最小的最大指标。每个固定 $j$ 的被积项在时刻 $t$ 已知，因此在期望中以 $p_t(j)$ 代替 $\mathbf1_{\{Y=j\}}$。用[径向导数和末图的关系](energy.md#应用到径向变化)，(1) 左侧至多为
$$
   C \mathbb E\int_0^\tau
       \frac{v_{i_t}}{q_{t,i_t}}
                \sum_j p_t(j) G_*(i_t,a_j)\,dt
      \le C \mathbb E\,G_*(v\widetilde T,a^*),
    \qquad
     a^*=\sum_j p^*(j)a_j .
$$
其中 $\widetilde T_i=\log(1/q_{*,i})$，最后一步只用末图二点非负。用末图磁核和桥概率两次 Cauchy，第一份均方由[对数停留 (4)](energy.md#停留时间可带对数权)至多为 $C\mathcal D(v)/W$。

另一份均方可以用
$$
   \sqrt{ G_*(a^*,a^*)}
          \le\left(\sum_j p^*(j)\right)
                    \max_j\sqrt{G_*(a_j,a_j)}
$$
处理。对每个固定 $j$，令 $X,Y'$ 属于两个正交块，各取一根实轴乘 $\sqrt2$。对整数 $l\ge1$，由同一[两块条件比较](../amplitude/tilt.md#另一块的整张条件矩表)及单窗磁矩界，
$$
 \mathbb E G_*(a_j,a_j)^l
       \le \frac{\langle X_w X_f (Y'_{a_j})^{2l}\rangle}{W}
       \le \langle (Y'_{a_j})^{2l}\rangle\le(2l-1)!! .
$$
第一步先在末图用 Jensen，再用 $X$ 的两根只能互连。取 $l=\lceil\log(2J)\rceil+2$ 后，最大平方根的四阶范数至多 $C\sqrt{\log(2J)}$。于是 (2) 与 Hölder 给出 (1)。

式 (1) 中是对整段选一个探针，允许把最后的选择时刻取在该段结束以后。若在积分中每一时刻都重选探针，便没有 (2) 中同一个 $Y$ 产生的一批概率鞅，这里没有给出同样的费用。
