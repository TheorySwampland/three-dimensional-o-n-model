# 在同一批原角顶点上量化总荷的概率指数

**研究推导，待复核。** 取[实际反例窗口](../activation/velocity.md#先选反例列)，$L=\log(\mathrm e/d),\ \gamma=\rho/2$。$P_n,Q_n,k_n$ 及 $\ell_i$ 按[多孔坐标 (1)–(2)](polyhole.md#条件积与总荷)，继续用加法记号。$a_\chi$ 为[高度指数 (1)–(2)](../activation/threshold.md#可达高度)，允许无穷。所有孔和试验的数量在取原格极限前固定。

## 单个顶点

可以从 $z,x_i$ 读出 $\Gamma$ 值单侧标签 $\ell_{i,n}$，各固定标签的指标为 $\ell_i$ 的对应指标的二阶强代表。确实只需对可数多个单侧磁事件同时取代表，给定有限个事件时按原顺序依次去重，余下部分赋任一值，再对角放开有限表。沿超滤各固定指标的误差趋零，总概率也不会漏掉正质量。令
$$
       q_n=\sum_i\ell_{i,n},\qquad
                     b_n=-L^{-1}\log k_n .
$$
这里 $q_n$ 为总荷，不是字母律。对任意固定 $\eta>0$，
$$
 \begin{aligned}
   Q_n\{q_n=0,\ |b_n|>\eta\}&\longrightarrow0,\\
   Q_n\{q_n\ne0,\ b_n<\rho-\eta\}&\longrightarrow0,\\
   Q_n\{q_n=\chi,\ b_n>2a_\chi+\eta\}&\longrightarrow0
                                 \qquad(a_\chi<\infty).
 \end{aligned}                                                      \tag{1}
$$
特别在 $a_\chi=\gamma$ 的任一非零荷上，真实密度为 $\exp[-(\rho+o(1))L]$，按 $Q_n$ 依概率读取。这也适用于不在最初激活表内而由实际高度下确界达到 $\gamma$ 的荷。

在 $Q_n$ 图中 $[\sqrt{k_n}]=\sqrt k$，各个总荷指标都有二阶强收敛，因有限表的乘积有此性质，表外质量可由各单侧边缘控制。真空支撑上 $0<k<\infty$，给第一行。确切地，先用有界连续截断读 $\sqrt{k_n}$，然后趋向零或无穷。另两行取整面向量为相应总荷指标，真律代表是该指标除以 $\sqrt{k_n}$，平方乘真律就是 $Q_n$ 的限制。按[全非磁整面下限 (3)](../activation/floor.md#送到整面)和[对应荷的高度上盖](../activation/threshold.md)即得。特别有
$$
   \liminf L^{-1}D(Q_n\Vert P_n)\ \ge\ \rho\, Q\{q\ne0\},
$$
用 $Q_n[(\log k_n)_+]\le1$。在[双中位数时刻](bracket.md#在整面真正使用两个边界)对该处 $\chi$ 及其共轭，还有
$$
  \lim_{K\to\infty}\limsup Q_n\{q_n=\chi,\
                k_n\notin[(KM)^{-2},(K/N)^2]\}=0 .                  \tag{2}
$$

## 同一余面上的有限张表

给每个孔 $i$ 预定有限多个标签 $\ell_i^j\in\Gamma$，下标 $j$ 允许随孔取不同的有限指标集。只读一次 $z$，给定 $z$ 后对每个 $(i,j)$ 独立按 $P_n(dx_i\mid z)$ 取 $x_i^j$。则
$$
 \begin{split}
 &\lim\Pr\{\ell_{i,n}(x_i^j,z)=\ell_i^j\ \text{对全部 }(i,j)\}\\
 &\hspace{25mm}=\int\prod_{i,j}\mu_{i,c}\{\ell_i=\ell_i^j\}\,\pi(dc)>0 .
 \end{split}                                                       \tag{3}
$$
确实给定 $z$ 的边缘概率是各单侧指标向 $Z$ 的投影，正则性给二阶收敛，严格正用[各孔满支撑 (2)](polyhole.md#条件积与总荷)。给定上式的成功事件以后，在**每个**顶点 $(x_1^{j_1},\ldots,x_m^{j_m},z)$ 同时有
$$
      b_n\in
        \begin{cases}
          [-\eta,\eta],& t=0,\\
          [\rho-\eta,\,2a_t+\eta],&t\ne0 ,
        \end{cases}
         \qquad t=\sum_i\ell_i^{j_i},                              \tag{4}
$$
概率趋一。因为未加成功条件时每个顶点都是 $Q_n$，只需有限次用 (1)，再除以正概率。允许 $a_t=\infty$，此时仅有下界。也可以在几乎每个极限 $c$ 上分开读 (3) 的正条件质量。具体在实际 $z$ 的概率下，成功条件概率的倒数紧，取倒数前可把零记为无穷；而 (4) 失败与成功的交集的条件概率趋于零。因此对任一 $\delta>0$ 可在 $z$ 的真质量至少 $1-\delta$ 上留固定正的条件成功下界，并令给定成功后的失败概率趋零。
