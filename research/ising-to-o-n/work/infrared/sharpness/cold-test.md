# 任意切向测试的次阶低温响应

[平面荷源](cold-source.md)中的首项传播只需要二次型期望值。以下给出任意多项式测试的前两阶响应，允许把坐标原点选在源集以外。关键是绝对坐标产生的项在两个来源之间抵消。

设连通有限图的各原边强度为 $\beta J_a$，记 $\epsilon=\beta^{-1}$，$n=N-1\ge1$。在任一点 $*$ 固定北极，以
$$
   \sigma_i=(\sqrt{1-\epsilon |X_i|^2},\sqrt\epsilon X_i),
          \qquad X_*=0
$$
为近北极图表。令 $G$ 为接地于 $*$ 的 Green 矩阵，$X$ 在高斯极限下有 $n$ 个独立列，协方差均为 $G$。球面期望与高斯期望分别记作 $\mathbb E_\epsilon,\mathbb E_G$。

设 $F$ 为支于 $S$ 的光滑正交不变读数，满足
$$
 F=F_*-\frac{\epsilon}{2}\sum_{b}|b^{\mathsf T}X|^2+O(\epsilon^2),
$$
这里每个 $b$ 是支于 $S$ 的零和实向量，数目有限。取 $o\in S$，定义
$$
 u^b=G b,\qquad u^s=G(\mathbf e_s-\mathbf e_o),\qquad
       U_i^2=\sum_{s\in S}(u_i^s)^2 .
$$
不要求这些 $b$ 张成所有源对比方向。若有负系数，以下等式也可按线性性分别应用。置
$$
 \begin{aligned}
 D_{v,\alpha}&=\sum_i v_i\partial_{X_i^\alpha},\qquad
 \mathcal H_T(v)=\sum_{\alpha=1}^n \mathbb E_G D_{v,\alpha}^2 T,\\
 K_v(a)&=\frac n2(v_i^2+v_j^2)-v_i v_j
            \quad (a=ij),\qquad
 \psi^a=G(\mathbf e_i-\mathbf e_j).
 \end{aligned}
$$
对固定次数、系数有界、只读点集 $A$ 的任意切向多项式 $T$，有
$$
 \boxed{\begin{aligned}
  \operatorname{Cov}_\epsilon(F,T)
   ={}& -\frac{\epsilon}2\sum_b\mathcal H_T(u^b)\\
      &-\frac{\epsilon^2}2\sum_{a,b}J_aK_{u^b}(a)
                                            \mathcal H_T(\psi^a)
       +\epsilon^2 O\left(\sum_{k\in A} U_k\right)+O(\epsilon^3).
 \end{aligned}}                                                        \tag{1}
$$
常数对任意紧正耦合盒一致。若 $T$ 的系数范数为 $\lambda$，两项误差都可相应乘 $\lambda$。可在全图以 $X_i=\epsilon^{-1/2}\sigma_i^\perp$ 定义测试。远离同向区的贡献指数小。

## 四阶源项

把 $F_*-F$ 减去 $\tfrac12\sum_b|\sum_i b_i \sigma_i|^2$。差的 $\epsilon^2$ 系数只依赖 $S$ 上的切向差，因为差严格正交不变，低于该阶的项全为零，而一个 $\sqrt\epsilon$ 倍固定向量的整体转角在切坐标的首阶只作共同平移。这样的多项式与 $T$ 的高斯协方差为 $O(\sum_{k\in A}U_k)$。事实上 Wick 配对必须至少有一条跨组收缩，且所有源差与 $X_k$ 的协方差受 $U_k$ 控制。

因此只须证明
$$
 F_*-F=\epsilon f+\epsilon^2 g+O(\epsilon^3),\qquad
 f=\tfrac12|b^{\mathsf T}X|^2,\qquad
 g=\tfrac18\left(\sum_i b_i|X_i|^2\right)^2
