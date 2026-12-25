# 双流首达割的正核

研究推导，待复核。给出[普通开迹首次到达](once.md)的双流版本。这次把半图边界上的两个角表分开，得到条件磁化的一个正半定核分解。它同时给出两列定向中的一列沿实际开迹到达割的位置，以及另一列与该次到达相关的方向。最后的方向符号可能抵消。

## 两个边界的乘积

取任意有限铁磁 XY 图，指定一组边界点 $D$，$x\notin D$。给定边界角 $w=(w_i)_{i\in D}$，各 $|w_i|=1$，以 $Z(w)$ 和 $U(w)$ 表示未归一的配分和插入 $z_x=e^{i\theta_x}$ 的配分。允许 $D$ 内有边。存在实 Fourier 系数逐项非负的核 $K_i(w,v)$，满足
$$
 \boxed{\qquad U(w)Z(v)=\sum_{i\in D} w_i K_i(w,v),\qquad
           K_i(w,v)=K_i(v,w).
       \qquad}                                                      \tag{1}
$$
核 $K_i(w,\bar v)$ 作为 $w,v$ 的核是正半定的，两个变量各自旋转都不改变它。具体有
$$
               K_i(w,v)=\int Z^r_q(w) Z^r_q(v)\,d\rho_i(r,q),         \tag{2}
$$
其中 $Z^r_q$ 在所有点乘以 $\prod z_a^{q_a}$，只把面外自旋在**相互作用**中乘以 $0\le r_a\le1$，不改插入本身，$q$ 是总和零的整数荷表，$\rho_i$ 为正测度。

证明对两份物理流取方向之差，即第一份保持方向，第二份整体反号。在 $D$ 外每点均匀配对入出半边，从 $x$ 的外腿沿差方向走到首次碰 $D$ 为止。有向边的约定取一步 $a\to b$ 在第一份给出 $\bar z_a z_b$，在第二份给出 $z'_a\bar z'_b$。若所走的全部边都在第一份，乘起点 $z_x$ 后恰留下 $w_i$，$i$ 为触面位置。若有一组步取第二份，只需在两份中各加上同一荷
$$
                    q=\sum_{a\to b\,\text{取第二份}}(a-b).
$$
这是按半边相乘得到的，无须先假设单份中每一段守恒。连同最后一步在 $D$ 的端头也按此法处理。

