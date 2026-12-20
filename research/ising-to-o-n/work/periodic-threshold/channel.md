# 两种环境平均之间的四阶熵上界

## 约定与目标

取三维偶周期立方格，$V=L^3$，$2\le N<\infty$，每条边取正坐标方向一次。写 $G=\nabla s$，用一个指标 $i$ 同时指定边的起点、方向和内坐标。取单层先验 $P$ 为均匀逆温参数 $\alpha>0$、均匀实向量场 $h$ 的单位球面模型。令 $r>0$，$\gamma$ 为各实边坐标相互独立的标准高斯。以
$$
       \nu_\eta(ds)=\frac{\exp\{\sqrt r\,\eta\cdot G-r|G|^2/2\}}
          {P(\exp\{\sqrt r\,\eta\cdot G-r|G|^2/2\})}\,P(ds)
$$
记逆温度 $\alpha+r$、场为 $h+\sqrt r\,\nabla^*\eta$ 的实际 Gibbs 律。考虑两个联合概率
$$
 \begin{aligned}
       Q(d\eta,ds)&=\gamma(d\eta)\nu_\eta(ds),\\
       Q^*(d\eta,ds)&=P(ds)\gamma(d\eta-\sqrt r\,G).
 \end{aligned}
$$
$Q$ 是独立环境的淬火模型。$Q^*$ 则先取没有噪声的真实自旋，再产生高斯记录。给定 $\eta$，两者的条件自旋律完全相同。记
$$
          \bar P=\mathbb E_\gamma\nu_\eta,\qquad
          A_L(r)=V^{-1}\mathbb E_\gamma|\nu_\eta G|^2 .
$$
$\alpha,h$ 的依赖略去。$\bar P$ 是淬火热律的平均自旋边缘。

固定 $\beta>0$，下文取任意序列
$$
                L\to\infty,\qquad \alpha\to\beta,\qquad
                     h\to0,\qquad r\downarrow0.                     \tag{1}
$$
对纯模型在 $\beta$ 的任一零场平移遍历态 $\pi_e$，写
$$
      K_e(i,j)=\pi_e(G_i G_j),\qquad
      a_\beta=\sum_{i:\,{\rm 起点}=0}\ \sum_j K_e(i,j)^2 .
