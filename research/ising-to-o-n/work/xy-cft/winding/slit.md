# 只看两枚删点后的符号二点

**研究推导，待复核。** 在三维最近邻零场铁磁 XY 的边长 $L$ 偶周期立方体上，取两张相距 $L/2$ 的完整平面 $U,V$。把单色符号的[逐点交比比较](../../embedding/association/gate.md)同[反射缝](../../embedding/association/reflection.md)结合，得到一个只用零场两点函数的充分条件。它可以保留一整个随机振幅环境，不须控制该环境自身的熵。

## 判据

写 $s_x=(X_x,Y_x)$，给定整图 $a_x=|Y_x|$。第二色符号 $\sigma_x=\operatorname{sgn}Y_x$ 的条件律为零场铁磁 Ising，耦合 $J_{xy}=\beta a_x a_y$。在 $U,V$ 上各取任意排列 $u_1,\ldots,u_l$ 和 $v_1,\ldots,v_m$。令
$$
    g_{ij}=\langle\sigma_{u_i}\sigma_{v_j}\rangle_{
       G\setminus(\{u_b:b<i\}\cup\{v_c:c<j\}),\,J,\,0},
                   \qquad S=\sum_{i,j}g_{ij}^2 .                       \tag{1}
$$
删除顶点包括删掉全部关联边。余下的耦合直接采用原振幅，不再抽样，也没有从删去点产生的场。允许两个排列都依赖振幅，每一行 $i$ 还可另选第二面的排列。写 $S_*(a)$ 为下文式 (5) 允许的一切选择下的最小有效和。

令 $H(L)$ 为普通柱周期热迹的对数，按最大本征值归一，时间方向取两面的法向，横截面是周期 $L\times L$。有常数 $C$ 只依赖 $\beta$，使
$$
       \boxed{\qquad H(L)\le
         -2\log\mathbb E_a\exp[-(e^{C S_*(a)}-1)] .\qquad}           \tag{2}
$$
因此只要在所有充分大二进边长上，$S_*$ 以固定正概率不超过某个固定常数，即得[全部热迹界和零绕数判据](../../ising-ii/winding.md)。右边也可直接用 (1) 的 $S$。本页没有在 $\beta_\chi$ 得到所需分位数。

## 冻结振幅后只需一色

在任意固定振幅下写 $P$ 为两面符号的联合律，$P^-$ 为把第二面符号全部取反后的律。令 $R(a)$ 是沿一道时间缝将第二色耦合变号后的条件 Ising 配分比。则
$$
  R(a)\ge\sum_{w,v}\sqrt{P(w,v)P(w,-v)}
       \ge\exp[-\mathrm{KL}(P\Vert P^-)/2].                          \tag{3}
