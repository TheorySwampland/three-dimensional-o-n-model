# 整组槽和一根共同方向

**研究推导，待复核。** 在[整组禁止开路用槽](ban.md)的问题中，把全部禁用槽一次积分。用两套稳定多项式的耦合和一个 Gamma 变量证明，若跨组矩阵的秩至多一，则整组 Schur 比较成立。不要求禁用槽彼此独立，也不限制两边各自的秩。与[共同高斯方向](../fock/ray.md)的区别是只禁开路走入一组槽，真空仍任意穿过两组。

## 一般的等价式

令 $N\ge3$ 为整数，$\alpha=N/2$。给定槽集 $D,S$，写
$$
           G=\begin{pmatrix}A&U\\ U^\top&C\end{pmatrix}.
$$
假设 $G$ 有逐项非负的 Gram 分解，各对角元严格正。沿用[槽权](slot.md#两种开路权)和[禁用表](ban.md#只含一套边权的矩阵问题)，用 $H=H(G)$ 表全图响应，$K$ 只保留开路在 $D$ 中的部分。对任意对称矩阵 $A$，用 $Z$ 表同阶对角变量阵，定义
$$
       R_A=Z(I-AZ)^{-1},\qquad
       [F]_A=\left[\prod_i Z_{ii}\right]\det(I-AZ)^{-\alpha}F,\qquad
                 P(A)=[1]_A .
$$
右端方括号为取系数，$P(A)$ 即 $\alpha$ 积和式。对称矩阵变量 $W$ 还记 $h(W)=[R_W]_W$，是多项式矩阵，满足
$$
      \partial_s P(W+s vv^\top)|_{s=0}=\alpha v^\top h(W)v.
$$
下文的 $W=C+U^\top R_A U$ 依赖 $D$ 的形式变量，计算 $h$ 时另用 $S$ 的变量。

有恒等式
$$
  \boxed{\quad P(G)(H-K)=
       \left[
         \begin{pmatrix}R_A U\\ I\end{pmatrix}
              h(C+U^\top R_A U)
         \begin{pmatrix}U^\top R_A&I\end{pmatrix}
        \right]_A .\quad}                                            \tag{1}
$$
因此[整组比较 (3)](ban.md#只含一套边权的矩阵问题)等价于对每一实列 $f$ 成立
$$
  \boxed{\quad \min_{b\in\mathbb R^S}
        \big[(U^\top R_A f-b)^\top h(W)(U^\top R_A f-b)\big]_A
                            \ \le\ 0 . \quad}                         \tag{2}
$$
这里 $[\,\cdot\,]_A$ 是系数泛函，即使对形式平方也可给负值。

确实分块消去 $D$，全行列式分成 $A$ 和 $W$ 对应的两份行列式。$R_G$ 的 $DD$ 块是
$R_A+R_A U R_W U^\top R_A$，$DS$ 块是 $R_A U R_W$，$SS$ 块是 $R_W$。其中 $R_A$ 那一项配上全行列式正好只留禁用以后的开路，其余项先对 $S$ 取系数得到 (1)。$H_{SS}$ 正定由[平移 Gram 阵](ban.md#只含一套边权的矩阵问题)。所以 (1) 对 $(f,-b)$ 的二次型可以取关于 $b$ 的最小值，给出 (2)。

## 秩一情形

若 $U=0$，(2) 取 $b=0$ 即可。若 $U=u v^\top$，$u,v$ 非负，以下证明 (2)，并且只在 $b=\lambda v$ 中取最小值就够。置
$$
    s=u^\top R_A u,\qquad
    d(s)=v^\top h(C+s vv^\top)v,\qquad
    \Phi(w)=\big[d(s)\exp(w^\top R_A u)\big]_A .
$$
因 $\Phi(0)=P(G)v^\top H_{SS}v>0$，限制后的最小值恰为
$$
       \partial_f^2\Phi(0)-(\partial_f\Phi(0))^2/\Phi(0)
                   =\Phi(0)\,\partial_f^2\log\Phi(0).
$$
所以只需 $\Phi$ 在非负正交象限对数凹。

定义两份实多项式
$$
       M(w,x)=[\exp((w+xu)^\top R_A u)]_A,\qquad
       Q(y)=[\exp(y v^\top R_C v)]_C .
$$
两者实稳定且系数非负。这是[槽平移的实稳定性](slot.md#起点的切线)，也见[分块平移](../fock/ray.md#每块只需一条有号方向)。分别用 $A,C$ 作高斯协方差参数，一根负荷平移固定为 $u,v$，对正荷平移作非负代换。公共原理只要逐项非负的 Gram 分解，退化阵可由加正对角取极限。

用行列式引理，
$$
 \begin{aligned}
     P(C+s vv^\top)&=[(1-s v^\top R_C v)^{-\alpha}]_C
               =\sum_{j\ge0}\frac{(\alpha)_j}{j!}Q^{(j)}(0)s^j,\\
     d(s)&=\frac1\alpha\frac d{ds}P(C+s vv^\top)
               =\sum_{j\ge0}\frac{(\alpha+1)_j}{j!}Q^{(j+1)}(0)s^j.
 \end{aligned}
$$
$(a)_j$ 为升阶乘。将它作为率一 Gamma 的矩，得到
$$
       \Phi(w)=\frac1{\Gamma(\alpha+1)}
          \int_0^\infty r^\alpha e^{-r}
            \left.Q'(r\partial_x)M(w,x)\right|_{x=0}\,dr .           \tag{3}
$$
此处所有和均有限。

关键在于 (3) 的多项式部分关于 $(r,w)$ **共同实稳定**。因为 $Q'$ 全部根为负实数，$Q'(0)>0$，可将算子分成正常数和若干因子
$$
                             1+c r\partial_x,\qquad c>0 .
$$
每个因子对已经依赖 $r$ 的实稳定式也保稳定。把 $r,w$ 各变量都取在开上半平面，作为 $x$ 的多项式只有闭下半平面内的根。在上半平面点其对数导数的虚部非正，不可能等于 $-1/(c r)$。依次使用再令 $x=0$ 即得，常数项保证不恒零。式中各系数仍非负。

非负系数实稳定多项式在正象限对数凹，可用[实稳定式的齐次化](../traceaxis/active.md)后沿任意实方向取对数二阶导。乘上 $r^\alpha e^{-r}$ 仍共同对数凹。对 $r$ 积分由 Prékopa 不等式仍对数凹，最后由 $\Phi(0)>0$ 取到原点。这就证明 (2)。

## 范围

在原图硬避开问题中，若切口两侧的直接耦合矩阵秩一，逆阵分块和重复槽都保留这个跨块秩，因而可用上述证明。原图的这种结论另见[秩一割](../continuation/ising/rank.md)。这里允许 $S$ 只包含某些物理点的部分槽，且 (1) 无须秩假设。

一般秩时 $h(C+U^\top R_A U)$ 有多个方向。(2) 中的 $b$ 是确定列，不能随着形式变量改变。把 $U$ 拆成若干非负列后，(3) 只控制每份单独存在时的对数曲率，未控制两份之间的交叉项。
