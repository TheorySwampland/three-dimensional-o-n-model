# 将终窗与计时位置同时限制在同一个集合

**研究推导，待复核。** $N=3,4$，任意有限零场铁磁球面图。沿用[物理图上的损失](physical.md)和[一访更新的终窗](../arrival/subset.md)两页的记号。这里要原窗趋近高斯，所得终窗是一次更新后的限制。

## 结论

给定 $\eta>0,\ K<\infty$，存在 $c,\epsilon>0$ 只依赖 $N,\eta,K$。若
$$
 F,v\ge0,\quad \|F\|=1,\quad K(v)\le K,\qquad
       1-\tfrac13\langle X_F^4\rangle\le\epsilon,\qquad X_i=\sqrt2\Re z_i,
$$
置 $g=T_v F$，即 $g_i=v_i B_i(F,F)/V(i,F)$，分母为零则取零。可以在初图选定 $S$，令 $p=g\mathbf1_S,\ v_S=v\mathbf1_S$，使
$$
   \boxed{\qquad
        \|g-p\|\le\eta,\qquad
        \mu_{w,p}\{T(v_S)\ge c\}\ge cV(w,p)\quad(w\ge0).
   \qquad}                                                         \tag{1}
$$
此处 $T(v_S)$ 是普通桥的实际时间按 $v_S$ 求和。若 $B_v(F,F)\ge b>0$，则 $V(F,p)\ge b-\eta$。与[任意弱端的一阶矩](../arrival/subset.md#结论)相比，(1) 给出概率下界。

## 按集合增加的损失

对任意集合 $A$，写 $g_A=g\mathbf1_A,\ v_A=v\mathbf1_A$。定义
$$
    L_t^A=V-V_t^A ,
$$
后项是加物理势 $-t\sum_{i\in A} v_i |z_i|^2$ 的平面二点。由两块振幅 FKG，$L_t^A$ 逐项非负且随 $A$ 增长。由二荷非负，$K(v_A)\le K$。故对 $0\le f,h\le g$ 及 $0<t\le t_*$，
$$
       L_t^A(f,h)=t(1-2/N)B_{v_A}(f,h)+O_{N,K}(t^2).               \tag{2}
$$
在[物理势下的损失](physical.md#物理势下的损失)的 Taylor 估计中用 $\|g\|\le C_K$ 和混合磁矩界，$t_*>0$ 可统一。

只须找固定 $t,\delta>0$ 与小亏损门槛，使能选 $S$ 满足
$$
           \|g-g_S\|\le\eta,\qquad
           L_t^S(i,g_S)\ge\delta V(i,g)\quad(i\in S).              \tag{3}
$$
确实右边可减小到 $\delta V(i,g_S)$，然后直接使用[同一行列式及截断](physical.md#任意弱端都要损失)，用 $v_S$ 代 $v$。这里没有要求 $t$ 随图而变。

## 若不成立就逐个删点

反设可取图列使原窗亏损趋零，对 $t=t_n\downarrow0,\ \delta=\delta_n>0,\ \delta/t\to0$，(3) 失败。取满足 (3) 后半式的最大集 $S$。由 $L_t^S$ 的单调性可取并。余集 $J_0$ 满足 $\|g_{J_0}\|>\eta$，取子列使其平方趋于 $e_0>0$。

任取一列 $J\subset J_0$ 使 $\|g_J\|^2\to e>0$。从 $J$ 出发，逐点删至空集。每次在当前集合 $I$ 内选一个
$$
                        L_t^I(i,g_I)<\delta V(i,g)
$$
的位置 $i$ 删去。只要 $I$ 非空就存在，否则它可并入 $S$。

每个被删单点 $i$ 都有 $L_t^{\{i\}}(g_{\{i\}},g_{\{i\}})\le\delta V(g_{\{i\}},g)\le C_K\delta$。由 (2)，$B_{v_{\{i\}}}(g_{\{i\}},g_{\{i\}})\to0$ 一致。用[混合一访 (1)](../arrival/regress.md#结论)及[一访映射 (3)](../arrival/subset.md#映射和一个小重叠估计)，
$$
               \|g_{\{i\}}\|^2\le2B_{v_{\{i\}}}(F,g_{\{i\}})\to0.
$$
可沿逐图最大的一点应用，故每次能量 $\|g_I\|^2$ 的下降至多 $2\|g\|\max_{i\in J}\|g_{\{i\}}\|=o(1)$。

停在剩余集合 $A$ 第一次满足 $\|g_A\|^2\le\|g_J\|^2/2$ 时，记已删部分 $D=J\setminus A$。有 $\|g_A\|^2\to e/2$。对每个 $i\in D$，当初删去它时 $I$ 含 $A$，所以
$$
             L_t^A(i,g_A)<\delta V(i,g).
$$
乘 $g_i$ 在 $D$ 上求和，得 $L_t^A(g_D,g_A)\le C_K\delta$。因此
$$
                         B_{v_A}(g_D,g_A)\to0 .                     \tag{4}
$$

## 已删与未删的重叠

若有子列使 $V(g_D,g_A)$ 有固定正下界，可取小的固定 $r>0$，使
$$
           H=\{i\in A:V(i,g_D)\ge r V(i,g_A)\}
$$
仍有 $V(g_D,g_H)$ 的正下界，因为补集至多损失 $r\|g_A\|^2$。对每个 $i\in H$，用[一访型在核上的符号](../traceaxis/active.md#一访的矩阵)，
$$
           2B_i(g_D,g_A)\ge r B_i(g_A,g_A) .
$$
在 $V(i,g_A)=0$ 处右边为零，其余处在核上取 $g_D-g_A V(i,g_D)/V(i,g_A)$ 即得。因此由 (4) 有 $B_{v_H}(g_A,g_A)\to0$。再次使用混合一访和一访映射，
$$
       \|g_H\|^2\le V(g_H,g_A)\le2 B_{v_H}(F,g_A)\to0,
$$
与 $V(g_D,g_H)$ 有正下界矛盾。故 $V(g_D,g_A)\to0$，也就有 $\|g_D\|^2\to e/2$。

如此对任意固定深度都可反复二分，得到 $m=2^d$ 份，每份能量趋于 $e_0/m$。由[小重叠估计及不能无限平分](../arrival/subset.md#不能无限平分)，取足够大的固定 $m$ 即矛盾。这证明 (3) 和 (1)。
