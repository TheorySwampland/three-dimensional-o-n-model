# 隔着一条空带的余图单点响应

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期端点](../../continuity/endpoint.md)的平移不变态。写 $\xi_j$ 为第一轴第 $j$ 层真实自旋，$X=\sqrt2 s^1$，$G(i,j)=\mathbb E X_i X_j$，$g_d=G(0,d e_1)$，$X_d^{\rm sum}=\sum_{i\in Q_d}G(0,i)$，$a_d=\sqrt{X_d^{\rm sum}/d^3}$。下述结论不要求 W。

## 在同一侧另给一份远处读数

令 $d\ge1$ 为整数，$u_1=d$，$F$ 是 $x_1\ge2d$ 上的任意读数。对固定 $p\ge2$ 和 $\zeta>0$ 有
$$
 \boxed{\quad
    \|\mathbb E[X_u F\mid\xi_0]\|_p
                 \le C_{p,\zeta} d^\zeta a_d\,\|F\|_{4p}.
                 \quad}                                             \tag{1}
$$
若 $N=3,4$，还可把 $C_{p,\zeta}d^\zeta a_d$ 换成
$$
       C_p d^{-(1+\epsilon)/2}
         \quad\text{或}\quad
       C_p a_d
              \quad\text{只在向外条件下} .                           \tag{2}
