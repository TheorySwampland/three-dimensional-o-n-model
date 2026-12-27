# 同参距离的增长盒只需对数半宽

**研究推导，待复核。** 三维临界自由 XY，取[秩一实际穿越](../analytic/anchor.md)的条件，特别可假设全轴没有非磁三次正底。也可直接给出它所用的单律势、速度估计、秩及通道。原格时刻 $t$ 的字母律为 $p_0$，以一枚固定柱定参的不动字母律为 $q$，向粗为正时间，$p_j$ 在同一通道链上。各位由整块内真角和独立私有数生成。记
$$
      \mu_{j,A}=(p_{j,A}+q_A)/2,\quad
      g_{j,A}=(p_{j,A}-q_A)/(p_{j,A}+q_A),\quad
      D_j(A)=\|g_{j,A}\|_{\rho,\mu_{j,A}},\quad
      d=\sup_{n\ge1}(1+n)^{-a}D_0(B_n).
$$
$a\ge4$，$1<\rho<2$ 在[整盒相邻步 (2)](../analytic/chain.md#结论)允许的范围内。取 $L=\log(e/d)$。从一份开弧中取更小的弧，如同[同参选点](../analytic/anchor.md)。先给定 $\theta>0$ 任意小，取 $\gamma$ 满足
$$
                     1<\gamma<\rho<\gamma+\theta(\rho-1).
$$

## 同一参照下的任意对数长度

对任意固定 $A_0<\infty$，沿内部实段的充分晚时刻有
$$
  \sup_{|j|\le A_0 L}\sup_{n\ge1}
       (1+n)^{-a}\|p_{j,B_n}^{1/\rho}-p_{0,B_n}^{1/\rho}\|_{\ell^\rho}
                                  \le d^{\gamma-o(1)},             \tag{1}
$$
因此 $\sup_n(1+n)^{-a}D_j(B_n)\le C d$，整段不必移动 $q$。确实[当前距离的双向时间](../analytic/anchor.md#由当前距离取得所需的双向时间)同时给 $w(t)\le C d^\gamma$ 和 $|\partial_t\log w|=o(1)$。$L=o(M(t))$，任意固定 $A_0$ 的时段内参数总变化至多 $C Ld^{\gamma-o(1)}=o(1)$，先停在略大闭弧两端即可。按实际相邻步叠加得到 (1)。开根距离的比较只须逐原子在两边质量和为一时用一元函数，常数可依赖 $\rho$。

## 只留下很小的事件

沿这样的访问总可以取一个半宽 $N$，一个只读 $B_N$ 的字母事件 $\Gamma$，一个符号 $\epsilon=\pm1$ 及 $d^\theta\le\lambda\le1$，满足
$$
 \boxed{\begin{gathered}
                c L^{1/3}\le N\le C L,\\
       \lambda\le\epsilon g_{0,B_N}\le2\lambda\quad\text{在 }\Gamma,\\
    c L^{-1}(1+N)^{a\rho}(d/\lambda)^\rho
        \ \le\ \pi=\mu_{0,B_N}(\Gamma)
        \ \le\ (1+N)^{a\rho}(d/\lambda)^\rho .
 \end{gathered}}                                                     \tag{2}
$$
$\mu$ 下给出 $\Gamma$ 后标签的偏差至少为 $\lambda$，本身则是很稀有的读数。这里把 $\pi$ 用作概率而非圆周率。

取 $D_0(B_N)\ge(1+N)^a d/2$。由[盒宽限制 (8)](../analytic/anchor.md#归一质量只能落在哪里)，已有下界和 $N\le(2/d)^{1/a}$。令 $h=\lceil C_0 L\rceil$，$C_0$ 充分大。若 $N\ge h$，在[稀疏补读 (2)](../equator/sparse.md#结论)取至多 $O(L)$ 步，按 (1) 用 $D=C_1d\, h^a$，得
$$
       c N^{a\rho} d^\rho
             \le C (N/h)^3 d^\rho h^{a\rho}.
$$
因 $a\rho>3$ 即得所需上界。也可直接用[整块补读](../multiplication/block.md#对数半宽)。由[固定柱配准后的整盒上界 (7)、(9)](../analytic/anchor.md#归一质量只能落在哪里)，$|g|\le d^\theta$ 的 $\rho$ 阶质量为 $o(d^\rho)$。余下按正负及从 $d^\theta$ 起的二倍区间取最大项，至多 $C L$ 项。在该事件上用上下界和 $D_0(B_N)\le d(1+N)^a$ 即证 (2)。

若只要单侧有固定多项式的大盒上界，这个推导并未用到[真实稀有事件的乘积估计](transfer.md)。该项在把 (2) 的测试读到更细一级时才有用。
