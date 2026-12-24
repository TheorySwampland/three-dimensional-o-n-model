# 标量双流中的二点增量与端点磁化之比

**研究推导，待复核。** 取[标量纵向增量](triangle.md)的模型。包括任意有限铁磁 Ising 图，及独立球面单点先验、指数
$$
 \sum_{ij} J_{ij}X_iX_j
           +\sum_i (u_i X_i^2+h_i X_i+v_i Y_i)
$$
的图。后者各点 $X,Y$ 为两根坐标，$N\ge3$ 时 $v_i$ 任意实数，$N=2$ 时取 $v_i=0$。各 $J,u,h$ 非负。允许每点将纵向坐标乘固定非负系数。记
$$
 m_a=\langle X_a\rangle_h,\quad G_{ab}=\langle X_aX_b\rangle_h,\quad
 C_{aj}=G_{aj}-m_a m_j,\quad
 \Delta_{ab}=G_{ab}-G_{ab}^0,\qquad
 G_{ab}^0=\langle X_aX_b\rangle_0 .
$$
下标零只撤去全部纵向一次场。对任意有标号的 $a,b,j$，允许重合，有
$$
 \boxed{\quad
       m_a\,\partial_{h_j}\Delta_{ab}-\Delta_{ab}\,\partial_{h_j}m_a
                      \ \ge\ 0.
       \quad}                                                        \tag{1}
$$
于是 $m_a>0$ 时，$\Delta_{ab}/m_a$ 沿每一处非负纵向场都不减。$a,b$ 可对换。取 $a=b$，便是单点二次矩增量与一次矩之比。这里的基准必须保留现有单点势、垂直场和纵向边。证明对普通 Ising 图也不要求两端对称。

## 两枚重合外腿

用[球面单坐标的双流置换](../disorder/tangle.md#两份图与切换)。两份场都是 $h$，场边接到同一鬼点。给有标号的四枚外腿 $a_1,b,a_2,j$，$a_1,a_2$ 在同一物理点。先全给第一份，以 $W$ 表示除以 $Z(h)^2$ 的图权，保留分支资料。每点若多个置换块则它们仍为不同图顶点。写 $\mathcal C$ 为鬼点所在分支，
$$
    E=\{a_1\longleftrightarrow b,\ a_2\longleftrightarrow j\},
      \qquad T=\langle X_a X_b X_j\rangle_h .
$$
由分支切换有
$$
         G_{ab}G_{aj}=W(E),\qquad
         m_a T=W(a_1\in\mathcal C).
$$
第一式将 $a_1,b$ 给第二份，其余两腿因分支奇偶也必须同支。第二式把 $a_1$ 和一枚鬼点腿给第二份，第一份也补一枚鬼点腿。给鬼点补两枚腿不改权重。

令 $I$ 为 $\mathcal C$ 中的物理外腿集。它的大小为零、二或四。全在鬼点支时两项相抵。恰有两枚时，$E$ 的质量只来自 $I=\{a_1,b\},\{a_2,j\}$，第二个读数的质量来自 $I=\{a_1,b\},\{a_1,j\},\{a_1,a_2\}$。交换两枚同点的 $a$ 腿保持权重，因而
$$
       G_{ab}G_{aj}-m_aT
          =W(E,\ I=\varnothing)-W(I=\{a_1,a_2\}).                    \tag{2}
$$
即使其它腿也在同一物理点，这个计算仍按标号进行。

## 同一份鬼点支

用两份无物理外腿的真空流抽取完整鬼点支，保留[删去已知分支的正混合](../disorder/tangle.md#删去已知分支)的参数。这里像[真空流障碍 (6)](../disorder/obstacle.md#两份真空流给出的障碍)一样删去鬼点支，余图纵场均为零。给定混合参数，两份余图分别记为 $1,2$，纵向二点记为 $K^{(1)},K^{(2)}$，包含残余缩放对外腿的影响。

因第一项的所有外腿均在鬼点支外，先在余图切换 $a_1,b$ 到第二份，再对余图求和，得
$$
           W(E,\ I=\varnothing)=
                          \mathbb E[K^{(2)}_{ab}K^{(1)}_{aj}].
$$
同理在两枚普通外腿的图上，由总质量去掉它们都在鬼点支的质量，
$$
                    C_{aj}=\mathbb E K^{(1)}_{aj}.
$$
两处是同一份真空鬼点支与正混合律。确实将外腿限在余块中后，已揭示部分不含外腿，所引局部权的分解对任意余腿数使用相同参数，余图无插入配分也相同。普通 Ising 情形直接删掉该分支的点。按所引[单点比较](../disorder/tangle.md#删去已知分支)，逐参数有
$$
                0\le K^{(2)}_{ab}\le G^0_{ab},\qquad K^{(1)}_{aj}\ge0.
$$
由 (2)，恰有非负分解
$$
 \begin{aligned}
    m_a\partial_{h_j}\Delta_{ab}-\Delta_{ab}\partial_{h_j}m_a
       &=G^0_{ab} C_{aj}-G_{ab}G_{aj}+m_aT\\
       &=\mathbb E[(G^0_{ab}-K^{(2)}_{ab})K^{(1)}_{aj}]
                         + W(I=\{a_1,a_2\}).
 \end{aligned}
$$
这就证明了 (1)。

## 应用范围

给定单轴全体振幅的符号图和给定[全部垂直高斯记录](../../../ising-to-o-n/work/phase-diagram/signal.md#一条件核)的单轴图都满足 (1)。一般条件图的 $G^0_{aa}$ 依赖记录。若取消记录，场强改变也会改变记录律。这里没有从逐记录的不等式推出完整球面模型的 $A/M$ 单调性。对完整的各向同性圆周模型，已有[共端点谐波比较](../thermal/terminal.md)及其[三阶下界](../disorder/ratio.md#结论)，用的是另一种两份角展开。
