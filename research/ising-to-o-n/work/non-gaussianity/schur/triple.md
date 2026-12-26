# 把同一位置重复三次，恢复全部后验响应

**研究推导，待复核。** 对[全反对称余项](killing.md)还有一种取法。与[削弱两列实场](repeat.md)相比，场、报告和反馈磁腿都不动，两枚新增指标都放在原来的第一处，只取一次无迹对称投影。代价是要看两阶以上及若干低阶累积量的乘积。

## 球面上的收缩

令 $N\ge3$，$X,W$ 为联合有界的实 $N$ 维向量，$|X|^2=2$，$\mathbb E W=0$。记
$$
 m=\mathbb E X,\qquad M=\mathbb E XX^\top,\qquad
 G=\mathbb E WX^\top,\qquad M\succeq\eta I,\quad\eta>0 .
$$
以 $\operatorname{Sym}$ 表后三个内部指标的对称平均，$P$ 在前两个内部指标上投影到无迹对称部分。定义
$$
 \begin{aligned}
   R&=\operatorname{cum}(W,X,X,X)
             +3\operatorname{Sym}\left(\operatorname{cum}(W,X,X)\otimes m\right)\\
    &=\mathbb E(W\otimes X^{\otimes3})-3\operatorname{Sym}(G\otimes M).
 \end{aligned}                                                       \tag{1}
$$
第二行由中心化展开得到。对末两个指标取迹，由 $\operatorname{tr}M=2$ 有
$$
         \sum_c R_{abcc}=-2(G M)_{ab}.
$$
因为 $R$ 在后三处对称，其全反对称部分为零。[共同核 (2)](killing.md#有限维的共同核)给 $|R|\le C_N |P R|$，故
$$
                    \boxed{\quad |G|\le C_{N,\eta}|P R| .\quad}      \tag{2}
$$
右边只取 $W$ 与第一个 $X$ 之间的一对投影。这里并不要求 $m$ 小。若单用四阶累积量，取迹时还留下三阶累积量与 $m$ 的收缩。

## 任选一枚输入

在一份给定资料的后验上，令 $U$ 为向量输出，$q_j$ 为一批模长 $\sqrt2$ 的输入。取位置表 $(i,i_2,\ldots,i_k)$，允许重合，记
$$
 J_k(i,I)=\operatorname{cum}(U,q_i,q_{i_2},\ldots,q_{i_k}),
                   \qquad I=(i_2,\ldots,i_k).
$$
冻结 $U$ 中的任意线性系数。假定每个待用的 $M_i=\mathbb E q_i q_i^\top\succeq\eta I$。把 $U$ 和余下的 $k-1$ 枚输入各固定一个颜色，连同标签组成标量表 $(Y_e)_{e\in E}$，从 $U$ 选出的颜色仍作输出。令
$$
 W=\left.\left(\prod_{e\in E}\partial_{\xi_e}\right)
         \frac{\exp(\sum_e \xi_e Y_e)}
              {\mathbb E\exp(\sum_e \xi_e Y_e)}\right|_{\xi=0}.
$$
这是这些变量的 Appell 多项式。对每个输出都这样做，得 $\mathbb E W=0$，并且
$$
             \mathbb E W q_i^\top=J_k(i,I)
$$
取相应的其余颜色。最后一式来自对倾斜后的 $q_i$ 的均值求导。

于是 (2) 控制整份 $J_k$，无需另取它的全反对称分量。以下把 $R$ 展成原来外腿的量。对非空标签集 $D\subseteq E$ 及非空 $B\subseteq\{1,2,3\}$ 写
$$
     K(D;B)=\operatorname{cum}\big((Y_e)_{e\in D},(X_b)_{b\in B}\big),
              \qquad X_b=q_i^{a_b}.
$$
下标 $b$ 标记这三个输入的颜色槽。令
$$
 T_r=\sum_{\pi\in\mathcal P([r])}
       \ \sum_{\substack{E=\bigsqcup_{B\in\pi}D_B\\D_B\ne\varnothing}}
                          \prod_{B\in\pi} K(D_B;B),\qquad r=2,3,
$$
保留各个 $\{a_b\}$ 和输出的自由指标。则
$$
     \boxed{\quad R=T_3+3\operatorname{Sym}(T_2\otimes m_i),\qquad
          |J_k(i,I)|^2\le C_{N,\eta}|P R(i,I)|^2 .\quad}              \tag{3}
$$
事实上对 $W$ 和 $r$ 枚 $X_b$ 取累积量，等于先在 $\exp(\sum_b z_b X_b)$ 倾斜后的 $W$ 均值上对 $z$ 求混合导数。代入 $W$ 的定义，所求系数来自
$$
      \frac{\mathbb E e^{\xi\cdot Y+z\cdot X}}
                 {\mathbb E e^{\xi\cdot Y}\,\mathbb E e^{z\cdot X}} .
$$
它的对数只含两种标签都出现的项。指数展开即给 $T_r$，故 (1) 给出 (3)。

每个乘积里恰好一份因子含 $U$。单组项给 $J_{k+2}(i,i,i,I)$ 及 $J_{k+1}(i,i,I)$。其它项中，带 $U$ 的因子至多为 $J_k$，若恰为 $J_k$，则已有两枚输入同在 $i$，余下的因子是 $\operatorname{Cov}(q_i,q_{i_l})$。因此未把原来各位置相异的 $J_k$ 隐含在右边。非负乘积位置权可直接乘到 (3) 两侧，新增位置不另计权。

## 给定真实报告

取[真实首达位置的五阶检验 (7)](../overlap/dose.md#五阶分支)的三维最近邻球面图、固定有限 $N\ge3$、偶周期磁化率端点及周期极限态。假定 W、宽二荷纪录和多质量分支。在其中的终时事件上，取 $U=U_\tau$，$q_i=\sqrt2s_i$，使用该时刻的后验。给定其余自旋，单点入射场由最近邻耦合和至多一的报告场控制，故单点条件密度对均匀球面有统一正下界，$M_i\succeq\eta I$。全色同速使二次报告项为常数。由 (3) 有
$$
   \sum_{i,i_2,i_3,i_4} v_i v_{i_2}v_{i_3}v_{i_4}
                   |P R(i,i_2,i_3,i_4)|^2\ge c\delta td .            \tag{4}
$$
$P R$ 的完整表达只用同一后验的累积量和单点均值。即使 $N\ge5$，也没有附加场列的长度或其它报告时刻。可同样用于[六阶分支](sixth.md)的 $M$，用其五枚输入各自的位置权。

(4) 允许把无迹对称投影放在一个重复位置上。它仍需控制多阶响应，且不能把右边两枚新增指标当成带有独立剂量因子的报告。
