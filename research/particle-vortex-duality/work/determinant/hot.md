# 大正质量下的绝对大荷费用

**研究推导，待复核。** 用[逐点乘法定标](absolute.md)与[强磁场和质量的共同公式](heated.md)。先在每个固定实物理质量平方 $t$ 下取热力学、格距和大荷极限，再送 $t=T\to+\infty$。这和[层质量随格距改变的实验](../diagonal/giant.md)次序不同。

## 质量改动与点费用

沿用[绝对式 (1)–(2)](absolute.md#结论)，记
$$
     \widehat\Lambda_t(F)=
                 \max_v\{v(F)-\mathcal E_{\rho,t}(v)\},\qquad
     Z_{N,t}(q;F)=z_{N,t}(q)\mathbb E_{q,t}\exp(L^3Y_L(F)).
$$
$Z_{N,t}$ 不带逐荷乘子。对任意两个固定实质量平方 $t<T$，在同一荷表和层号上，两份真空可以各自取允许的热力学聚点，质量可以各自趋于给定值。任意实 Schwartz 窗 $F$ 满足
$$
   \lim_{N,L\to\infty} L^{-3}
        \log\frac{Z_{N,T}(q;F)}{Z_{N,t}(q;F)}
                  =\widehat\Lambda_T(F)-\widehat\Lambda_t(F)\ge0 . \tag{1}
$$
右边不需要真空无折点。确实准确格点乘子在两边相同，取各自的绝对式即得等式。对每份 $t$ 费用有限的场，
$$
       \mathcal E_{\rho,t}(v)-\mathcal E_{\rho,T}(v)
                       =\int_{\mathbb R^3}[A(t,v)-A(T,v)]\,dy .
$$
这是因为两端的平方和对数减除完全相同，$A(T,v)\le A(t,v)$ 由[磁密度质量序](../convex/constant.md#结论)。费用在 $T$ 处也有限，单调收敛给上述非负积分。故 (1) 与[原格实倾斜质量序](../current/unique.md#真实磁通倾斜的质量序)一致。这里没有用各固定有限荷的连续比较常数对大荷一致。

令 $V=\sum_i g_{b_i}(\cdot-z_i)$ 为极限点表的 Coulomb 场，$g_b(y)=b y/(4\pi|y|^3)$，
$$
        C=\frac{e^2}{4\pi^2},\quad
        D_{\rm C}=\sum_{i<j}\frac{b_i b_j}{4\pi C|z_i-z_j|},\quad
        M_\rho=\frac\alpha2\sum_i |b_i|^{3/2},\qquad
        R_T=T^{-1/24}\log^k(2+T).
$$
这里 $\alpha=\eta(3/2)/(4\pi)$，$\eta$ 为 Dirichlet eta 函数，$k$ 固定充分大。对所有无散 $u\in L^2(\mathbb R^3)$，
$$
 \boxed{\quad
     \mathcal E_{\rho,T}(V+u)
       =D_{\rm C}-M_\rho(\log T+\gamma_{\rm E}-\log2)
            +\frac{\|u\|_2^2}{2C}
            +O_\rho\big(R_T(1+\|u\|_2^2)\big).
       \quad}                                                       \tag{2}
$$
在充分大 $T$ 时，这些 $V+u$ 正是全部有限费用场。特别以 $P_{\rm tr}$ 记无散正交投影，
$$
 \boxed{\quad
       \widehat\Lambda_T(F)
          = M_\rho(\log T+\gamma_{\rm E}-\log2)-D_{\rm C}
            + V(F)+\frac C2\|P_{\rm tr} F\|_2^2+O_{\rho,F}(R_T).
       \quad}                                                       \tag{3}
$$
在有界 Schwartz 窗族上误差一致。取 $F=0$ 即给真实绝对配分的大正质量首项及有限常数。再减去 (1) 即可从大正质量的点核回到任意指定实质量，准确带回 $t$ 的有限部分。

## 径向有限部分

仍记 $J_T(v)=A(T,v)-Q(v)$，$Q(v)=|v|^2/(2C)$，$\lambda=\sqrt{4\pi}\alpha$。令
$$
      \Psi_T(b)=j_T(b)+c(b)+\int_{|x|>1}J_T(g_b(x))\,dx ,
$$
其中 $j_T(b)$ 取[径向常数 (2)](excision.md#换到原格点乘子)。由[留数给出的统一上界 (2)](../localcost/growth.md#先提高质量再以凸性返回)，在充分大的 $T$ 上
$$
    0\le J_T(v)\le K T^{-1/2}|v|^2,\qquad
    0\le \mathcal L_T(v)\le K T^{-1/2}|v|^2 .                        \tag{4}
$$
第二式直接用 $W_u(v)\le K u^{1/2}|v|^2$。因此 $\Psi_T$ 的外部积分至多 $K b^2 T^{-1/2}$。以 $q=|b|/(4\pi r^2)$ 作径向变量，有 $4\pi r^2|dr|=|b|^{3/2}q^{-5/2}dq/(4\sqrt\pi)$。用 (4) 及[共同压强 (1)](heated.md#结论)，得
$$
 \begin{aligned}
 &\int_{\mathbb R^3}|J_T(g_b)-\mathcal L_T(g_b)|\,dx\\
 &\quad\le K|b|^{3/2}\left[
      T^{-1/2}\int_0^{T^{11/12}}q^{-1/2}\,dq
    + T^{4/3}\log^k(2+T)\int_{T^{11/12}}^T q^{-5/2}\,dq
    + \int_T^\infty q^{-7/6}\log^k(2+q)\,dq \right]\\
 &\quad\le K' |b|^{3/2}R_T .
 \end{aligned}                                                       \tag{5}
$$
此处不把与 $q$ 无关的大质量误差积到无穷远。

由[时长减除换成空间减除](field.md#时长减除换成空间减除)，
$$
  \int W_u(g_b(x))\,dx=\tfrac\alpha2 |b|^{3/2},\qquad
  c(b)=\iint(\mathbf1_{|x|<1}-\mathbf1_{u<1})W_u(g_b(x))\,dx\,\frac{du}u .
$$
第二式按 $x=\sqrt{|b|u}\,z$ 换元时出现 $|\log(|b||z|^2)|$，乘上 $W_1(g_1(z))$ 可积。按 (5) 换成 $\mathcal L_T$，再以 $\lambda |v|^{3/2}=\int W_u(v)\,du/u$ 消去空间减除项，剩下
$$
 \begin{aligned}
    \Psi_T(b)
        &=\tfrac\alpha2 |b|^{3/2}
              \int_0^\infty(e^{-Tu/2}-\mathbf1_{u<1})\frac{du}u
                                         +O(|b|^{3/2}R_T)\\
        &=\boxed{\,\tfrac\alpha2 |b|^{3/2}
                       (\log2-\gamma_{\rm E}-\log T)
                                      +O(|b|^{3/2}R_T)\,}.          \tag{6}
 \end{aligned}
$$
时长积分的绝对收敛也由第一式直接看出，常数由[指数积分的零点展开](../lattice/plateau.md#零频原子的传递)给出。对任一使外部积分收敛的 $T$，还有精确等式 $\Psi_T(b)=|b|^{3/2}\Psi_T(1)$。确实把 $c(b)$ 并入积分后，空间减除项换成 $\int_0^1 W_u(g_b)\,du/u$，再以 $x=\sqrt{|b|}\,z$ 作整体缩放即可。

## 多点的相互作用

记 $g_i=g_{b_i}(\cdot-z_i)$。由 (4) 及[单点减除的有限性判准](../match/part.md#单点减除)，有限费用的场恰为 $v=V+u$，$u$ 是无散的全空间平方可积场。由[径向梯度的正交性](../localcost/collapse.md#平方项)，
$$
   \lim_{\sigma\downarrow0}\left[
       \int_{\min_i|x-z_i|>\sigma}Q(V+u)\,dx
                     -\sum_i \frac{b_i^2}{8\pi C\sigma}\right]
              =D_{\rm C}+\frac{\|u\|_2^2}{2C}.
$$
逐个小球内使用[点核的扰动界 (3)](../localcost/growth.md#点核内的扰动)，得 $J_T(V+u)-\sum_i J_T(g_i)$ 绝对可积。故
$$
 \begin{aligned}
     \mathcal E_{\rho,T}(V+u)
       &= D_{\rm C}+\frac{\|u\|_2^2}{2C}
                       +\sum_i\Psi_T(b_i)+\mathcal B_T(u),\\
     \mathcal B_T(u)
       &=\int\left[J_T(V+u)-\sum_i J_T(g_i)\right]\,dx .
 \end{aligned}                                                       \tag{7}
$$

取 $d=T^{-1/3}$ 使各点半径 $d$ 的球互离。各 $J_T(g_i)$ 在本球外以及 $J_T(V+u)$ 在全部球外，积分和由 (4) 控制为 $O_\rho(T^{-1/2}(d^{-1}+\|u\|_2^2))$。在第 $i$ 球内，
$$
   \|V+u-g_i\|_{L^2(B_i(d))}\le\|u\|_2+K_\rho d^{3/2}.
$$
因此由同一扰动界，球内 $J_T(V+u)-J_T(g_i)$ 的绝对积分至多 $K_\rho\sqrt d(1+\|u\|_2^2)$。代回 (7) 得
$$
                  |\mathcal B_T(u)|
                        \le K_\rho T^{-1/6}(1+\|u\|_2^2).
$$
结合 (6) 即得 (2)。在有界 Schwartz 窗族上，减去 $v(F)$ 后的所有近极小场对应的 $u$ 都留在同一二阶范数球中，由 (2) 的正二次下界及试场 $u=0$ 即知。取极值得 (3)。事实上由 (7)，近极小化时 $\sum_i\Psi_T(b_i)$ 完全约去，归一到零窗后误差可改成 $O_{\rho,F}(T^{-1/6})$。

## 顺次的场极限和热测度

从[真实乘法定标](absolute.md#结论)再去掉同一套大质量因子，令
$$
   \widetilde\Xi_{N,L,T}
     =\exp\left[-\tfrac12(\log T+\gamma_{\rm E}-\log2)
                                \sum_i\Delta_{n_i}\right]
                                     \widehat\Xi_{N,L,T}.
$$
按固定 $T$ 先送 $N,L\to\infty$，再送 $T\to\infty$，在此顺次的上、下极限意义，这份有限测度满足速度 $L^3$ 的强缓增分布上下界，费用为
$$
  \mathcal E_\infty(V+u)=D_{\rm C}+\frac{\|u\|_2^2}{2C}
                \qquad(u\in L^2,\ \operatorname{div}u=0),
$$
其余为无穷。首先由[单荷指数的首项](index.md#结论)，$\sum_i\Delta_{n_i}/(2L^3)\to M_\rho$。再由 (2)，加回 $M_\rho(\log T+\gamma_{\rm E}-\log2)$ 的费用在每个二阶范数有界球上一致收敛，并且有共同的正二次下界减常数。对闭集的近极小序列可在同一球内取弱收敛子列，该球弱拓扑到强缓增分布的嵌入连续，平方范数弱下半连续。开集下界逐个固定场即可。以 $e^{L^3 v(F)}$ 再倾斜并按自身归一时，极限率为
$$
          \frac1{2C}\|u-C P_{\rm tr}F\|_2^2 .
$$
证明中从未把固定质量的点表定理当成对 $T=T(N,L)$ 一致的估计。

另由 (1)，对固定点表和窗，$d\widehat\Lambda_t(F)$ 在实线上是局部有限的正测度，这里用分布导数。由 (3)，当 $s\to\infty$，在 $a$ 的任意正紧段有
$$
      \widehat\Lambda_{s a}(F)-\widehat\Lambda_s(F)
                        =M_\rho\log a+O_{\rho,F}(R_s).
$$
故该测度在正半轴经 $t\mapsto t/s$ 推前后，弱星局部收敛到 $M_\rho\,da/a$。只需对紧支光滑窗分部积分，再由单调性在每个紧段上一致控制质量。此结论不要求逐个质量的导数存在。