$$
其中 $e$ 表示磁化方向，无磁化时只有一个态。由[球面分类](../continuity/sphere.md#定理)，各态只差全局正交变换，故 $a_\beta$ 与取向无关。$K_e$ 是计数 $\ell^2$ 上范数至多 $1/\beta$ 的非负自伴算子。确实每个这样的态都可从相应方向均匀正场的周期图先取体极限再撤场得到，由[含均匀场的高斯支配](weak.md#二含均匀场的周期高斯支配)传给有限支撑的边测试即可。梯度均值由平移不变性为零。因此 $a_\beta<\infty$。

本页证明
$$
 \boxed{\qquad
      \limsup\frac{A_L(r)}r\le a_\beta,\qquad
      \limsup\frac{D(Q\Vert Q^*)}{r^2 V}\le \frac{a_\beta}{4}.
 \qquad}                                                             \tag{2}
$$
第二个上界的系数将用于[边缘相对熵的严格改进](selection.md)。在此不假定弱场下的温度相区，也不要求 (1) 中三个小参数有相对速度。

## 一　精确的熵及局部极限

令 $p_{L,b,\sigma}(h)$ 为均匀场 $h$、独立边高斯强度 $\sigma$ 下的每点平均对数配分。按两种联合律的密度比和[逆温平移公式 (7)](weak.md#四带逆温平移的四阶压强误差)，
$$
 \begin{aligned}
 D(Q\Vert Q^*)/V
   &=p_{L,\alpha,0}(h)+3r-p_{L,\alpha+r,\sqrt r}(h)
     =\tfrac12\int_0^r A_L(u)\,du,\\
 0\le A_L(u)&\le C u\qquad(0\le u\le r).
 \end{aligned}                                                       \tag{3}
$$
积分中保持 $\alpha,h$ 不变。这里 $Q^*$ 相对于 $\gamma\otimes P$ 的密度是 $\exp(\sqrt r\,\eta\cdot G-r|G|^2/2)$。再用高斯分部积分得
$$
 \frac{D(Q\Vert\gamma\otimes P)}V
   =\frac{D(Q\Vert Q^*)}V+\frac r{2V}\mathbb E_Q |G|^2-r A_L(r).
                                                                         \tag{4}
$$
因为 $\sqrt r\,\mathbb E_Q[\eta\cdot G]=r\mathbb E_\gamma[\nu_\eta|G|^2-|\nu_\eta G|^2]$。

将 $\nu_\eta$ 视为随机概率，按局部弱拓扑取任意分布聚点，记随机极限为 $\lambda$，对其随机性用 $\mathbb E$。可把有限图周期延拓到全格。由于在每个固定窗内，实际场在概率下趋零且耦合趋 $\beta$，有限窗 DLR 严格成立，取极限得到 $\lambda$ 几乎必是该无噪声模型的 Gibbs 态。具体地，对每个连续柱测试，给定窗外的更新与极限核的差在平均上趋零，且极限更新仍是连续柱函数。取可数稠密族即可。$\mathbb E\lambda$ 因原环境的平移对称而平移不变。

实际上 $\lambda$ **几乎必为平移遍历纯态的混合**。为说明这里没有预设每个条件极限平移不变，先将 $\mathbb E\lambda$ 按球面分类分解为这些纯态的混合。在其中每个纯态 $\pi_e$ 中，沿增大的立方体作 Gibbs 更新，任一固定连续柱读数 $F$ 的更新值 $\gamma_{Q_n}F$ 几乎必趋于 $\pi_e F$，由尾平凡和逆鞅收敛即得。该值也等于从构形的经验磁化方向读出的 $\pi_e F$，因经验磁化在遍历态中给出该态的磁化向量。亦可取可数读数的一条共同子列，使均值遍历的二阶收敛几乎处处成立。因而对 $\mathbb E\lambda$ 几乎处处，上述极限可用经验磁化向量求得。对几乎每个 $\lambda$，这件事在 $\lambda$ 下也几乎必然，而 $\lambda F=\lambda(\gamma_{Q_n}F)$。送 $n\to\infty$ 就得
$$
                     \lambda=\int \pi_e\,d\theta_\lambda(e).         \tag{5}
$$
经验磁化唯一决定遍历态。如 $m_*(\beta)=0$，此处按单点混合解读。

最后，任意有限组环境坐标在联合极限里与 $\lambda$ 独立。事实上对于有界柱测试 $F$，$\partial_{\eta_i}\nu_\eta F=\sqrt r\,\operatorname{Cov}_{\nu_\eta}(F,G_i)$，以 $C_F\sqrt r$ 一致控制。因此将任意固定有限多坐标重抽，读数只在 $L^1$ 下改变 $o(1)$。对有限组柱读数及其连续有界函数即可得到独立性。允许固定次数的环境多项式作乘子，因高斯矩一致有界。

记 $c_\beta=\sum_{i:\,{\rm 起点}=0}K_e(i,i)$，亦与取向无关。由 (3)–(5)，
$$
      \lim\frac{D(Q\Vert\gamma\otimes P)}{rV}=c_\beta/2.              \tag{6}
$$

## 二　先扣除有限块的条件熵

取固定 $n\ge2$，将周期格分成尽量多的边长 $n+1$ 的不交小立方体，在每个内取相同位置的边长 $n$ 子块 $B$，其中子块以一层其余点互相隔开。所有子块之外的点集记为 $D$，未填满的条带也放入 $D$。以 $I_B$ 表示接触 $B$ 的全部实边坐标，含穿出边。不同子块的 $I_B$ 不交。

对给定的 $s_D$，纯先验 $P$ 在各子块上独立。记 $C_B(s_D)$ 为该条件核中 $(G_i)_{i\in I_B}$ 的协方差阵，$C_B^\beta$ 为极限参数 $\beta,0$ 时的对应函数。给定环境后 $\nu_\eta$ 在同样条件下也在各子块上独立，块内的密度变化由
$$
        \exp\left(\sqrt r\,\eta_{I_B}\cdot G_{I_B}
                              -\tfrac r2 |G_{I_B}|^2\right)
$$
给出。记两个条件核为 $\nu_B,P_B$。对 $\sqrt r$ 作 Taylor 展开得
$$
 \begin{aligned}
 D(\nu_B\Vert P_B)
       &=\tfrac r2\eta_{I_B}^{\mathsf T} C_B(s_D)\eta_{I_B}
                 +O_n(r^{3/2}(1+|\eta_{I_B}|)^3),\\
 \nu_B G_{I_B}-P_B G_{I_B}
       &=\sqrt r\,C_B(s_D)\eta_{I_B}
                 +O_n(r(1+|\eta_{I_B}|)^2).
 \end{aligned}                                                       \tag{7}
$$
界对边界构形及当前参数一致。将指数记作 $zA-z^2B/2$，对数配分的各阶导由有界变量的累积量及其导数组成。第一行也可先对这个指数整体作线性插值，用相对熵等于插值协方差乘插值参数的积分，三阶余项由指数模长的三次方控制。这样无需对大环境截断。

在一块上取极限量
$$
            c_n'=(n+1)^{-3}\mathbb E\lambda(\operatorname{Tr} C_B^\beta).
$$
取迹后该期望在所有 $\pi_e$ 下相同。$c_n'\to c_\beta$。确实在 $\pi_e$ 中用全方差公式，给定 $B$ 外自旋后的平均条件协方差与无条件协方差的差为条件均值的协方差。在距边界至少 $l$ 的边上，条件均值的二阶范数不超过只给定该边周围半径 $l-1$ 盒外的相应二阶范数；后者由纯性随 $l$ 趋于无穷而趋零。固定 $l$ 后的边界比例为 $O(l/n)$，边变量一致有界，除以 $(n+1)^3$ 再取极限即得。

相对熵链式法则、(6) 和 (7) 第一行给出
$$
      \lim\frac{D(Q_{\eta,D}\Vert\gamma\otimes P_D)}{rV}
                       =\tfrac12(c_\beta-c_n').                      \tag{8}
$$
这里 $Q_{\eta,D}$ 是环境与 $s_D$ 的联合边缘。计算时每块的极限先用固定窗独立性，将二次型中的两枚环境变量换成单位阵，留下迹。块数除体积趋于 $(n+1)^{-3}$。极限次序是先固定 $n$ 送 (1)，再送 $n\to\infty$。

## 三　用剩余熵控制未展开的均值

保留 $\nu_\eta$ 在 $D$ 上的边缘，全部子块改为按 $P_B$ 重抽，所得整图律记为 $\widetilde\nu_\eta$。由[含均匀场的高斯支配](weak.md#二含均匀场的周期高斯支配)，对任意相对于 $P$ 绝对连续的概率 $Q'$，有 $|\mathbb E_{Q'}G|^2\le 2D(Q'\Vert P)/\alpha$。因而
$$
       \mathbb E_\gamma|\widetilde\nu_\eta G|^2
          \le \tfrac2\alpha D(Q_{\eta,D}\Vert\gamma\otimes P_D).
$$
对 $\nu_\eta G-\widetilde\nu_\eta G$，仅接触子块的边会出现，由 (7) 第二行求和、先取 $D$ 边缘平均，有
$$
 \lim\frac{\mathbb E_\gamma|\nu_\eta G-\widetilde\nu_\eta G|^2}{r V}
   = \frac1{(n+1)^3}
         \mathbb E \operatorname{Tr}\left[(\lambda C_B^\beta)^2\right].
                                                                         \tag{9}
$$
固定 $n$ 时余项的总二范数除以 $\sqrt{r V}$ 趋零。主项是在每块把矩阵 $\nu_\eta C_B$ 作用于 $\eta_{I_B}$，可由固定窗独立性计算平方。关键是**先**按 $D$ 边缘取矩阵均值，**再**取矩阵平方。

对几乎每个 $\lambda$，令 $K_\lambda=\lambda(G_iG_j)_{ij}$，即所混合的 $K_e$ 的平均。由 (5)、DLR 和全方差，
$$
     0\preceq \lambda C_B^\beta\preceq
         (K_\lambda)_{I_B,I_B},\qquad \|K_\lambda\|_{\rm op}\le1/\beta .
$$
所以 (9) 的右侧至多为 $(n+1)^{-3}\mathbb E\sum_{i\in I_B,j}K_\lambda(i,j)^2$。按混合取 Jensen，平移并计数，各取向都给出 $a_\beta$，故此上界至多为 $(1+O(1/n))a_\beta$。对两份均值用二阶范数三角不等式，再代入 (8)–(9)，
$$
            \limsup\sqrt{A_L(r)/r}
             \le \sqrt{(c_\beta-c_n')/\beta}
                               +\sqrt{(1+O(1/n))a_\beta}.
$$
取 $n\to\infty$ 即得 (2) 第一式。由于任一原序列都可抽出上述局部极限，结论不依赖抽取。

最后在 (3) 中代 $u=vr$，每个固定 $v\in(0,1]$ 都可用第一式估计 $A_L(vr)/(vr)$，且由 (3) 有一致上界。积分给 $\tfrac12\int_0^1 v a_\beta\,dv=a_\beta/4$。这证明 (2)。