每一步、每种层别乘 $J_{ab}/2$，沿路每次在 $D$ 外的访问有一段非负停留时间，按 Lebesgue 测度积分，要求各点总量 $\ell_a<1$，并取 $r_a=\sqrt{1-\ell_a}$。这样对所有到 $i$ 的路求和即 $\rho_i$。事实上，给用到的箭头选择编号后只余未用箭头的边阶乘，每个点的配对分母按[一次到达式 (2)](once.md#有限图上的分离)中的单纯形积分处理，区别只是现在要给两份的全部剩余半边同时乘 $r_a$。取出一路后，其余配对不受限。还原两份物理方向及求和即得 (2)。按总步数用时间单纯形阶乘上界，有限图上一致绝对收敛。每个 $Z_q^r$ 的 Fourier 系数非负，标量乘积给 (1)，也给出所说的核正性。

写 $F=U/Z$。由 (1) 还有
$$
 \begin{aligned}
  F(w)-F(v)&=\sum_i(w_i-v_i)\frac{K_i(w,v)}{Z(w)Z(v)},\\
  \partial_{\theta_i}F(w)&=\mathrm i w_i K_i(w,w)/Z(w)^2,\qquad
                   w_i=e^{\mathrm i\theta_i},\\
  F(w)&=\sum_i w_i\, K_i(w,\bar w)/Z(w)^2.
 \end{aligned}                                                       \tag{3}
$$
最后一行中所有系数都非负，第二行用的却是另一条对角线。若只取 $w$ 任意外角，不能当作两条对角线相同。对 $w,v$ 的任意有限有界多圆环，按 Laurent 变量即把 $\bar w_i$ 改成 $1/w_i$ 来看 (1)、(2)，仍有局部一致收敛。特别取 $v=\bar w$ 时，$Z(w)\ne0$ 的范围给出
$$
             \operatorname{Im} F(w)=
             \sum_i \operatorname{Im} w_i\, K_i(w,\bar w)/|Z(w)|^2 .
$$
这里 $w$ 不必在单位圆上。若各 $w_i$ 的虚部严格正，$Z(w)\ne0$ 也可由[带荷稳定性](../../../ising-to-o-n/work/walsh/finite/pencil.md#荷变量与二元实稳定性)得到。将边界固定值看作内部点场的两组荷，分别由非负组合的 $w_i$ 和 $1/w_i$ 给出，虚部相反。对没有场的格点先加同号虚部，再用 Hurwitz，正实边界给出不恒零。面内边的指数单独保留即可。

## 首尾位置矩阵

现在将半图关于 $D$ 镜像复制，边界点逐点识别，面内边均计两次半权。置 $\Omega=Z/\|Z\|_2,\ u=U/\|U\|_2$，假设 $\|U\|_2>0$，范数取 $D$ 上 Haar 概率。以下也用 $\Omega,u$ 记相应 Fourier 向量，在总荷零和总荷一的两个 $\ell^2$ 空间中，系数为实非负。$S_i$ 是将 $D$ 上的荷表加第 $i$ 个单位荷的酉位移。以 $B_i$ 记 $K_i(w,\bar v)/(\|U\|_2\|Z\|_2)$ 的算子，则
$$
 \boxed{\qquad
    X=u\Omega^{\mathsf T}=\sum_i S_i B_i,\qquad
    B_i\succeq0,\qquad B_i(n,m)\ge0.
      \qquad}                                                        \tag{4}
$$
这些核均为迹类，由 (2) 即知。

在整个复制图上取一份 $x-x^*$ 的流和一份独立的真空，给定这两份有向箭头后按方向之差作一次均匀配对。令 $p_{ij}$ 为从 $x$ 出发的开迹在 $D$ 上第一次访问 $i$、最后一次访问 $j$ 的概率。再令 $p_{i,*}=\sum_jp_{ij}$。则
$$
       p_{ij}=\langle S_iB_i,S_j B_j\rangle_{\rm HS},\qquad
       p_{i,*}=\langle u,S_i B_i\Omega\rangle ,\qquad
       p_{ii}=\|B_i\|_{\rm HS}^2.                                   \tag{5}
$$
事实上在 $D$ 上配对之前，两侧各有从外腿到面的唯一一段。给定这两段和所有半图资料，$D$ 上的任意合法配对都会将两外腿接起，首次与最后访问正是两段的端头。两侧的物理净流在 $D$ 各自守恒由两个角表的正交积分保证，故对 (1) 的 $i,j$ 两项作内积即得该项质量，归一化给出 (5)。尤其 $p_{ij}$ 是逐项非负的正半定矩阵。

令 $d_i$ 是合表在 $i$ 的半度数。记 $P$ 为这一列配对所得开迹恰好一次访面的概率，$I,J$ 是第一次和最后一次到达的点。则有
$$
       P=\mathbb E\frac{\mathbf1_{I=J}}{d_I},\qquad
       \frac{(\sum_i\|B_i\|_{\rm HS}^2-\Pr(\max_i d_i>L))_+}L
                   \le P\le\sum_i\|B_i\|_{\rm HS}^2 .               \tag{6}
$$
在 $I=J$ 时，有一次指定配对正好将这两段直接相连，概率为 $1/d_I$，这就证明了 (6)。若 $C=\max_{i\in D}\sum_jJ_{ij}$（按整图计），则
$$
       \Pr(\max_i d_i>L)
            \le |D|\,e^{2C(e-1)-2L}/G(x,x^*) .
$$
事实上把一个 $i$ 的全部邻边增加到 $e$ 倍，按两份总数的指数矩作 Markov，并在带荷分子把插入按模一放大。这里的余图会带荷，故[普通开迹](once.md#有限图上的分离)中只比较无荷配分就能估计指定配对代价的做法不直接适用。

## 迹、首达与到面磁化

令
$$
      a_i=\langle u,S_i\Omega\rangle=G(x,i)/\sqrt{G(x,x^*)}.
$$
则
$$
 \boxed{\qquad
        \operatorname{Tr}B_i\le a_i,\qquad
        p_{i,*}\le a_i^2,\qquad
        \frac{1}{|D|}\le\sum_i p_{i,*}^2
                \le\sum_i\|B_i\|_{\rm HS}^2
                \le\sum_i a_i^2\le\|G_{DD}\|.
      \qquad}                                                        \tag{7}
$$
第一项可由 (4) 逐项取 $S_i^*$ 后对角求和。令 $h_i=S_i^*u$。还有 $B_i(n,m)\le h_i(n)\Omega(m)$，交换 $n,m$ 后也成立。因此
$$
          p_{i,*}=\sum_{n,m} h_i(n) B_i(n,m)\Omega(m)
                              \le\langle h_i,\Omega\rangle^2.
$$
中间各式用 (5) 或迹控制 Hilbert–Schmidt 范数，最后将向量 $S_i\Omega$ 投影到 $u$ 即得。

还有一条一侧检验。任意实表 $l_i$ 满足
$$
        \sum_{i,j} l_i l_j p_{ij}
             = \Big\|\sum_i l_i S_i B_i\Big\|_{\rm HS}^2 .
$$
若想模仿[普通链的 (3)](once.md#有限图上的分离)得到 $\sum_i p_{ii}\ge c/\|G_{DD}\|$，一个办法是把 $p_{ij}$ 控制为 $C G_{ij}\sqrt{p_{ii}p_{jj}}$。这里的 $p_{ij}$ 既可以写成 (5)，也可写成 (2) 中两位置的交叉项。在后者里每份内积会出现同一非零背景上的荷移动，尚未得到这样的上界。

## 首达条件下的反向配对

设半图连通，边强均正。此时所有总荷适合的 Fourier 项都严格正。在 (4) 的两个向量平方上独立抽 $A\sim u^2$、$B\sim\Omega^2$。记
$$
  f_i=\frac{B_i(A-\delta_i,B)}{u(A)\Omega(B)},\qquad
  L_i=\frac{u(B+\delta_i)\Omega(A-\delta_i)}{u(A)\Omega(B)} .
$$
则
$$
 \begin{aligned}
    &\sum_i f_i=1,\quad 0\le f_i\le\min(1,L_i),\quad
       p_{ij}=\mathbb E f_i f_j,\quad \mathbb E L_i=a_i^2,\\
    &p_{ij}\le\mathbb E L_i L_j
           =G(i,j)\langle S_i^*u,S_j^*u\rangle .
 \end{aligned}                                                      \tag{8}
$$
其中最后一个内积是按到面配分的带荷平方模取平均时的面上二点，并没有用真空二点将它放大。前一行由 (4)、(5) 直接展开，$f_i\le L_i$ 用 $B_i$ 的对称性。后一行先对 $A,B$ 分开求和即可。

以条件概率 $f_i$ 抽 $I=i$。把 $(A,B)$ 换成 $(B+\delta_i,A-\delta_i)$ 是对合，使原来的联合概率乘 $L_i^2$，使 $f_i$ 除以 $L_i$。因此对非负可测 $g$ 有
$$
     \mathbb E g(L_I)=\mathbb E[L_I g(1/L_I)] .
$$
写 $T=\sum p_{ii}$，则对每个 $t>0$，
$$
   \Pr(L_I\ge t)\le\sqrt{T\sum_i a_i^2/t}
                            \le\sqrt{T\|G_{DD}\|/t}.                 \tag{9}
$$
确实对 $\sum_i\mathbb E f_i\mathbf1_{L_i\ge t}$ 用 Cauchy 和 (8)。所以若沿一列图有 $T\|G_{DD}\|\to0$，必有 $L_I\to0$（依概率），同时始终有 $\mathbb E L_I=1$。这是首末端重合过少时所必需的一种失去一致可积性的情形。它本身尚未给出所需下界。
