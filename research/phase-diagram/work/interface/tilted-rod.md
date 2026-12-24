# 逐投影角曲率的指数矩和全分量的穿通簇数

**研究推导，待复核。** 在三维零场最近邻单位球面模型取有限 $N\ge2$ 及 $m_*=0$。固定两根正交轴 $X,Y$，从[另开角场](frozen-rod.md)的第一张图读取平面外投影 $u$，用相应半径 $r_i=\sqrt{1-|u_i|^2}$ 在第二张图上计算齐向固定两端的角曲率 $K_u$。只要求原作用空带和该文的两图条件。相对于只估计平均值，以下也允许指数倾斜。令 $n$ 为所用连通集的点数。

* 在[同尺度空带](layer.md#同尺度的角代价)中，分离距离至少 $\delta R$，其中 $\delta>0$ 固定。对任意固定 $b>0$，
  $$
                \log\mathbb E e^{bK_u}=o_{\delta,b}(n).
  $$
* 在[连通集与远壁](../rod/path.md#结论)中，
  $$
                \log\mathbb E e^{bK_u}=o_b(n/\log R).
  $$

特别地，对自由有限图的球面模型，给第一色 $X$ 作通常符号开边。令 $I,O$ 为曲率所用两端，$M$ 为同时接触两端的不同开簇数。可以只在诱导子图 $D$ 中读分量，要求 $I\subseteq D$、$O\subseteq D$ 且 $O$ 包含 $D$ 的内边界。则
$$
           \boxed{\qquad
            \log\mathbb E 2^M\le
              \begin{cases}
                 o_\delta(n),&\text{同尺度},\\
                 o(n/\log R),&\text{连通集与远壁}.
              \end{cases}
            \qquad}                                                \tag{1}
$$
局部版本可沿自由有限图的任意穷竭传给参考态。若第一张图的外部角任意，(1) 仍适用于只用它的 $u$ 另抽一张自由圆周图再开边的实验，对实际第一色开边不作此断言。

## 放大偏移

对互不接触的边长 $\ell$ 的各盒 $B$，令 $a$ 在每盒的一个指定格轴上为常数 $t_B$，其余边为零。写 $\mathcal K_u$ 为固定 $u$ 的角二次型。由[冻结再平均的式 (3)](frozen-rod.md#固定半径和放回投影)，实际在最后使用 Jensen 以前已经得到
$$
        \log\mathbb E
           \exp\big(\tfrac12\mathcal K_u(a,a)\big)
                  \le\sum_B[\ell^3 g(t_B)+C_\beta\ell^2].          \tag{2}
$$
这里不改变外部参数，$g$ 是原 $N$ 分量的体化学势增压。确实，指数中的曲率一半以逐投影虚偏移对数配分比控制。配分比的**一次矩**才是该文把内部半径放回时所估计的量。

写 $w$ 为同尺度截断或对数截断的梯度，$w'$ 为按各盒、各格轴平均后的近似，$w'_k$ 为三个格轴的分量。由半正定性及原算子上界，
$$
        K_u\le 4\beta\|w-w'\|_2^2+
                        4\sum_{k=1}^3\mathcal K_u(w'_k,w'_k).
$$
对固定 $b$ 用三项 Hölder，再取 $\lambda^2\ge24b$。对每一项在 (2) 取 $a=\lambda w'_k$，用 $s\mapsto\log\mathbb E e^{s V}$ 的凸性缩回，得到
$$
    \log\mathbb E e^{bK_u}
       \le C_{\beta,b}\Big(
          \|w-w'\|_2^2+\omega(\lambda\|w'\|_\infty)\|w'\|_2^2+
                 \lambda^{-2}\sum_B\ell^2\Big),
       \qquad \omega(v)=\sup_{0<|t|\le v}\frac{g(t)}{t^2}.
$$
这与[分片式 (4)](../rod/box.md#分片近似)有同样的右边。两处都取 $\ell=\lfloor R^{3/5}\rfloor, \lambda=R^{4/5}$，沿用各自的几何估计即可。

## 冻结后计数

给定 $u$ 后，自由图的角是边强 $\beta r_i r_j$ 的铁磁 XY。开边率仍是同号时 $1-e^{-2\beta |X_i X_j|}$，其中 $X_i$ 是实际的球面分量。故[不同穿出簇的式 (1)](crossing.md#允许只在局部记录开闭)给
$$
                         \mathbb E[2^M\mid u]\le e^{\pi^2 K_u}.
$$
取 $b=\pi^2$ 得 (1)。证明只在同一张固定投影图上用 XY 的两色比较，未要求 $N-1$ 分量剩余方向的能量协方差符号。