$$
的情形。以下写 $u=Gb$。高斯分部给出
$\operatorname{Cov}_G(f,T)=\mathcal H_T(u)/2$。球面测度相对高斯的对数密度中，去掉常数的 $\epsilon$ 项为
$$
          P=\tfrac12\sum_i |X_i|^2
              -\tfrac18\sum_{a=ij} J_a(|X_i|^2-|X_j|^2)^2 .
$$
由此在 $\epsilon^2$ 阶需计算
$$
 \operatorname{Cov}_G(g,T)+
 \mathbb E_G\big[(f-\mathbb E_G f)(T-\mathbb E_G T)
                                  (P-\mathbb E_G P)\big] .
$$
对后一项再作高斯分部。两次导数中只要有一次落在 $T$ 上，系数就含某个 $u_k$，$k\in A$，可纳入 (1) 的误差。因此要保留的量为
$$
          \operatorname{Cov}_G\left(g+\tfrac12\sum_\alpha
                                       D_{u,\alpha}^2P,T\right).       \tag{2}
$$

## 两次收缩的抵消

对任意实对称矩阵 $B$，二次式 $\sum B_{ij}X_i\cdot X_j$ 与 $T$ 的高斯协方差只用到矩阵在
$$
                  v^k=G\mathbf e_k,\qquad k\in A
$$
上的双线性值。确切地，协方差为
$\sum_{\alpha,k,l}((v^k)^{\mathsf T}Bv^l)
\mathbb E_G[\partial_{k\alpha}\partial_{l\alpha}T]$。以下用对角值写恒等式，混合值用极化。只需考察 $v$ 为一个 $v^k$ 或两个这样的向量之和。此时 $v_s-v_o=O(\sum_{k\in A}U_k)$ 对 $s\in S$ 成立。

写 $r_i=|X_i|^2$。忽略常数有
$$
 \sum_\alpha D_{u,\alpha}^2P
  =-\sum_{a=ij}J_a|u_i X_i-u_j X_j|^2
   -\tfrac n2\sum_{a=ij}J_a(u_i^2-u_j^2)(r_i-r_j) .
$$
其二次型在 $v$ 上的值为
$$
        \sum_a J_a K_u(a)(v_i-v_j)^2
                   -\sum_i b_i u_i v_i^2-n\sum_i u_i^2v_i(Lv)_i .     \tag{3}
$$
这里 $L$ 是未接地的全图 Laplace 矩阵。确实，第一项平方和分解为 $\sum_i b_i u_i v_i^2+\sum J_a u_i u_j(v_i-v_j)^2$，第二项利用
$L(v^2)_i=2v_i(Lv)_i-\sum_jJ_{ij}(v_i-v_j)^2$ 即得。由于 $Lv$ 只支于 $A\cup\{*\}$ 且 $v_*=0$，(3) 的末项属于误差，倒数第二项为
$-v_o^2 b^{\mathsf T}G b+O(\sum_{k\in A}U_k)$。

现在看 $2g$。Wick 配对中由恰两条线连到 $T$ 的部分，等价于如下二次型与 $T$ 作协方差，其在 $v$ 上的值为
$$
             \sum_{ij} b_i b_j G_{ij} v_i v_j
             +\frac n2\left(\sum_i b_iG_{ii}\right)
                              \left(\sum_j b_j v_j^2\right) .
$$
首项为 $v_o^2 b^{\mathsf T}G b+O(\sum_{k\in A}U_k)$，后一项属于误差，因 $b$ 零和。若四条线全连到 $T$，系数含
$\sum_i b_i v_i^k v_i^l=O(\sum_{k\in A}U_k)$，也属于误差。因此 (3) 的倒数第二项正好被抵消到所需精度。代入 (2)，只余
$\tfrac12\sum_a J_a K_u(a)\mathcal H_T(\psi^a)$，即得 (1)。

这一抵消说明，钉住测边得到的缩图上即使源的各点有相同的非零高斯平移，也不会把该平移当成一次真实的响应。展开的局部截断和一致性可用[旋转分部的球冠估计](cold-source.md#旋转分部与高斯方程)。
