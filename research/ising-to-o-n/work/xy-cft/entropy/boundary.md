# 一次磁窗预测决定真外部的极限投影

三维自由 XY 在 $\beta_\chi$，有[非零全格距磁极限](../normalization.md)，假设[标准柱曲率](../../os/vector/twist.md)一致有界。本页只另用[一只真盒对外磁球的预测比较 (C)](projection.md)。这项条件只要求给定盒内真角时对**固定磁窗**没有多余的预测力。没有使用[两端皆真角的 (P)](grid.md)。以下为条件推导，待复核。

记 $D=Q_s$，$E=\overline D^{\,c}$，也可整体平移。$P_D$ 为投向 $L^2(\mathcal M(D))$ 的条件期望。真格上 $P_{D,a}$ 读 $D$ 内真角，$Q_{D,a}$ 读补集全部真角，原格取完备立方层。极限场内定义
$$
          \mathcal J_D=\sigma\{P_D G:\ G\in L^\infty(\mathcal M(E))\},
              \qquad \mathcal J_D\subset\mathcal M(D),
$$
按真实磁场律完备化。它是使内外磁场条件独立的最小盒内记录。取 $G$ 为固定有界连续外磁窗函数已足够。

## 强收敛

有
$$
       \boxed{\qquad Q_{D,a}\ \longrightarrow\
         \widetilde Q_D=P_{\mathcal M(E)\vee\mathcal J_D}
                          \quad\text{强收敛于 }L^2 .
          \qquad}                                                   \tag{1}
$$
收敛指在任一磁场收敛耦合中对全部固定有界连续柱函数的原格实现强收敛，等价地对有二阶强极限的全部实现也成立。$\mathcal J_D$ 是[真边界记录](projection.md#极限中的真边界记录)，现在与所取子列无关。它的每个二阶变量可由原格 $D$ 外的第一层真角强逼近，也可由内侧第一层强逼近。由[逐片平移](outside.md)，$\mathcal J_D$ 还蕴含于 $\mathcal M(E)$，以下证明不先用这一点。没有认定它是单层线性磁迹。

**第一步，保留预测。** 对 $G$ 为 $E$ 内的固定有界连续磁柱函数，$P_{D,a}G_a$ 强收敛至 $P_D G$，由 (C)。格点上这个预测只读 $D$ 内的第一格层。要以外层读取同一极限，先将原格 $D$ 扩大一格，使新内层落在原补集中。给定新盒的预测仍强收敛至 $P_D G$，由[(C) 的取整](projection.md#从一次报告到所有测试)。对生成变量作有限次有界连续函数复合，再取闭包。因此对任意 $H\in L^2(\mathcal J_D)$，可在两层分别强逼近，特别有
$$
                      Q_{D,a}H_a\longrightarrow H                  \tag{2}
$$
对 $H$ 的任意二阶强逼近 $H_a$ 成立。

**第二步，消去零预测。** 对有界 $F\in L^2(\mathcal M(D))$，若 $E[F\mid\mathcal M(E)]=0$，则
$$
                         Q_{D,a} F_a\to0                             \tag{3}
$$
对二阶强逼近成立。这里不要求 $F$ 的支撑距 $\partial D$ 有正隙。取 $0<b<1$，令 $F_b$ 为按尺度律向中心缩放 $b$ 倍后的变量，给定 $\mathcal M(\overline Q_{bs}^{\,c})$ 时仍有零预测。取 $bs<h<s$，有
$$
                      E[F_b\,\overline{\theta_h F_b}]=0 ,
$$
因反射后的变量可由 $\mathcal M(\overline Q_{bs}^{\,c})$ 读出。在 $Q_{bs}$ 内用一列有共同上界的连续磁柱函数二阶逼近 $F_b$。先送格距再送逼近，反射平方趋零。沿坏对角列使用[正比例单镜传递 (2)](close.md#正比例内盒的单镜传递)，或[六臂的全外部版本 (1)](../screen/inside.md#有固定尺寸的源)，得到 (3) 对 $F_b$ 的实现成立。一阶提升二阶只用逼近时的共同上界。最后令 $b\uparrow1$，在二阶中由伸缩强连续去掉 $b$，给 (3)。

对有界内变量 $V$，取 $F=V-E[V\mid\mathcal J_D]$，由 $\mathcal J_D$ 的定义正满足 (3) 的前提。合用 (2)，得
$$
              Q_{D,a}V_a\longrightarrow E[V\mid\mathcal J_D].
$$
对于一个内部柱函数乘一个外部柱函数，后者可以直接从 $Q_{D,a}$ 中提出。按 $\partial D$ 切开一般窗的二阶误差趋零，这些乘积稠密。由于内外在给定 $\mathcal J_D$ 后条件独立，极限恰为 (1) 右侧的投影。

## 只有一张镜就能分辨边界上的有界变量

对任意有界 $H\in L^\infty(\mathcal J_D)$ 及任一 $h>s$，
$$
           \boxed{\qquad E[H\,\overline{\theta_h H}]=0
                                \quad\Longrightarrow\quad H=0 .\qquad}
                                                                    \tag{4}
$$
事实上，若左式为零，对每个 $b<1$ 可在间隙 $s-bs$ 上用[单镜插值及短方臂 (1)](../screen/inside.md#有固定尺寸的源)，因 $H_b$ 在镜 $bh$ 上反射平方为零。故 $Q_{D,a}$ 消去 $H_b$，再令 $b\uparrow1$，由 (2) 得证。等价地，$P_D$ 作用在任一远半空间全部有界磁记录上，所得变量的线性包在 $L^1(\mathcal J_D)$ 稠密。确实若有有界消去子，反射配对取远半空间内的镜像即可应用 (4)。此处不把一阶稠密提升为二阶。

## 真壳和正交投影的乘积

任意有限个 $P_{D,a},Q_{D,a}$ 的有序乘积都强收敛到对应的 $P_D,\widetilde Q_D$ 的有序乘积，包含交叠的立方体。若 $D'\Subset D$，给定 $D\setminus\overline{D'}$ 上全部真角的投影是 $P_{D,a}Q_{D',a}$，因为共同部分已含完整分隔层，内外在给定共同部分时独立。因而它有强极限
$$
 \boxed{\quad
       P_D\widetilde Q_{D'}=\widetilde Q_{D'}P_D
            =P_{\mathcal M(D)\cap(\mathcal M(\overline{D'}^{\,c})
                                            \vee\mathcal J_{D'})}.
       \quad}                                                       \tag{5}
$$
开壳磁记录包含于右侧事件域。对只读 $D'$ 内的 $F$，(5) 给 $E[F\mid\mathcal J_{D'}]$，对只读 $E$ 的 $G$ 则给 $E[G\mid\mathcal J_D]$。也可在 $D$ 内挖掉有限个闭包互离的立方体，额外的 $\widetilde Q$ 因子彼此交换。由最近邻分隔，挖去各盒在给定剩余记录时条件独立，格点等式可逐次使用。

如果另能证明 $\mathcal J_{D'}\subset\mathcal M(D\setminus\overline{D'})$ 对任意同心严格包含成立，就有开立方壳磁场分隔。反之，若有这种分隔，则由[伸缩识别接缝](domain.md#球面与立方体)，$\mathcal J_{D'}$ 等于两侧磁记录的交，满足该包含。这里在 (C) 下确定了真外部和真壳的极限投影，仍未从 (C) 推出开壳磁记录本身足够。
