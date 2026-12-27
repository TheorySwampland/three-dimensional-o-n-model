# 固定全部无色配对后正交平方模的相对熵严格收缩

**研究推导，待复核。** 对[短自由柱的单向检验](channel.md)有一部分无条件的严格收缩。给定无色 Taylor 重数及全部配对，不给颜色、停留时间。两张正交平方模表之间的相对熵收缩系数至多 $k/(N-k)$，不随重数、圈长度、重访次数或图改变。因而若普通自由盒定心失败，则对相应的实际似然输入，几乎全部相对熵都已经出现在无色配对表上。

## 任意有限图上的结论

取 $N$ 分量单位球面零场铁磁模型，$1\le k<N/2$，$X,Y$ 是两块正交 $k$ 维空间的平方长度全表。用[无色圈、标号及平方长度](../manyaxis/loop.md#无色圈、标签及长度)表示普通律 $Q$。记 $\mathcal G$ 为普通无色圈形状，保留边重数、编号和配对，不保留任何标号。取 $f(X)\ge0$，$Qf=1$，$dR=f(X)dQ$。则
$$
 \boxed{\quad
     D(R_{Y,\mathcal G}\Vert Q_{Y,\mathcal G})
          \le \lambda D(R_X\Vert Q_X)
                  +(1-\lambda)D(R_{\mathcal G}\Vert Q_{\mathcal G}),
                   \qquad \lambda=\frac{k}{N-k}<1 .
        \quad}                                                       \tag{1}
$$
事实上对每份给定的 $\mathcal G$，在其条件概率上从 $X$ 到 $Y$ 的同一收缩系数至多为 $\lambda$。因此可以按 $R_{\mathcal G}$ 加权这些条件相对熵。给定形状时，$X$ 和 $Y$ 各自的一点边缘一般不再是原始 Beta 律。证明需要平均**未选中第一块的圈**的分色，不能对任意固定两份颜色同时要求这个常数。

## 一个方向的 Dirichlet 熵比较

先设一批位置 $i$ 独立，各有一份 Dirichlet 向量 $(x_i,y_i,1-x_i-y_i)$，参数 $(a_i,b_i,c_i)$ 严格正。全体参考记 $\pi$。置 $g(y)=E_\pi[h(x)\mid y]$，$h\ge0$。用齐次熵 $\operatorname{Ent}_\pi h=\pi(h\log h)-(\pi h)\log(\pi h)$。则存在只读 $h$ 和 $(a_i,b_i+c_i)$ 的非负数 $D_i(h)$，使
$$
    \boxed{\quad
     \operatorname{Ent}_\pi h=\sum_i D_i(h),\qquad
     \operatorname{Ent}_\pi g
                       \le\sum_i \frac{b_i}{b_i+c_i}D_i(h) .
       \quad}                                                        \tag{2}
$$
这里一方面不取各点最差比例，另一方面右端的 $D_i$ 不依赖 $b_i,c_i$ 如何分割。

先取正多项式 $h$。在第 $i$ 点用 $x_i$ 的 Jacobi 生成元
$$
    L^x_i=x_i(1-x_i)\partial_{ii}
            +(a_i-(a_i+b_i+c_i)x_i)\partial_i ,
$$
$L^y_i$ 把 $x_i,a_i$ 换成 $y_i,b_i$，总参数不变。令 $h_t$ 为各 $L^x_i$ 和的半群作用在 $h$ 上，$g_t$ 同理。按[单纯形扩散](dirichlet.md#任意正参数的单纯形)，各分量的多项式代数对全扩散封闭，且全扩散自伴。由此
$$
                        g_t(y)=E_\pi[h_t(x)\mid y].
$$
也可以只在单项式上检查，给定 $y_i$ 后的 $x_i$ 是 $1-y_i$ 乘一份独立 $\mathrm{Beta}(a_i,c_i)$。条件积分求导及加权 Cauchy 给
$$
     y_i(1-y_i)\frac{|\partial_i g_t|^2}{g_t}
           \le E_\pi\left[
              \frac{y_i}{1-y_i}x_i^2\,
                   \frac{|\partial_i h_t|^2}{h_t}\ \middle|\ y\right].
$$
再给定 $x$，令 $V_i=y_i/(1-x_i)$，则 $V_i\sim\mathrm{Beta}(b_i,c_i)$，且
$$
       \frac{y_i x_i^2}{(1-y_i)x_i(1-x_i)}
                  =\frac{x_i V_i}{1-(1-x_i)V_i}\le V_i .
$$
故上述右端对 $\pi$ 的积分至多是
$\frac{b_i}{b_i+c_i}\pi[x_i(1-x_i)|\partial_i h_t|^2/h_t]$。取
$$
             D_i(h)=\int_0^\infty \pi\!\left[
                 x_i(1-x_i)\frac{|\partial_i h_t|^2}{h_t}\right]dt .
$$
Jacobi 半群的熵导数由分部积分给出，极限为常数，故对 $x,y$ 各积分一次即得 (2)。只用多项式时不涉及端点正则性。对一般 $h$ 可先使用有界正逼近，因给定的 $(a_i,b_i+c_i)$ 使 $\sum D_i$ 固定为熵，取逼近中的共同子列得到各非负极限。若 $h$ 有有限熵，可先截断到正有界区间，再按 $L^1$ 及熵收敛逼近；条件均值的熵用下半连续性。特别对下文有限多种分色，能使用完全相同的 $D_i(h)$。

## 先抽哪一批圈

记 $\alpha=N/2,\ p=k/2$。固定 $\mathcal G$，令 $I,J$ 分别是第一块、第二块的圈集合。普通律下逐圈独立，先以概率 $p/\alpha$ 纳入 $I$；若未选，则再以概率 $\lambda=p/(\alpha-p)$ 纳入 $J$。写 $m_i$ 为所有圈在 $i$ 的来访数，$m_i^I,m_i^J$ 只计相应集合。给定 $I,J$ 后，逐点独立取
$$
        (X_i,Y_i,1-X_i-Y_i)\sim
            {\rm Dirichlet}\big(
               p+m_i^I,\ p+m_i^J,\
                         \alpha-2p+m_i-m_i^I-m_i^J\big).
$$
因此 $X$ 的条件边缘只读 $I$，$Y$ 的只读 $J$。乘 $f(X)$ 后，$J$ 给定 $I$ 的律完全不变。这一步只要求 $\mathcal G$ 已固定。

先看 $I\to J$。这个逐圈通道等价于以概率 $\lambda$ 输出第一枚指示的反号，即 $1-\mathbf1_{\gamma\in I}$，否则输出零。若把是否取得反号也读出，则是独立地保留概率 $\lambda$ 的部分输入。关于乘积参考，其输出相对熵不超过输入相对熵的 $\lambda$ 倍。具体按固定顺序在保留集内分解熵，每项给定其前面保留的输入；多给前面未保留的输入，由凸性只会增加这份平均条件熵。每个指标被保留的概率是 $\lambda$，故求和即得
$$
                       D(R_J\Vert Q_J)\le\lambda D(R_I\Vert Q_I).
                                                                    \tag{3}
$$
此段各概率均按固定 $\mathcal G$ 归一。

对给定的 $I,J$，从 $X$ 到 $Y$ 用 (2)，输入为 $h=f/E_Q[f\mid I]$。因为 $R_{X|I,J}=R_{X|I}$，右端的 $D_i(h)$ 只读 $I$，不用 $J$。取 $J$ 给定 $I$ 的平均，
$$
          E\!\left[\frac{p+m_i^J}{\alpha-p+m_i-m_i^I}
                          \ \middle|\ I\right]
                 =\frac{p+\lambda(m_i-m_i^I)}
                                {\alpha-p+m_i-m_i^I}=\lambda .
$$
这里即使一条圈在同一点反复来访，每次访问的期望都按同一个 $\lambda$。因此
$$
       E_R D(R_{Y|I,J}\Vert Q_{Y|J})
                    \le \lambda E_R D(R_{X|I}\Vert Q_{X|I}).
$$
左边用 $Q_{Y|I,J}=Q_{Y|J}$；再由凸性可忘掉 $I$。与 (3) 相加，得到
$$
         D(R_Y\Vert Q_Y)\le D(R_{Y,J}\Vert Q_{Y,J})
             \le \lambda D(R_{X,I}\Vert Q_{X,I})
             =\lambda D(R_X\Vert Q_X).
$$
末式因为输入倾斜只读 $X$。回到随机 $\mathcal G$，若给定后的 $f$ 不归一，按各自 $E_Q[f\mid\mathcal G]$ 归一即可，零质量表跳过。熵分解给 (1)。

## 固定中心异常必须留下的形状熵

在[三层嵌套](channel.md#短柱上的一次更新)中取实际的 $f=dP_{X^+}/dQ_{X^+}$，以 $X$ 表短柱的**完整**平方模表，$f$ 只读其中的 $X^+$。此时 $D(R_X\Vert Q_X)=D_{I^+}$。由 (1) 和数据处理，
$$
    \boxed{\quad
      \Delta(I^+)\ge (1-\lambda)
         \big[D_{I^+}-D(R_{\mathcal G}\Vert Q_{\mathcal G})\big] .
             \quad}                                                \tag{4}
$$
若在这些带上能证 $D(R_{\mathcal G}\Vert Q_{\mathcal G})\le
 (1-\epsilon_L)D_{I^+}+b_L$，其中 $\epsilon_L^2\log L\to\infty$，$b_L=o(\epsilon_L L\log L)$，则由[所需的下降量](channel.md#定心所需的下降量)已足以定心。这里不要求沿薄化曲线控制任意实参数，也不要求处理任何辅助图。只用整数 $N$，普通短柱，未标号、未给时间的普通配对表。

反向，若 $P_L+P_{3L}-2P_{2L}\ge c L\log L$，则至少有一个带满足
$$
        D_{I^+}\ge c' L\log L,\qquad
        \frac{D_{I^+}-D(R_{\mathcal G}\Vert Q_{\mathcal G})}
                           {D_{I^+}}
                                      \le \frac{C}{\sqrt{\log L}} .    \tag{5}
$$
事实上所有带的单表熵均不小于核心亲和度给的 $q-O(S/L)$。若 (5) 第二式反向严格成立于全部带，取 $\epsilon=C(1-\lambda)/\sqrt{\log L}$，在[几何缓冲](entropy.md#几何分配缓冲)中令加性误差为零，得核心熵至多 $C_0 L/\epsilon^2$。取固定 $C$ 充分大即矛盾。该必要条件尚未排除。