$$
前者用[严格磁幂](../summable/strict.md#结论)的 $\epsilon$，可先将其取小到小于一，后者的[向外条件](../slow/strip.md#向外的条件)要求某个固定 $\delta>0$ 有 $g_l\lesssim a_d^2(d/l)^{1+\delta}$ 对所有 $l\ge d$ 成立。和[单点条件预测](../../large-charge/pointprediction.md#结论)相比，这里让 $F$ 紧接在第二条空带之后。

## 插入位置的格差

在整层二阶空间中令 $T$ 为正转移，$U^b$ 为层内平移，$M_X$ 是零层原点的乘子。记
$$
         A(i)=T^{i_1}U^{i_\perp} M_X U^{-i_\perp}T^{2d-i_1} .
$$
由整层 Markov 性，$A(i)$ 作用于平移到零层的 $\mathbb E[F\mid\xi_{2d}]$，给出 $\mathbb E[X_i F\mid\xi_0]$。若干一阶单位格差的乘积 $\nabla^k$ 可选任意坐标和正反方向。要求格差涉及的位置在 $Q_{\lfloor d/3\rfloor}(u)$。当 $d$ 相对 $k$ 充分大时，
$$
                \|\nabla^k A(i)\|\le C_k d^{-k} L_d ,              \tag{3}
$$
其中总可取 $L_d=1$。$N=3,4$ 时可分别取 (2) 的两个尺度量。

确实将 $T^{\lfloor d/4\rfloor} M_X T^{\lfloor d/4\rfloor}$ 固定在中间。它的算子范数由有界性或[单点磁插入 (1)](point.md#结论)控制。用向外条件时，行和中距小于 $d$ 的固定几项由[轴值与盒和](../../large-charge/tensorhardy.md#轴值和与盒内和)控制。对两侧用离散 Leibniz 展开，每个法向格差在一侧留下一个 $I-T$ 因子，每个切向格差留下一个 $I-U^{\pm e_j}$ 因子。正转移和[谱锥](../../ward/flux/cone.md#联合谱的下界)使所有这些乘子都为 $O(1-\lambda)$，$\lambda$ 为 $T$ 的联合谱值。
每侧还有至少 $d/4$ 步真实转移，故 $m$ 个格差只付 $C_m d^{-m}$。即得 (3)。

## 从格差回到任意固定阶

记 $H_r$ 为在位置上以 $Q_r$ 作均匀平均的算子，$P_r=I-(I-H_r)^k$。用 $r$ 从不超过 $d/(10k)$ 的最大二进整数递减到一，再取零。记
$$
                J_r=\mathbb E[(P_r X)_u F\mid\xi_0].
$$
把 $(I-H_r)^k$ 展开为 $k$ 个格差的平均，每个格差再沿坐标路写成至多 $3r$ 个一阶差之和。由 (3)，
$$
           \|J_0-J_r\|_2
               \le C_k(r/d)^k L_d\,\|F\|_2 .                        \tag{4}
$$
另一方面 $P_r$ 的总变差至多 $C_k$，每项绝对值至多 $C_k(1+r)^{-3}$，且支撑在 $Q_{kr}$。用各项绝对值支配偶阶矩，再用[单窗高斯上界](../amplitude/tilt.md#一根外腿的高阶相对估计)，$2\le q\le 2p$ 时，
$$
            \|J_r\|_q\le C_{k,p} a_{1\vee r}\,\|F\|_{4p}.           \tag{5}
$$
确实正窗的方差由普通核在两倍支撑内的行和乘最大权及总权控制。半径每放大固定倍数，盒和至多放大常数倍，可用轴值与盒和比较及单调性。

取 $0<\theta<1/(2p)$ 且 $3\theta/2<\zeta$，令 $1/p=\theta/2+(1-\theta)/q$。相邻的 $J_r$ 与 $J_{\lfloor r/2\rfloor}$ 作差，以 (4) 和 (5) 插值。对 (1)，用 $a_{1\vee\lfloor r/2\rfloor}\lesssim a_d(d/r)^{3/2}$ 及 $a_d\gtrsim d^{-3/2}$，其 $p$ 阶范数至多
$$
   C_{k,p}d^\zeta a_d
          (r/d)^{k\theta-(3/2)(1-\theta)}\|F\|_{4p} .
$$
对 (2)，按所选的 $L_d$ 都有 $a_{1\vee\lfloor r/2\rfloor}\lesssim L_d(d/r)^{3/2}$，因此上述 $d^\zeta a_d$ 可以整个换成 $L_d$。取 $k\theta>2$，按 $r$ 求和，再用 (5) 控制最初的粗窗，即得结论。有限小的 $d$ 用 $|X|\le\sqrt2$ 即可。

## 任意首达前缀的余图

从支在负半空间的非负有限支起窗 $w$ 出发，读普通桥到首次进入零层，尚未读入步点的停留。可取任意按该前缀而定的 $[0,1]$ 筛选，并要求到达点属于一份有限集 $S$。用 $d\nu$ 表[不带终窗的前缀质量](../traceaxis/active.md#普通链的绝对时间)，包含筛选。$q$ 是扣完前缀实际时间后的平方半径，$G_q$ 是余图二点。给有限个 $u_j,f_j$，其中 $u_{j,1}=d$，$f_j$ 为第一坐标不小于 $2d$ 的非负有限支磁窗。
记 $\theta$ 为过零层的反射，另令 $A_d=d^\zeta a_d$ 或 (2) 的任一种可用尺度。则
$$
 \boxed{\quad
    \int \max_{j\le J}|G_q(u_j,f_j)|^p\,d\nu
      \le C_{p,\zeta}\sqrt{|S|\,G(w,\theta w)}
           \, A_d^p
                  \left(\sum_{j\le J}G(f_j,f_j)^p\right)^{1/2}.
             \quad}                                                 \tag{6}
$$
特别当 $|S|,J,G(w,\theta w),1/\|\nu\|$ 都至多为 $d$ 的固定幂时，按 $\nu$ 自身质量归一后，从 $A_d$ 到最大响应只须付任意小的幂，甚至可把异常概率压到任意固定负幂。这里把每个终窗先按 $G(f_j,f_j)=1$ 定标。上式允许根据已经看到的前缀选取 $j$。

具体地，用[带上的权函数](../replica/passage.md#给定两层的算子) $D_\gamma$ 表示前缀，在其中乘起窗、筛选和截至入步的全部步权，不含入步点的停留和磁标签。记 $W_y(\xi_0)$ 为在 $y\in S$ 首达的各份 $D_\gamma$ 对停留积分、步列求和后给定零层的条件均值。先作有限截断，再单调放开。由整层条件独立及反射，
$$
       \sum_{y\in S}\mathbb E W_y=\|\nu\|,\qquad
       \sum_{y\in S}\mathbb E W_y^2\le C G(w,\theta w).               \tag{7}
$$
确实第二项接合两条镜射前缀，各自已用位置在零层的不同开侧。给公共到达点 $y$ 添加一次停留，只改动其邻接边，积分后的下界为正常数乘原权，见[接缝公式 (2)](../replica/passage.md#接缝与乘积)。
合成路中零层只经过一次，故接点及两段可唯一恢复。

对每一条前缀，$D_\gamma$ 只读非正半空间。于是以 $\mathbb E D_\gamma$ 归一的倾斜自旋律下，$G_q(u_j,f_j)$ 正是
$$
                H_j=\mathbb E[X_{u_j}X_{f_j}\mid\xi_0]
$$
的均值。这里未动侧上的所有实际半径均为一，右侧仍是旧图中的条件期望。故由 Jensen、(7) 和 Cauchy，
$$
 \begin{aligned}
    \int \max_j |G_q(u_j,f_j)|^p\,d\nu
      &\le \mathbb E\left[(\sum_y W_y)\max_j |H_j|^p\right]\\
      &\le C \sqrt{|S| G(w,\theta w)}
                    \left(\sum_j \|H_j\|_{2p}^{2p}\right)^{1/2}.
 \end{aligned}
$$
用 (1) 或 (2) 及单窗矩界即得 (6)。

以上结论尚不适用于把 $u_j$ 换成真实入步点 $y$。这需要从距离 $d$ 回到距离零，并保持远磁窗中的响应。仅靠 (7) 和零层上的 $L^p$ 控制，无法消去 $X_y$ 在该层已有的单点涨落。
