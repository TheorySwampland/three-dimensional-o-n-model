# 添标与旧标签同圈概率

取整数 $N=2\alpha\ge2$。对任意有限阶实对称正定矩阵 $A$，要求 $A^{-1}$ 的非对角元非正。以
$$
 p=\operatorname{per}_\alpha A,\qquad
    \mathbb P_A(\pi)=p^{-1}\alpha^{\#\mathrm{cyc}(\pi)}
                                    \prod_a A_{a,\pi(a)}
$$
给指标的置换赋权。对不同标签 $i,j$，记 $L_{ij}(A)$ 为它们处于同一置换圈的概率。下述条件均只针对给定的同一个 $N$。

1. 对所有上述矩阵，添加一个标签后，旧标签同圈概率不减。扩大后的矩阵也须为上述类型。
2. 对所有这样的 $A$ 以及所有 $b$ 满足 $A^{-1}b\ge0$，
   $$
                   \partial_{bb^\top}L_{ij}(A)\ge0 .                    \tag{1}
   $$
3. 对所有有限零场铁磁单位球面图、任意非负耦合 $J$ 以及顶点对 $i,j$、$a,b$，有
   $$
         \operatorname{Cov}\big((s_i\cdot s_j)^2,s_a\cdot s_b\big)
                              \ \ge 0 .                                \tag{2}
   $$

**结论。** 这三个条件等价，各自都推出一般的两键正关联。下面证明等价性与推论，尚未在一般图上证明这些条件。条件 (2) 比较一个二阶球谐与一个一阶球谐，不能直接由一阶球谐之间的正关联得到。

## 旧圈在添标时不分裂

给定 $A_+=\left(\begin{smallmatrix}A&b\\ b^\top&a\end{smallmatrix}\right)$。若新点自成一圈，只多因子 $\alpha a$。否则从它的圈中删去该点，将前后两弧合成一条有向弧，旧标签之间是否同圈不变。因此若 $p_L=p L_{ij}$，
$$
 p(A_+)=\alpha a\, p(A)+\partial_{bb^\top}p(A),\qquad
 p_L(A_+)=\alpha a\, p_L(A)+\partial_{bb^\top}p_L(A).
$$
这是多项式恒等式，允许 $A$ 有零元。记 $M=\nabla\log p$，按有向矩阵元单独微分，有
$$
 \boxed{\qquad
       L_{ij}(A_+)-L_{ij}(A)=
                \frac{\partial_{bb^\top}L_{ij}(A)}{\alpha a+b^\top M b}.
       \qquad}                                                         \tag{3}
$$
若扩大后的逆矩阵符合要求，则 $A^{-1}b\ge0$。反向，先假设 $A^{-1}$ 的非对角严格负，给定 $d=A^{-1}b\ge0$。选 $a$ 充分大，旧块的逆只增加 $dd^\top/(a-b^\top d)$，故扩大后满足要求。一般情况先逼近 $A^{-1}$，保持 $d$ 固定再取极限。因而前两个条件等价。这一段对所有实 $\alpha>0$ 成立。

对 (1) 作正对角合同可以取 $b=\mathbf1,\ A^{-1}\mathbf1\ge0$，零值用微扰处理。若矩阵元全正，(1) 即
$$
  \operatorname{Cov}_{\mathbb P_A}
    \left(\mathbf1_{\{i,j\text{ 同圈}\}},
          \sum_\ell \frac1{A_{\ell,\pi(\ell)}}\right)\ge0 .            \tag{4}
$$
后一观测还可逐弧减去
$\tfrac12(A_{\ell\ell}^{-1}+A_{\pi(\ell),\pi(\ell)}^{-1})$，因为总和为常数。减后每条弧的代价均非负，由 $A_{\ell j}\le A_{\ell\ell}$ 即得，见[方向归一化](../dimer-hit/cubic/minor.md#向量归一与非对角检验)。

## 同圈概率是二阶球谐

对 $N$ 列独立的中心高斯，协方差均为 $A$，用 $\prod_i |X_i|^2$ 重权后归一，记为 $\mathbb E_S$。置 $U_i=X_i/|X_i|$，以及
$$
                   B_N(t)=\frac{Nt^2-1}{N-1}.
$$
有恒等式
$$
 \boxed{\qquad
          \mathbb E_S B_N(U_i\cdot U_j)=(1+\alpha) L_{ij}(A).
       \qquad}                                                         \tag{5}
$$
证明时在每个标记里选择一根轴，写
$|X_i|^2=\sum_{q=1}^N (X_i^q)^2$。给定选择，沿各轴独立取矩，每轴给出该轴标签上的 $1/2$ 积和式及共同常数，见[高斯矩公式](../continuity/permanent.md#从键到半径再到矩)。因而也可先依 $\mathbb P_A$ 取置换，再给每圈独立均匀选择一根轴。令 $W_i=(U_i^1)^2$。第一轴选择指标的两点协方差在后一构造中为 $(N-1)L_{ij}/N^2$，在前一构造中为 $\operatorname{Cov}_S(W_i,W_j)$。另一方面，整体旋转平均给
$$
       \mathbb E_S W_i W_j
               =\frac{1+2\mathbb E_S(U_i\cdot U_j)^2}{N(N+2)} .
$$
结合 $\mathbb E_S W_i=1/N$ 得到 (5)。

## 向球面图传递

若 (1) 成立，将精度改成 $A^{-1}-tdd^\top$，$d\ge0$。未重权协方差的导数即 $(Ad)(Ad)^\top$，(5) 因而给
$$
       \operatorname{Cov}_S\big(B_N(U_i\cdot U_j),|X_d|^2\big)
                       \ge0,\qquad X_d=\sum_\ell d_\ell X_\ell .
$$
将每点重复标记 $m$ 次，用[克隆极限](../dimer-hit/cubic/minor.md#固定半径极限)实现。具体地，每个代表点接额外 $m-1$ 个独立小高斯增量叶，每行标记一次，选择的 $i,j,d$ 只用代表点。先在 $m$ 固定时把增量方差送零，取代表点精度 $2m I-J$，再让 $m\to\infty$。球谐有界，代表点半径平方趋于一，乘权及固定次多项式的一致可积性同该极限的证明。因此
$$
        \operatorname{Cov}\big(B_N(s_i\cdot s_j),|s_d|^2\big)\ge0.
$$
取 $d=e_a+e_b$ 即为 (2)。

## 从二阶回到一阶

在任意图上新增单位自旋 $s_o$，作用多出 $\epsilon s_o\cdot u$，其中
$u=s_b+\delta s_a$，$\delta>0$。先固定原图自旋，积分 $s_o$，由球面四阶矩，
$$
 \mathbb E[B_N(s_o\cdot s_b)\mid s]
     =\frac{\epsilon^2}{(N-1)(N+2)}
              \left[(u\cdot s_b)^2-\frac{|u|^2}{N}\right]
                    +O_\delta(\epsilon^4).
$$
对任意旧的点积 $C=s_p\cdot s_q$ 用 (2)，将相应协方差除以 $\epsilon^2$ 后令 $\epsilon\downarrow0$。边缘权改动为 $1+O_\delta(\epsilon^2)$，极限得到
$$
 \operatorname{Cov}\left(
     2\delta(1-1/N) s_a\cdot s_b+\delta^2 (s_a\cdot s_b)^2,\ C
                         \right)\ge0 .
$$
再除以 $\delta$ 后令 $\delta\downarrow0$，得到两键正关联。

## 回到添标

若 (2) 对任意图成立，上节已得两键正关联。对精度为 $A_+^{-1}$ 的场先只给旧点标记。给定全部长度后，方向是同一维数的球面铁磁。由 (2)，
$B_N(U_i\cdot U_j)$ 的条件均值随每个长度不减。由两键正关联，[长度平方的格条件](../continuity/permanent.md#从键到半径再到矩)成立，且不受单点标记影响。条件均值与新点长度平方非负相关，所以再乘新点的平方标记不减小该球谐的均值。原先积分掉新点后，旧场的未重权协方差正是 $A$。用 (5) 即得第一条，完成等价性证明。

## 两组颜色

对实 $\alpha=k+l,\ k,l>0$，可将每个置换圈独立染成两色，第一色的概率为 $k/\alpha$。若第一色标签集为 $S$，其律为
$$
       \mu(S)=p_k(S)p_l(S^c)/p_\alpha,\qquad
          p_k(S)=\operatorname{per}_k A_{SS}.
$$
于是 $\mu(i\in S)=k/\alpha$，两个标签的成员指标协方差为
$kl\,L_{ij}/\alpha^2$。对 (1) 的另一写法是
$$
   \operatorname{Cov}_\mu
        \left(\mathbf1_{\{i,j\in S\}},\
          b^\top [M_{k,S}+M_{l,S^c}] b\right)\ge0 .                   \tag{6}
$$
$M_{k,S}$ 为 $p_k(S)$ 的对数导数，按零补回。因成员指标的均值恒定，(6) 只读同圈概率导数，无须任意两个颜色得分之间的协方差都非负。即使已知 $\mu$ 满足格条件，第二个读数也未必递增。比如 $k=l$ 时它在取补下不变，一个处处递增而取补不变的读数只能是常数。这里需要进一步控制得分与二点读数之间的关系。
