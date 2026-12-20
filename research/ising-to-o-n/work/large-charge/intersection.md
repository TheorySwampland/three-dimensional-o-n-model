# 真实交点的二阶矩只损失两个泡图之比的对数幂

**研究稿，待复核。** 取三维最近邻零场铁磁 XY 的自由态，$\beta=\beta_\chi$。记 $z_x=e^{\mathrm i\theta_x}$，
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad K(x)=\langle z_0^2\bar z_x^2\rangle,
 \quad \mathcal B_R=\sum_{Q_R}G^2,\qquad \mathcal K_R=\sum_{Q_R}K,
 \quad Q_R=\{|x|_\infty\le R\}.
$$
用[普通单端链](ordinarytail.md)从零独立抽 $\gamma,\gamma'$。每条链取一份物理流，在各点连同外腿独立均匀配对，先对固定两端 $0,w$ 取自由盒极限，再送 $|w|\to\infty$，最后放大观测区域。各自保留原配对。记
$$
 I_x=\mathbf1_{\{x\in\gamma\}},\quad P(x)=\mathbb E I_x,\quad
 q(x,y)=\mathbb E I_x I_y,\qquad N_R=|\gamma\cap\gamma'\cap Q_R|.
$$

## 结论

存在仅依赖固定模型的有限常数 $C,\nu>0$，使
$$
 \boxed{\qquad
 \mathbb E N_R^2=\sum_{x,y\in Q_R}q(x,y)^2
      \le C\mathcal K_R^2\left(1+\log\frac{\mathcal B_R}{\mathcal K_R}\right)^\nu .
 \qquad}                                                              \tag{1}
$$
由于 $\mathbb E N_R\asymp\mathcal K_R$，当泡图比发散时，相对[切路上界 (1)](recurrence.md)把整个 $\mathcal B_R/\mathcal K_R$ 换成了它的对数幂。当泡图比有界时，(1) 已达均值平方量级。

一个只含普通二点的推论是，存在固定 $\epsilon>0$，若对所有充分大的 $R$ 有
$$
         \mathcal B_R\le(\log R)\exp\!\big((\log\log R)^\epsilon\big),
                                                                            \tag{2}
$$
则两条链几乎必然有无穷多个不同公共点。这个范围包含 $\log R$ 乘任意固定次幂的 $\log\log R$。下文还给出无需这个增长包络的两种荷判据。均不假设 Wick 分解。

## 首次入边之后才用高阶矩

设 $x\ne0$，$J_x(y)$ 是 $\gamma$ 首次到达 $x$ 后的尾段访问 $y$ 的指标，尾段含 $x$，未到达 $x$ 时置零。令 $F_x(y)=\mathbb E J_x(y)$，对 $x=0$ 则约定 $J_0(y)=I_y$。对非负权 $f$ 支于 $Q_R$，$x\in Q_R$，$p\ge2$，有
$$
 \mathbb E\left(\sum_y f_y J_x(y)\right)^p
      \le C G(x)\left[(Cp)^C\sqrt{\mathcal K_R}\|f\|_2\right]^p .           \tag{3}
$$
确实，$x=0$ 直接用[欧拉路高阶矩 (2)](eulermoment.md)。否则先在有限盒中对进入 $x$ 的边 $u\to x$ 用[反向切开 (4)](stopcluster.md)。舍掉首次限制，计所有此次入步以后出现的不同点，前段生存权取一。切开的界由后段事件的指标推广到任意非负后段函数，只需逐层积分。这给左边有限桥版本的上界
$$
 \frac{\beta_\chi}2
 \sum_{u\sim x}\frac{G^{\rm box}_{0u}G^{\rm box}_{xw}}{G^{\rm box}_{0w}}\,
       \mathbb E^{\rm box}_{x\to w}
       \left(\sum_y f_y\mathbf1_{\{y\text{ 在链上}\}}\right)^p .