$$
事实上按两面分开，$P(w,v)=A(w,v)B(w,v)/Z$ 是两半柱核的乘积，面内权重各分一半。任一半柱单独在时间缝上反号，等价于该核把 $v$ 改成 $-v$。两种选择的配分比均为 $R(a)$，用 Cauchy 即得第一式。第二式是 Jensen。这里两半柱的振幅环境可以不同。对 $a$ 取期望恰得 XY 一个坐标反射缝的配分比 $\Theta$。由[双盖二次矩](../../walsh/finite/route/torus.md#热迹与纵场比较)，$H(L)\le-2\log\Theta$。

## 两个方向的前缀

以下是任意有限零场铁磁 Ising 图的估计，不再要求柱形。设 $D$ 为最大顶点加权度。写 $U_{<i}=(\sigma_{u_b})_{b<i}$，$V$ 也表示第二面符号表。给定 $U_{<i}=w$，令
$$
   f_w(v)=P(\sigma_{u_i}=+\mid U_{<i}=w,V=v),\qquad
   c_w=P(\sigma_{u_i}=+\mid U_{<i}=w).
$$
在 $P(\,\cdot\mid U_{<i}=w)$ 下依次揭开 $v_1,\ldots,v_m$，从 $c_w$ 到 $f_w(V)$ 的条件概率鞅在第 $j$ 步的两个可能值之差至多 $g_{ij}$。确实，已知的 $w$ 和前 $j-1$ 个符号删去后，只给余图留下共同实场。给 $v_j$ 取正负两种值，用 [Ding、Song、Sun 的任意场影响比较，定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，差不超过去掉全部共同场时的差。零场时两个取正概率之差正是 (1)。这是 [Ising II 的逐点删前缀方法](../../ising-ii/annulus/split.md#单点链式估计)在第二面的使用。

写 $s_i=\sum_j g_{ij}^2$，条件 Hoeffding 逐步给
$$
   \mathbb E[e^{t(f_w(V)-c_w)}\mid w]\le e^{t^2s_i/8},
   \qquad
   \mathbb E[e^{(f_w(V)-c_w)^2/s_i}\mid w]\le \sqrt2.                 \tag{4}
$$
第二式对第一式取 $t=\sqrt{2/s_i}\,N$，$N$ 为独立标准实高斯。若 $s_i=0$，本行条件概率恒定，无需除法。

这里允许两处改进。第一，给定 $w$ 后可以按已知的 $V$ 前缀自适应选下一点。只需所有分支的平方和至多 $s_i$，用指数超鞅即可。第二，若 $m_i$ 是只删去 $U_{<i}$、把整张 $V$ 符号固定为正、其余全无场时的第 $u_i$ 点均值，则 $f_w$ 的总振幅由单点链式估计至多 $m_i$。因此可以取
$$
        s_i=\min\{m_i^2,\ \inf_{\text{第二面读取树}}
                           \max_{\text{分支}}\sum_j g_{ij}^2\}.       \tag{5}
$$
第一面排列仍固定于 $a$，$S_*$ 取该排列可达的 $\sum_i s_i$ 的最小值。若某些点到第二面的连接提出很小的平方和，就无需使用一臂量 $m_i$。

## 翻号后的代价由前一行支付

令 $K_i$ 是 $(U_{\le i},V)$ 在 $P$ 与 $P^-$ 下的相对熵，方向从 $P$ 到 $P^-$。由于 $V$ 单独反号不改其边缘，$K_0=0$。固定 $w$，记 $p_w$ 为 $V$ 的条件律，$p_w^-$ 为 $-V$ 的相应律。用 (4) 和相对熵变分式，
$$
 \begin{aligned}
    \mathbb E_{p_w}(f_w(V)-c_w)^2 &\le s_i\log\sqrt2 ,\\
    \mathbb E_{p_w}(f_w(-V)-c_w)^2
          &\le s_i(\log\sqrt2+\mathrm{KL}(p_w^-\Vert p_w)).
 \end{aligned}
$$
翻号为对合，所以最后的相对熵等于 $\mathrm{KL}(p_w\Vert p_w^-)$，它对 $w$ 的均值恰为 $K_{i-1}$。按第一面逐点用链式法则，$K_i-K_{i-1}$ 是两个取正概率 $f_w(V),f_w(-V)$ 的 Bernoulli 相对熵的均值。这两个概率都在 $[(1+e^{2D})^{-1},(1+e^{-2D})^{-1}]$ 中。故
$$
    K_i-K_{i-1}\le8\cosh^2(D)\,s_i(\log2+K_{i-1}).
$$
于是 $K_l\le\log2\,[\exp(8\cosh^2(D)\sum_i s_i)-1]$。合用 (3) 及 $D\le6\beta$ 即得 (2)。

该估计只为充分方向。单纯地把 $g_{ij}$ 放回未删的整图会失去两个前缀。若单点二点为 $L^{-2\Delta}$ 阶，未删时平方和可达 $L^{4-4\Delta}$ 阶，故这里的删点衰减是实质问题。
