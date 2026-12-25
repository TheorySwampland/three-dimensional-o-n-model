# 在平面角图上将任意弱端的一访换成概率

**研究推导，待复核。** 在[终窗的选择](subset.md)中令 $N=2$。这包括任意球面图给定两根实轴的平方振幅表以后的条件角图，假设均须在这张角图本身验证。不要求原磁窗定长或一访映射有一致的空间高度。与[近定长时的试验](../slow/loss.md)相比，以下只保证选出的同一个终窗可用。

## 结论

沿用该页的 $F,v,g=T_vF$，$\|F\|=1,\ K(v)\le K$。给定任一 $\eta>0$，有只依赖 $K,\eta$ 的 $c>0,\epsilon>0$，使 $1-\langle X_F^4\rangle/3\le\epsilon$ 时，可以在初图选定 $S$，对 $p=g\mathbf1_S$ 有
$$
    \boxed{\qquad
       \|g-p\|\le\eta,\qquad
         \mu_{w,p}\{T^\gamma(v\mathbf1_S)\ge c\}
                        \ge c V(w,p)\quad\text{对所有 }w\ge0 .
    \qquad}                                                        \tag{1}
$$
因此每次只要 $B_v(F,F)\ge b>0$，取 $\eta=b/2$ 就有 $V(p,F)\ge b/2$。选择 $S$ 不用知道最后的 $w$ 或它同 $p$ 的重叠会有多小。沿 $v$ 加任意倍数 $t$ 的势时，质量损失至少为 $c(1-e^{-ct})V(w,p)$。

## 在逐点下界中预留分母

先固定一列图，原窗亏损趋零。对任意给定的格点集 $D$，能在 $D$ 内选 $S$，使
$$
   \|g\mathbf1_D-p\|\le\eta/2,\qquad
        v_i B_i(p,p)\ge a\,p_i P_i(g)\quad(\text{所有 }i),          \tag{2}
$$
其中 $p=g\mathbf1_S$，$a>0$ 只依赖 $K,\eta$，图充分靠后。该步 $N=2,3,4$ 均有效。

在[不能平分的证明](subset.md#一旦失败就能平分磁能量)中，取 $D$ 内满足 (2) 后半式的最大子集 $S$。可取并，因为 $B_i$ 在非负窗上序保持。反设任取 $a_n\downarrow0$ 的适当图列上，$J_0=D\setminus S$ 仍有 $\|g\mathbf1_{J_0}\|>\eta/2$。该页变分泛函的末项换成 $\delta V(f,g)$，在 $u$ 处仍至多 $C_K\delta$，单点导数变成 $\delta P_i(g)$。故同一证明中若 (6) 失败，最小点 $f$ 在其非空支集 $A$ 上有 $v_iB_i(f,f)\ge(\delta/\ell)g_iP_i(g)$，这里以 $\ell$ 记该页的幂。将 $f$ 增到 $g\mathbf1_A$ 后不等式仍成立，与 $S$ 最大矛盾。取得 (6) 后，余下二分及小重叠估计完全不变。这样 $a$ 和所需亏损门槛可在选 $D$ 之前固定。

## 删圈误差按行结算

记 $q_t$ 为[普通删圈过程](../traceaxis/active.md#时间衰减)在全表 $v$ 下的状态，在 $q_t$ 读的量加上标 $t$。初图记零或不记上标。由角度 Ginibre，任意固定的非负窗 $f,h$ 给出的 $B_i^t(f,h)$ 和 $V^t(f,h)$ 均逐份不增。置
$$
      d_i(t)=v_i\mathbb E[B_i(g,g)-B_i^t(g,g)] .
$$
则对 $0<t\le1$，
$$
              \sum_i d_i(t)=
          \int x(1-e^{-tx})\,d\mu_{g,g}(\gamma)\le C_K t^{1/3},
           \qquad x=T^\gamma(v).
$$
确实 $\|g\|\le C_K$，一次矩有界，[时间截断 (4)](../replica/orthogonal.md#混合桥的时间不会丢到大值)由 $K(v)$ 给 $\int(x-L)_+\le C_K L^{-1/2}$。取 $L=t^{-2/3}$，在 $x\le 2L$ 及补集分别估计。

先按 (2) 选 $a$，再固定充分小的 $t_0\in(0,1)$。在初图取
$$
             D=\{i:d_i(t_0)\le (a/8)g_i P_i(g)\}.
$$
则 $\|g\mathbf1_{D^c}\|^2\le V(g\mathbf1_{D^c},g)\le 8 C_K t_0^{1/3}/a\le\eta^2/4$。对该 $D$ 取 (2) 的 $S$ 和 $p$。以后只按 $v'=v\mathbf1_S$ 删圈，以上标 $[t]$ 记所得的图。对 $0\le t\le t_0$，有
$$
     v_i\mathbb E\big[B_i(p,p)-B_i^{[t]}(p,p)\big]\le d_i(t_0) .
$$
直接对 $p,p$ 的普通桥积分 $v_i T_i^\gamma(1-e^{-tT^\gamma(v')})$，将两端增到 $g$、$tv'$ 增到 $t_0 v$ 即可。整个差逐份非负。因此每个 $p_i>0$ 的位置，除概率至多 $1/4$ 外，
$$
        v_i B_i^{[t]}(p,p)\ge(a/2)p_i P_i(g)
                              \ge(a/2)p_i P_i^{[t]}(p).
$$
所需的例外概率是逐个位置的，完全不必对格点数求并。

固定 $w\ge0$。在该位置的好事件上用[一访的核上符号](subset.md#映射和一个小重叠估计)，坏事件用 $0\le V^{[t]}(w,i)\le V(w,i)$，得
$$
       2v_i\mathbb E B_i^{[t]}(w,p)\ge
            (a/2)p_i\big(\mathbb E V^{[t]}(w,i)-V(w,i)/4\big).
$$
所以对 $A(t)=\int e^{-t T^\gamma(v')}\,d\mu_{w,p}$ 有
$$
        -A'(t)\ge(a/4)(A(t)-A(0)/4),\qquad 0\le t\le t_0.
$$
若 $A(t_0)\ge A(0)/2$，则 $A(0)-A(t_0)\ge (a t_0/16)A(0)$。否则已有一半损失。用 $1-e^{-t_0 x}\le\lambda+\mathbf1_{\{x\ge\lambda\}}$，取 $\lambda=\frac12\min(1/2,a t_0/16)$ 即得 (1)。

## 适用范围

删圈后普通弱行的逐份上界在这里用来支付坏事件的质量。零场球面删圈的**期望**恒等式在所有 $N$ 上成立。只用它会漏掉一种情况，某一行的坏事件很稀少，但那份余图上的弱行增大，把质量全部集中到该事件中。尚未以同样理由将 (1) 用在一般 $N$ 维物理图。
