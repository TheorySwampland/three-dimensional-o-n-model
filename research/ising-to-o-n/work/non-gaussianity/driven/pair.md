# 只含跨窗桥的实测度与计数偏置

**研究推导，待复核。** 取 W 的磁定标子列，$N\ge2$，先取热力学极限。$g,h$ 是任意两枚固定非零光滑非负紧支窗，含普通格点单位；它们的支撑可以互离。记
$$
             c=\langle g,G h\rangle>0 .
$$
本页允许 $c$ 很小。使用不混入同窗桥的测度，不要求两端都是同一正实场的端点。复数只用来作配对筛选。

## 一簇跨窗桥

各实轴带 $\sqrt2$，取两实色 $X_1,X_2$，令 $z=(X_1+\mathrm iX_2)/\sqrt2$。对任意正的半径平方表 $q$，设
$$
        P_q(s)=\left\langle
              \exp\big(\sqrt{s}(z_g+\bar z_h)\big)
                      \right\rangle_q,\qquad s\ge0 .
$$
从 $q$ 起连续读 $k$ 条有编号、定向从 $g$ 到 $h$ 的[实际桥](../traceaxis/active.md#普通链的绝对时间)。全部读数均按未归一质量，逐次扣除已读时间，所得可交换测度记为 $\Pi_{k,q}$。$p_k=q-\sum_{i\le k}T_i$。精确有
$$
 \boxed{\begin{aligned}
       \|\Pi_{k,q}\|&=\frac1{k!}\langle z_g^k\bar z_h^k\rangle_q,\\
              P_q(s)&=\sum_{k\ge0}\frac{s^k}{k!}\|\Pi_{k,q}\|,\\
       \partial_s^j P_q(s)&=\int P_{p_j}(s)\,d\Pi_{j,q}.
 \end{aligned}}                                                       \tag{1}
$$
同号的复向量自配为零，异号内积一，所以只有 $k!$ 份跨窗双射，且所有双射给同一测度的质量。第三式用同一簇桥先读 $j$ 条，或直接逐项微分。虽然指数本身有复值，(1) 中的每个系数及每张图上的 $P_q$ 都非负，后者至少为一。

在 $q=1$ 下，给 $K=k$ 及其全部路径分配联合概率
$$
            d\mathbb P_s=\frac{s^k}{k!\,P_1(s)}d\Pi_{k,1} .
$$
固定实数 $b>0$，用 $s=b/c$。于是
$$
        c^{-k}\|\Pi_{k,1}\|\longrightarrow1,\qquad
        K\Longrightarrow{\rm Pois}(b),\qquad
        \mathbb E_s K\longrightarrow b,\quad
        \operatorname{Var}_s K\longrightarrow b .                    \tag{2}
$$
第一式由磁 Wick。其余式用 $\langle e^{\sqrt{s}(z_g+\bar z_h)}\rangle_1\to e^{sc}$ 及其固定次导数，先固定 $g,h,b$，绝对可积性只须实磁窗的指数矩。也可在 $[0,As]$，$A>1$，用母函数及正系数截尾。小 $c$ 时这里没有对格距提出一致要求。

## 投影到一条指定桥

置 $\Pi_{j,q}^{\,s}=(P_{p_j}(s)/P_q(s))\Pi_{j,q}$，$\mu_{gh}^{\,s}=\Pi_{1,1}^{\,s}$。它有如下两种读法。

* 给多桥概率乘 $(K)_j/b^j$，其中 $(K)_j=K(K-1)\cdots(K-j+1)$，再不放回均匀读 $j$ 个有序编号，所得正好是 $c^{-j}\Pi_{j,1}^{\,s}$。
* 给定任一已读资料 $\Gamma$，其零场正测度为 $\nu$，剩余正半径平方表为 $p$。若按 $P_p(s)$ 倾斜并归一，在 $p$ 上按同一规则再添随机数目的跨窗桥，则
$$
           \frac{\|\Pi_{1,p}^{\,s}\|}{c}
                   =\frac{\mathbb E[K\mid\Gamma]}{b}.
$$
这里 $K$ 只数新桥。若取 $\Gamma$ 为固定的 $j$ 条先读跨窗桥，倾斜后的边缘是归一化的 $\Pi_{j,1}^{\,s}$，$K$ 的母函数为 $\partial_s^jP_1(as)/\partial_s^jP_1(s)$，其中分子表示在 $as$ 处取导后代值，$a$ 是母函数变量。因此按 (2) 的同一取限，
$$
   \boxed{\quad
       \limsup_R\int
          \left|\frac{\|\Pi_{1,p_j}^{\,s}\|}{c}-1\right|^2
                           \frac{d\Pi_{j,1}^{\,s}}{c^j}
                        \le \frac1b .
          \quad}                                                      \tag{3}
$$
这是条件二阶矩收缩。对一般 $\Gamma$ 只要其计数均值和方差也有 (2) 的极限，同样有归一化后的 (3)。例如 $N\ge3$ 时可另读一条两端任意的普通桥，先用第三实色固定其两端，母函数按 (1) 多插该色的两枚磁腿，磁 Wick 仍给所需极限。读完这些额外桥以后，不对其路径另加选择就得到绝对误差的平均；随后可乘任意有界选择。

另一种直接的比较是给 $K\ge1$ 时每份样本任取一条均匀编号的桥，$K=0$ 不贡献质量。取任意模不超过一的单桥函数 $F$，有
$$
       \limsup_R \left|
          c^{-1}\int F\,d\mu_{gh}^{\,s}
             - \mathbb E_s\!\left[
                    \mathbf1_{\{K\ge1\}}\frac1K\sum_{i=1}^K F(\gamma_i)
                             \right]\right|
                         \le b^{-1/2}.
$$
误差只含 $\mathbb E_s|K/b-1|$。这两个投影都只付平均个数的负半次幂，即使 $c$ 趋小仍是如此。

## 同一密度的限制

给定原来一条零场桥 $\gamma$ 后，倾斜密度是 $P_{1-T_\gamma}(b/c)/P_1(b/c)$。未声称这个密度本身接近一。[混合实场](mix.md#混合密度)使用对整份和的 Jensen；在此可先按平面旋转投到总荷零，变为
$$
             \sum_{n\ge0}\frac{(b/c)^n}{(n!)^2}z_g^n\bar z_h^n .
$$
它仍有复值，例如固定 $n$ 的绝对二次矩包含 $c^{-2n}$。不能用 (3) 替换这里的去场费用。后续的[经验矩](cross.md)确定这簇桥中一枚指定桥的时间律。
