# 条件符号喷洒与任意两个集合的磁窗比较

研究推导，待复核。三维最近邻，$N=2,3$。固定一轴 $X$，令 $r_i=|X_i|$、$\sigma_i=\operatorname{sgn}(X_i)$。先取有限周期盒原模型的零场记录。给定 $r$，符号为耦合 $\beta r_ir_j$ 的 Ising。抽一张相应的 FK 图 $\omega$，即给每张边表权重
$$
                 2^{k(\omega)}
                  \prod_{ij\in\omega}(e^{2\beta r_i r_j}-1),
$$
其中 $k$ 是连通分量数。再独立逐边以概率 $1-e^{-s r_i r_j}$ 开边，与 $\omega$ 取并，称为喷洒图，$0\le s\le1$。这是对**同一张原记录**的增键，不改原球面温度。以下常数可在正紧逆温区间统一。

## 一个依赖实际记录律的微分界

任取非空点集 $B$，令 $A_s$ 为喷洒图中连到 $B$ 的所有点，包含 $B$。取另一非空点集 $D$，写
$$
       q_s(D,B)=\Pr(D\cap A_s\ne\varnothing),\qquad
       K(i,j)=\langle X_i X_j\rangle_\beta .
$$
对 $S$ 的补集施加全同向的单位外自旋，方向取与 $X$ 正交的 $Y$，令
$$
          m_i(S)=\langle Y_i\rangle_{\beta,S}^{Y+},\qquad i\in S .
$$
对非负非零表 $f$ 记 $m_f=f\cdot m$，$K(f,g)=\sum_{ij}f_i K(i,j) g_j$。有
$$
  \boxed{\quad
   \partial_s q_s(D,B)\ge
       c\,\mathbb E\left[\mathbf1_{\{D\cap A_s=\varnothing\}}
              \sup_{f\ge0,\ \operatorname{supp} f\subset D}
                 \frac{m_f(A_s^c)}{\sqrt{K(f,f)}}\right].
  \quad}                                                            \tag{1}
$$
上确界只取非零表。还可以将其换成
$$
      \sup_{\substack{f,g\ge0,\ \operatorname{supp} f\subset D\\
                                    \operatorname{supp}g\subset A_s}}
                       \frac{K(f,g)}{\sqrt{K(f,f)K(g,g)}}.           \tag{2}
