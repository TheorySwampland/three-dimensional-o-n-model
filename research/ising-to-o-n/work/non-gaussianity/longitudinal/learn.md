# 一块平方振幅可读出两个纵向涨落

**研究推导，待复核。** 在[大纵场的平方涨落](variance.md)的 W、(1) 型纪录和共同子列上，固定任意 $N\ge3$。将颜色正交分成 $A,B$ 两块，令 $P$ 是投到 $A$ 的投影，$d=\operatorname{tr}P,\ \lambda=d/N\in(0,1)$。取纵向单位向量 $n=n_A+n_B$，两部分分别是其两块投影。场为 $t X_n(f)$。给定全部点的第一块实际平方振幅
$$
           a_i=s_i^{\mathsf T}P s_i .
$$
这里是言明哪一组变量条件独立的有限图论证，可以在每个固定 $R,t$ 先取充分大偶周期图。没有用三、四分量才有的两块振幅 FKG。

## 线性预测只读一项

记 $D_T^\circ$、$X_c^\circ$ 是分别减去在该场下的真实均值，$p=G*f$。对任意实对称无迹 $T$ 和 $t>0$ 有
$$
  \boxed{\quad
     \lim_R
       \left\langle\left(
            X_{Tn}^\circ(pv)-\frac{D_T^\circ(v)}{\alpha t}
                      \right)^2\right\rangle_t
       = \frac{\operatorname{tr}(T^2)}{4\alpha^2 t^2}(v,v)_K .
       \quad}                                                       \tag{1}
$$
把[平方涨落 (3)](variance.md#只需单个颜色平面上的连通式)代入，三项中所有与 $t$ 无关的磁协方差恰好消去。这里 $p$ 是极限卷积，用该函数在格点上的取值。它光滑且在任何紧集有严格正下界，因为 $G$ 局部可积、处处离零为正，$f\ge0$ 不恒零且光滑紧支。于是任一光滑紧支实磁窗 $g$ 可用 $v=g/p$。

取 $T=P-\lambda I$。此时 $D_T(v)$ 只读 $a$，且
$$
            Tn=(1-\lambda)n_A-\lambda n_B .
$$
给定 $a$，两块角变量相互独立。场也按两块相加，因此
$$
 \boxed{\begin{aligned}
 \limsup_R\ \Big\langle
      &(1-\lambda)^2\operatorname{Var}_t(X_{n_A}(g)\mid a)
       +\lambda^2\operatorname{Var}_t(X_{n_B}(g)\mid a)
              \Big\rangle_t\\
      &\le
       \frac{d(N-d)}{4N\alpha^2 t^2}(g/p,g/p)_K .
 \end{aligned}}                                                     \tag{2}
$$
这是条件期望的最小平方误差性质。即使某一块仅占纵向的一个很小固定投影，也可在最后让 $t\to\infty$ 后除掉其长度。该块投影为零时，(2) 对它没有信息。特别地，当两块投影都不为零，同一幅 $a$ 使两块的纵向磁涨落**分别**可预测。读出两者差的线性预测不必本身就能分别读出两项。

同一组有限个磁窗可同时用 (2)。在先送格距再送 $t\to\infty$ 后，若 $n_A,n_B$ 均非零，取 $u=n_A/|n_A|,\ v'=n_B/|n_B|$，则
$$
  \big(\mathbb E_t[X_u^\circ(g)\mid a],
                    \mathbb E_t[X_{v'}^\circ(g)\mid a]\big)_g
$$
联合收敛到两份独立的协方差为 $G$ 的中心高斯读数。具体指对任意有界 Lipschitz 函数，其期望与目标值之差先取格距上极限再取场强极限为零。因为磁场本身按 W 及实指数一致可积性在每个固定场有此中心高斯极限，再用 (2)。各固定矩同理，条件 Jensen 和更高阶中心磁矩给出所需尾界。

## 一块内的横向响应

设 $n_A\ne0,\ d\ge2$。取 $u$ 如上和 $A$ 内的单位轴 $e\perp u$。给定 $a$ 后只转动 $u,e$ 平面，在 $X_e(g)$ 上积分分部得
$$
       t |n_A|\,\mathbb E_t[X_e(f)X_e(g)\mid a]
                               = \mathbb E_t[X_u(g)\mid a] .
$$
因此
$$
 \lim_{t\to\infty}\limsup_R
       \left\langle
       \left|t|n_A|\big(\mathbb E_t[X_e(f)X_e(g)\mid a]
                          -\langle X_e(f)X_e(g)\rangle_t\big)
                         -X_u^\circ(g)\right|^2
                          \right\rangle_t=0 .                       \tag{3}
$$
沿共同序列，横向条件响应的中心波动为 $1/(t|n_A|)$ 量级，读出的正是纵向磁涨落。若 $A$ 不含任何纵向分量，则不能用这条 Ward 式除以场强。给定两块分别有非零场时，(3) 中每块的横向轴也必须留在其本块内。

(2) 的量词适用于全振幅，(1) 预测的那个组合则仅用 $v$ 支撑中的振幅。前者沿任何足够大的有限周期图列成立，用于依赖整张有限图的后验时不需先声称无限体积中的角条件态唯一。它们都没有从零场磁 Wick 推出零场条件方差集中。
