# 只缺一只小圆盘的真整面已无隐分量

**条件定理，研究推导待复核。** 取[全格外测的内洞比较](../stress/outside.md)的三维 $\beta_\chi$ 自由 XY、非零全格距共形磁场、$B>0$、标准柱曲率及匹配单环。以 $\Pi$ 为第三坐标为零的无限格面。所有条件期望都取原格真角，不限报告。

取[点插入空间](../stress/tower.md)中任一磁不可见的 $A$，格距 $1/n$，代表 $A_n$ 放在 $(0,0,\lfloor hn\rfloor)$，$h>0$。只需有各固定充分小 $u>0$ 的 $m_{\lfloor un\rfloor}(A_n)$ 一致有界，无须限制次数。记
$$
                 a_n=E[A_n\mid\Pi].
$$
令 $D_n$ 是 $\Pi$ 去掉中心 $(\lfloor nz_1\rfloor,\lfloor nz_2\rfloor,0)$、半径 $\rho n$ 的面圆盘后的全部格点，任取固定 $z\in\mathbb R^2,\rho>0$。则
$$
 \boxed{\quad
 \big\|E[|a_n|\mid D_n]\big\|_2\longrightarrow0,\qquad
                  \big\|E[A_n\mid D_n]\big\|_2\longrightarrow0 .
 \quad}                                                             \tag{1}
$$
特别地，可以给出任意固定物理大小的整块平面真记录。若 $A$ 非零，给出完整无限平面时 $\|a_n\|_2$ 则有严格正极限，由[整层的 Markov 性](../../ising-ii/plane.md#整层-markov-性)及反射平方得出。故这种例外必须在漏掉任一固定小盘时都完全丢失。

## 小盘外的反射双孔比较

记 $R_0$ 为对 $\Pi$ 的格点反射。令 $F_n$ 为 $Q_{\delta n}$ 内一组边，$\delta$ 固定充分小，记
$$
            b_F=\frac{\exp(-\sum_{e\in F}J_e s_{e_-}\cdot s_{e_+})}
                         {E\exp(-\sum_{e\in F}J_e s_{e_-}\cdot s_{e_+})}.
$$
$t=(t_1,t_2,t_3)$ 满足 $t_3>4\delta$。写 $b_n(t)$ 为把 $F_n$ 移到 $[nt]$ 的归一删边因子，$[nt]$ 取最近格点。对任一 $D_n$ 可测的事件 $L_n$，若 $p(L_n)\to0$，则
$$
            E[ \mathbf1_{L_n} b_n(t) R_0 b_n(t)]\to0.                \tag{2}
$$
这里 $p$ 为全格自由态，$\delta$ 的小量只须依赖 $\rho$ 和[内洞比较 (3)](../stress/outside.md)的门槛 $D$。

先取非空开集
$$
       |(t_1,t_2)-z|<\rho/(100D),\qquad
                  5\delta<t_3<\rho/(100D).
$$
把两组删边一起纳入盘心附近的半径 $\rho n/(10D)$ 的格盒，则 $L_n$ 属于此盒的 $D$ 倍盒外。联合删边后的 $L_n$ 概率由[内洞比较](../stress/outside.md)趋零。两个归一因子的乘积均值由[互离删边比较](../smoothing/pair.md#反向比较的方向)一致有界，故得 (2)。

再作解析传播。以 $b_n$ 的原始位置为参考，在每个 $t_3>4\delta$ 的小邻域先把它平移到时间 $\lfloor 2\delta n\rfloor$，记所得上半空间的反射向量为 $v_n$，范数由同一删边比较一致有界。把 $\mathbf1_{L_n}$ 在时间零层的乘法记为 $P_n$，它是收缩。可先对有限记录作乘法，再用整层条件期望取极限。依[转移的谱锥](../../ward/flux/cone.md#联合谱的下界)，
$$
  u_n(w)=
     \exp\!\left(- (n w_3-\lfloor 2\delta n\rfloor)H
                             +\mathrm i n(w_1 P_1+w_2 P_2)\right)v_n
$$
在上述实参数附近的一份共同复邻域全纯且一致有界，这里 $P_1,P_2$ 表切向动量。于是
$$
                        \langle u_n(\overline w),P_n u_n(w)\rangle
$$
按第一槽共轭的约定全纯，实格点处即 (2) 左侧。在大于四倍小半径的连通实半空间的任意紧子集，取共同子列使之局部一致收敛，由 Cauchy 估计近格点取整无影响。任何极限在上述开集为零，故处处为零。这证明 (2)。只用稀有事件在**一小片平移位置**上能完全避开双孔，没有把整面塞进单个半空间的一侧。

## 对条件均值取平方

取 $t=(0,0,h)$，$\delta<h/5$ 并满足上节的小量要求。取 $s=\lfloor \delta n/16\rfloor$，令 $F_n$ 为 $Q_{8s}$ 的穿界边。对每个非负的整面测试 $H_0$ 有
$$
     E[|a_n|H_0]\le C m_s(A_n)\, E[b_n(t)H_0].                      \tag{3}
$$
事实上先在 $A_n$ 自己的 $s$ 外壳换成预测，取绝对值。对该壳和 $\Pi$ 同时读，在 $4s,8s$ 切两次。由[固定比例删边支配](../../ising-ii/annulus/twist.md#任意记录与删边集合)，原联合边缘受切后边缘的常数倍上盖。切后内端恰付 $m_s(A_n)$，外端只相当于切 $8s$ 一次。这与[双切比较的内端估计](fourth.md#一次内外两切)相同。无限层可先在有限片上做。

由 (3)，$|a_n|\le C' E[b_n(t)\mid\Pi]$。所以对任一 $D_n$ 可测事件有
$$
     E\left[\mathbf1_{L_n}E[|a_n|\mid D_n]^2\right]
       \le (C')^2 E\left[\mathbf1_{L_n}E[b_n(t)\mid\Pi]^2\right]
       =(C')^2 E[\mathbf1_{L_n}b_n(t)R_0 b_n(t)] .
$$
末式使用整层分隔和对称。按 (2)，这给出缺盘预测的平方一致可积。再由[真空外壳消失](../stress/vacuum.md)，$E|a_n|\to0$，因为整面属于 $A_n$ 外一份固定正距记录。取 $L_n=\{E[|a_n|\mid D_n]>\epsilon\}$，先送 $n$ 再送 $\epsilon$ 即得 (1)。

同一证明对一般满足固定小比例预测有界的代表，给出 $E[|a_n|\mid D_n]$ 的平方一致可积。若 $A$ 非零且不可见，令 $G_n$ 为任意非负 $D_n$ 可测函数且 $\sup_n\|G_n\|_2<\infty$，则 $E[|a_n|G_n]\to0$。这包括在同一时间面上、物理支撑只占有界区域的任意二阶单位向量。