$$
固定 $x,R,p,f$，左边只读有限步数，按规定顺序过两极限再去掉步数截断。右边用[固定平移比](densityfree.md)，$G(u)\le C G(x)$ 及[欧拉路高阶矩](eulermoment.md#从任意多点到算子范数)的有限桥上极限版。平移到以 $x$ 为根时用半径 $2R$，因反射位置比较有 $\mathcal K_{2R}\lesssim\mathcal K_R$。这证明 (3)。

和[单行测试](wirebubble.md#用二访核的一行作测试权)结合时，条件化发生在首次入边。由 Hölder 和 (3)，
$$
 \sum_y f_y F_x(y)\le C p^C
               P(x)^{1-1/p}G(x)^{1/p}\sqrt{\mathcal K_R}\|f\|_2.
$$
取 $f=F_x\mathbf1_{Q_R}$，再取 $p=\max(2,\log(G(x)/P(x)))$，得
$$
          \sum_{Q_R} F_x(y)^2\lesssim
       \mathcal K_R P(x)^2(1+\log(G(x)/P(x)))^\nu .                       \tag{4}
$$
$P=0$ 时左边为零，且 $P\le G$ 由[普通单端三角](ordinarybubble.md)成立。关键是这里的对数只读 $G/P$，因为高阶矩在切口后另从 $x$ 起步。直接对整条链取 Hölder 会得到 $1/P$。

对任意非空 $E\subset Q_R$，写 $s_E=\sum_E P^2,\ t_E=\sum_E G^2$，$N(E)$ 为 $E$ 中的不同公共点数。由 $q(x,y)\le F_x(y)+F_y(x)$，得到
$$
 \boxed{\qquad \mathbb E N(E)^2\lesssim
     \mathcal K_R s_E[1+\log(t_E/s_E)]^\nu .\qquad}                        \tag{5}
$$
确实取 $P(x)^2/s_E$ 为概率权，变量 $\log(G(x)/P(x))$ 超过 $\frac12\log(t_E/s_E)+u$ 的概率至多 $e^{-2u}$，积分即得。$s_E=0$ 按零解释。令 $E=Q_R$ 并用[单端比较 (1)](kernelvisit.md)即证 (1)。

## 不同壳与同壳分别求和

记 $r_i=2^i$，$a_i=r_i^{3/2}G(r_i e_1)$，$v_i=r_i^{3/2}\sqrt{K(r_i e_1)}$，
$$
 B_i=\sum_{h=0}^i a_h^2,\qquad Y_i=\sum_{h=0}^i v_h^2,\qquad
             H_i=1+\log(B_i/Y_i).
$$
这些和分别与 $\mathcal B_{r_i},\mathcal K_{r_i}$ 可比，$K\le G^2$。以下证明
$$
 \boxed{\quad \sum_{i\ge0}\frac{v_i^2}{Y_i H_i^\nu}=\infty
           \quad\Longrightarrow\quad |\gamma\cap\gamma'|=\infty
                                 \quad\text{几乎必然}.\quad}                 \tag{6}
$$

用[反复相遇判据 (6)–(8)](recurrence.md)的 $\mathcal I,E_i,Z_i$。具体地，取 $\eta=1/4$，用 $L_i,V_i$ 表示 $a_i,v_i$ 的历史最大值，早 $j$ 层乘权 $2^{-\eta j}$。同时选取 $a_i\ge c_0 L_i,v_i\ge c_0 V_i$，$c_0$ 为充分小的固定数，组成 $\mathcal I$。远离原点的互不相交小盒 $E_i=r_iD\cap\mathbb Z^3$ 用该文同一个 $D$。由该文及 (5)，对 $\mathcal I$ 中充分大的 $i<j$，
$$
 \begin{gathered}
 Z_i=N(E_i),\qquad
 \mathbb E Z_i\asymp v_i^2,\qquad \mathbb E Z_i Z_j\lesssim v_i^2v_j^2,\\
 \mathbb E Z_i^2\lesssim Y_i v_i^2[1+\log(a_i^2/v_i^2)]^\nu .
 \end{gathered}                                                          \tag{7}
$$
因 $t_{E_i}\lesssim a_i^2$，末行的对数只涉及该层。

先说明 $H_i\le C H_j$ 对 $i\le j$ 成立。由平滑荷比，$V_j/L_j\lesssim V_i/L_i$，而 $\sum_{l\le i}V_l^2\asymp Y_i,\ \sum_{l\le i}L_l^2\asymp B_i$。故对 $l>i$ 有 $(V_l/L_l)^2\lesssim Y_i/B_i$，将前 $i$ 层及后续层分开就得 $Y_j\lesssim (Y_i/B_i) B_j$。

取充分大的固定 $M$，$n_l$ 为首个 $Y_i\ge M^l$ 的指标。由[荷二发散](ordinarybubble.md)及相邻比有界，$n_l$ 存在且对大 $l$ 有 $M^l\le Y_{n_l}\le9 M^l$。每块 $(n_{l-1},n_l]$ 在 (6) 级数中的贡献至多 $C_M H_{n_{l-1}}^{-\nu}$。故假设 (6) 左端，则 $\sum_l H_{n_l}^{-\nu}=\infty$。

另一方面，[共同选壳 (7)](recurrence.md)给 $\sum_{i\le n_l,i\in\mathcal I}v_i^2\ge cY_{n_l}$。选 $M>36/c$，舍去 $i\le n_{l-1}$ 至多损失 $cY_{n_l}/4$。再舍去
$$
                    a_i^2/v_i^2>(4/c)B_{n_l}/Y_{n_l}
$$
的指标也至多损失 $cY_{n_l}/4$，直接加 $a_i^2$ 即知。留在本块的指标满足 $1+\log(a_i^2/v_i^2)\le C H_{n_l}$。因此
$$
          \sum_{i\in\mathcal I} w_i v_i^2=\infty,\qquad
          w_i=\frac1{Y_i[1+\log(a_i^2/v_i^2)]^\nu}.
$$
由 (7)，$\sum_{i\in\mathcal I}w_i Z_i$ 的有限截断二阶矩至多为常数乘其均值加均值平方，略去有限初段。各 $w_i$ 有界。二阶矩法及[单端尾平凡的应用](recurrence.md#只在同壳支付普通平方泡图)即给 (6)。

## 少数半径就够

由上述论证，若 (6) 的右端不成立，则 $\sum_l H_{n_l}^{-\nu}<\infty$。因 $H_i\lesssim H_j$ 对 $i\le j$ 成立，必有 $l/H_{n_l}^\nu\to0$，看从 $l/2$ 到 $l$ 的尾和即可。夹在相邻阈值之间，再用固定倍率可比，得全列必要条件
$$
 \boxed{\quad
  \Pr\{|\gamma\cap\gamma'|<\infty\}>0
   \quad\Longrightarrow\quad
   \frac{[1+\log(\mathcal B_R/\mathcal K_R)]^\nu}
        {\log(2+\mathcal K_R)}\longrightarrow\infty .\quad}             \tag{8}
$$
用[两泡图乘积下界 (1)](kernelgain.md)得 $\mathcal K_R\gtrsim(\log R)^2/\mathcal B_R$。故 (2) 即使仅沿无穷多个半径成立也与 (8) 矛盾，取 $\epsilon=\min(1/2,1/\nu)$ 即可。

临界性用于单端律、欧拉路高阶矩、共同选壳和尾部输入，最后一步还用临界折叠。此处控制两条独立普通单端链，没有把它们等同于磁窗四端的差方向重配链。对数幂尚未除去，泡图相对末壳的全尺度上界仍未解决。