$$
尤其不必在 (2) 中使用随机 $A_s$，可用 $B$。若取单根 $D=\{x\}$，另一条直接推论是
$$
  \boxed{\quad
       \partial_s \Pr(x\in A_s)
               \ge c\,\Pr(x\notin A_s,\ C'_x\cap A_s\ne\varnothing).
  \quad}                                                            \tag{3}
$$
$C'_x$ 来自**独立再抽的整份原模型记录及不喷洒 FK 图**。条件于第一份图后再抽第二份。

喷洒图受同一 $r$、耦合 $(\beta+s)r_i r_j$ 的 FK 图随机支配。确实可以把后者看作两组平行边，强度分别是 $\beta r_i r_j$ 和 $s r_i r_j$。先删掉第二组给第一组的下界，加入第二组时其条件开边率至少为 $\tanh(s r_i r_j)\ge1-e^{-s r_i r_j}$。这里使用 FK 的格条件，它由连通分量数对边集的超模性即得。

## 半径的最大外界和最小外界

也允许将活动轴改为活动平面，只要求活动和正交两块维数都至多二。此时 $r_i$ 改为活动投影长度，$v_i=(1-r_i^2)^{1/2}$。给定各半径，两个方向模型独立，分别用边强 $\beta r_i r_j$ 和 $\beta v_i v_j$。两个配分之积相对于单点半径乘积先验满足 FKG 格条件。这由符号 Griffiths 或[圆周 Ginibre](https://arxiv.org/pdf/1708.00058v3#page=13)给的相应对数配分异点混合偏导非负得到，第二块的两次反向符号抵消。

在任意有限域内，若只给定**域外半径**，则域内半径律被活动块全同向单位外自旋的半径律从上控制，被正交块全同向单位外自旋的半径律从下控制。先由格条件把外半径改为全一或全零。全一时外侧只余活动方向，再把域外活动方向间接无穷强度使它们相同。加这批键时，活动配分比关于每个内部半径非降，故半径再增。共同外方向旋转不影响半径。全零时交换两块。这也适用于已经有同类齐向边界的母图，故两个极端半径律随区域扩大分别单调下降、上升。

当 $m_*(\beta)=0$ 时，上下界在远离边界的固定窗有同一极限。事由嵌套和夹逼，两种极限各自不依赖穷竭方式，因而平移不变。其全自旋局部子列极限是 Gibbs 态，虽尚不知道平移不变，但取平移平均后仍为 Gibbs 态，且保留同一半径律。由 [Barez 定理 1–2](https://hexagonmath.org/pdf/2612.07648v1#page=1) 的平移不变分类，二者均为真零场平移不变态的记录。全格中对任意外半径事件的同一上下界可从周期盒对柱事件取极限得到。这里并没有将**任意外自旋**改成齐向，也不对条件化后的全自旋态施加平移不变性。

## 从外向内揭示

回到 $N=2,3$、活动块只有 $X$ 的情形。独立喷洒按速率 $r_i r_j$ 的指数钟进行。令 $S=A_s^c$，在给定 $S$ 时记 $\partial S$ 为取向从 $i\in S$ 指向 $j\notin S$ 的所有边，$d_i$ 为 $i$ 的出边数。对给定 $S$ 及所有半径，$S$ 内部原 FK 图是自由 FK，内部喷洒独立照旧。因为事件 $A_s=S^c$ 只要求外部均接上 $B$ 及跨界边均闭合。下一次喷洒的条件速率遂给
$$
   \partial_s q_s(D,B)=
       \mathbb E\left[\mathbf1_{\{D\subset S\}}
           \sum_{ij\in\partial S} r_i r_j
              \Pr_{S,r,s}^{\rm free}(i\leftrightarrow D)\right].     \tag{4}
$$
这个等式使用的是外部接通以后的随机 $S$。

写 $\rho(dr)$ 为单点半径先验。给定 $S$ 和域外半径后，内部半径密度相对于 $\prod_{i\in S}\rho(dr_i)$ 正比于
$$
         Z_{\beta,X}^{S,\rm free}(r)
         Z_{\beta,\perp}^{\rm all}(v)
                 \exp\left[-(\beta+s)\sum_{ij\in\partial S}r_i r_j\right].
                                                                         \tag{5}
$$
这里 $Z_{\beta,\perp}^{\rm all}$ 还包含全部外部。原符号配分与给定半径的 FK 归一化正好抵消，跨界封闭从原 FK 给 $e^{-\beta r_i r_j}$，从喷洒再给 $e^{-s r_i r_j}$，故没有来自内部的其它对数配分差。

在 (4) 中可以先去掉内部喷洒取下界，并把 $r_j$ 换成一个正的常数。说明后一处。给定 $S$、外部图的开闭状态以及除 $r_j$ 以外全部半径，$r_j$ 的单点密度相对先验是一个非降因子乘以一个振幅比有统一上界的因子。所有含 $j$ 的原开边给 $e^{2\beta r_i r_j}-1$，喷洒开边给 $1-e^{-s r_i r_j}$，皆非降。其它边因子及正交配分比只付有界邻边代价。因此 $r_j$ 的条件均值有统一正下界。内部自由图的连接概率与 $r_j$ 无关。

将 (5) 与下列全自旋律的半径边缘比较，
$$
   d\widehat\mu_S\ \propto\
       \exp\!\left\{\beta\sum_{ij\subset S}s_i\cdot s_j
                +\sum_{i\in S}d_i(\beta Y_i-(\beta+s)|X_i|)\right\}
                      \prod_{i\in S}d\sigma(s_i).                     \tag{6}
$$
(5) 随机支配 (6) 的半径。确实给定外部半径的正交配分除以正交块全同向外界配分，按前面的接键比较，是内部 $r$ 的非降函数。表面场因 $r_j\le1$ 也给非降密度比。参照律 (6) 的半径仍满足格条件，因为额外场只乘各点因子。故
$$
     \partial_s q_s(D,B)\ge
            c\,\mathbb E\left[\mathbf1_{\{D\subset S\}}
              \sum_i d_i \widehat\mu_S
                  \big(r_i\Pr_{S,r,0}^{\rm free}(i\leftrightarrow D)\big)\right].
                                                                         \tag{7}
$$

## 把任意多枚起点放进同一次转动

令 $X_f=\sum f_iX_i$，$Y_f$ 同理，$f\ge0$ 支撑在 $D$，$\sigma^2=K(f,f)>0$。在 (6) 下有
$$
 \widehat\mu_S Y_f\ge m_f(S),\qquad
 \widehat\mu_S X_f^2\le\sigma^2,\qquad
 \widehat\mu_S(Y_f X_f^2)
           \le(\widehat\mu_S Y_f)(\widehat\mu_S X_f^2).               \tag{8}
$$
给定 $r$，第一项的条件均值非负且随 $r$ 减小而增，第二项随 $r$ 增大而增，二者条件独立。用半径格条件即得第三式。去掉负的 $|X|$ 场会增大 $r$，得第一式。再用最小外界同原模型比较，并由 Ising 加回 $S$ 外边只增加二点，得第二式。

取 $F(z)=z/\sqrt{\sigma^2+z^2}$，作活动轴与 $Y$ 轴的共同转动，取 $DX_i=Y_i$。由 (6)，
$$
 \widehat\mu_S\big(Y_f F'(X_f)\big)=
   \sum_i d_i\,\widehat\mu_S\left[
           (\beta X_i+(\beta+s)\operatorname{sgn}(X_i)Y_i) F(X_f)\right].
                                                                         \tag{9}
$$
绝对值项的导数几乎处处存在且有界。左边按给定半径的 $Y_f$ 条件均值加权，利用 (8) 和 $(1+x)^{-3/2}$ 凸，至少为 $m_f(S)/(2^{3/2}\sigma)$。

右侧每一项只在对应符号 FK 簇碰到 $D$ 时有贡献，否则把该簇的独立符号平均即为零。由于 $|F|\le1$，各项由 $C\widehat\mu_S\Pr_{S,r,0}^{\rm free}(i\leftrightarrow D)$ 控制。该上界中可在概率前补 $r_i$，仍只付固定常数。确实给定其余半径后，连接概率随 $r_i$ 非降，而 $r_i$ 条件均值由有界单点作用有正下界。代入 (7)，逐个 $S$ 选择任意 $f$ 或取上确界，即证 (1)。

## 用原模型二点或独立簇下估

取 $g\ge0$ 非零，支撑在 $A_s$。对原模型沿 $Y$ 加场 $g/\sqrt{K(g,g)}$。其 $Y_f$ 均值随该场的共同倍数增加而非降，这是符号 Griffiths 和两块半径的格条件。共同倍数趋于无穷会将 $g$ 支撑上的自旋钉到 $Y+$，再钉住其余 $A_s$ 中的点只会增加 $Y_f$ 均值。保留正场分子展开的一阶项，以 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v2#page=2) 的零场非负权指数矩界估分母，得
$$
                         m_f(S)\ge
             e^{-1/2}\frac{K(f,g)}{\sqrt{K(g,g)}}.
$$
这就给 (2)。

若 $f$ 只在 $x$ 非零，改用另一份原模型的 $Y$ 符号 FK 图。条件于所有 $Y$ 幅度，$Y+$ 外界的内部幅度取到随机上界，符号正边界也支配外界任意连通方式。故 $m_x(S)$ 至少为独立原图中 $|Y_x|\mathbf1_{\{C'_x\cap S^c\ne\varnothing\}}$ 的均值。用给定幅度的连接概率关于 $|Y_x|$ 非降及单点均值下界消去 $|Y_x|$ 即证 (3)。

## 一个尺度的后果

在 (2) 只取给定的 $B$ 及两张固定非负表，积分可得
$$
       q_s(D,B)\ge
        1-(1-q_0(D,B))\exp\left[-cs\,
                 \frac{K(f,g)}{\sqrt{K(f,f)K(g,g)}}\right].          \tag{10}
$$
在 $\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$ 时，有无穷多个尺度 $R$，使两份相距 $R$、边长为固定小比例 $R$ 的立方窗之间该商有严格正下界。可用[近线性尺度的轴向读数](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)选记录尺度。也可直接用[块和的大尺度分拆](mass.md#无磁化发散点)，先在边长 $L$ 的盒中保留相距至少 $\epsilon L$ 的二点和，再分成固定数目的更小等盒。四舍五入可在分盒时取整。得某两小盒的交矩至少占大盒二阶矩的固定比例，其自身的二阶矩不大于大盒的二阶矩。固定这样一对小盒后再取周期极限即可。

(1) 保留了随外部已接通集变化的整个场形状。(10) 给一个尺度上的连接概率，尚未由此构造经过无穷多个尺度的同一簇。
