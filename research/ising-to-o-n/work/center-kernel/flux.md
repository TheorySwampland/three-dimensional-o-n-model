# 同一路径上向高端的逐层通量

## 一　两端和中间层读同一函数

取[能带截断](band.md)的记号，转移 $T$ 按首值归一，中心向量为 $\psi$。整数 $i\ge1$ 表示层距，置
$$
        F_i=i v_i=\tfrac12\log(a_i/d_i),\quad
        M_i=\max_{\pm}v_i(X_{\pm i}),\quad Z_0=v_0(X_0).
$$
令 $\tau_i\in\{+1,-1\}$ 选取使 $v_i(X_{\tau_i i})=M_i$ 的一侧，出现平局时任选。这里用的是整层函数 $F_i$，没有将中间层读数改为该层自己的能量。

**命题。** 存在同一路径上的非负随机量 $B,D_i$，满足
$$
 \boxed{\begin{aligned}
 F_i(X_{\tau_i i})-F_i(X_t)
      &\ge (i-|t|)\big(M_i-Z_0-B-D_i\big)
                     &&(-i<t<i,\ 1\le i\le L),\\
 \Pr(B>u)&\le C e^{-u/2},\qquad
            \Pr(D_i>u)\le 2/(e^u-1) &&(u>0).
 \end{aligned}}                                                     \tag{1}
$$
常数绝对，不需要面积与柱长的关系。特别地，固定 $0<\epsilon<1$。若取[联合截断](joint.md)的事件，用其中 $\eta=\epsilon/4$、$J=J_L\ge(\log L)^{K_\eta}$，可再去掉概率 $o(1)$ 的部分，使对**全部** $J\le i\le L$ 及 $-i<t<i$ 有
$$
      \boxed{\qquad
        F_i(X_{\tau_i i})-F_i(X_t)\ge (1-\epsilon)(i-|t|)\log i .
              \qquad}                                                \tag{2}
$$
对每个 $i$ 单独使用时，右边系数可换成 $2-\epsilon$。更准确地，仍可只去掉一份概率 $o(1)$ 的例外，使每个区间 $[m,2m]\cap[J,L]$ 中，至多 $o(m)$ 个 $i$ 不满足系数 $2-\epsilon$ 的加强式，其余 $i$ 仍对全部 $t$ 同时成立。对于普通自由立方体，在[三轴同时异常](cube.md)的假设下，三根轴同时满足上述约束的概率有正下极限。

## 二　一个共同的中心上界

令
$$
       w_s=\frac1s\log(\psi/d_s),\qquad W=\max_{1\le s\le L}w_s .
$$
由 $d_s=T^s\psi$ 及 Schur 界，$T^s\preceq M_{\exp(-s w_s)}$。我们证明
$$
                     T\preceq C M_{\exp(-W)} .                      \tag{3}
$$
这里 $M_f$ 表示乘以 $f$，与层能量的最大值 $M_i$ 区分。与[联合保留区域的谱界](band.md#四联合保留区域只付固定的谱代价)相比，(3) 允许同一测试向量上的各份支撑使用不同高度。

按最先达到 $W$ 的指标分割层空间。指标 $s=1$ 的部分已满足 (3)，其余部分再按 $n\le W<n+1$，$n\in\mathbb Z$ 分开。把测试向量 $f$ 在剩余第 $n$ 组的限制记为 $f_n$，细分指标为 $f_{n,s}$。令 $\Pi_k$ 为 $-\log T$ 对 $[k,k+1)$ 的谱投影。若 $k\le n-2$，则
$$
     \|\Pi_k f_{n,s}\|\le e^{-s(n-k-1)/2}\|f_{n,s}\|,\qquad
     \|\Pi_k f_n\|\le C e^{-(n-k)}\|f_n\|.
$$
第一式对照 $\langle f_{n,s},T^s f_{n,s}\rangle$ 的谱下界和 Schur 上界即可。第二式用 $s\ge2$ 对指标求和再用 Cauchy。对 $k\ge n-1$ 用投影收缩。合并即得
$$
      \|T^{1/2}\Pi_k f_n\|
               \le C e^{-|n-k|/2}e^{-n/2}\|f_n\|.
$$
对 $n$ 求和并取 $k$ 上的二阶范数，可和卷积核给上界 $C'(\sum_n e^{-n}\|f_n\|^2)^{1/2}$。用 $n>W-1$ 再把 $s=1$ 部分按三角不等式加回，即为 (3)。

令 $\alpha$ 为 $p_0=\psi^2$ 的一步自耦合配平密度，故 $\alpha=e^{v_0/2}\psi$。转移的正半定性及 $\langle\alpha,T\alpha\rangle=1$ 给
$$
 \begin{aligned}
    p_0(e^{(W-v_0)/2})^2
     &=\langle e^{W/2}\psi,T\alpha\rangle^2\\
     &\le\langle e^{W/2}\psi,T e^{W/2}\psi\rangle\le C .
 \end{aligned}
$$
取 $B=(W(X_0)-Z_0)_+$ 即得 (1) 的第一项尾估计。相同证明也可将 $W$ 换成全部 $w_s$ 及全部 $v_i$ 的最大值，因为每个 $v_i$ 有 $T^{2i}\preceq M_{\exp(-2i v_i)}$，每个幂次所含的指标至多翻倍。

## 三　同一函数的指数矩

先在正侧取 $0\le t<i$，置 $s=i-t$。任取 $f,g\in L^2(p_i)$，有
$$
 \boxed{\quad
 \left|\mathbb E\!\left[
       f(X_t)g(X_i)
       e^{F_i(X_t)-t v_i(X_i)-s w_s(X_0)}\right]\right|
                 \le \|f\|_{L^2(p_i)}\|g\|_{L^2(p_i)} .
 \quad}                                                             \tag{4}
$$
注意右端两个范数都用 $p_i$。事实上，给定 $X_t$ 后，$e^{-s w_s(X_0)}$ 的条件均值为 $d_i(X_t)/d_t(X_t)$，且再给出 $X_i$ 不改变它。这由[实层的条件期望](../center-time/reverse.md#同一对路径的两个相对熵)直接得到，$t=0$ 时亦然。代入真实两层联合密度 $d_t(x)T^s(x,y)a_i(y)$，左端恰为
$$
          \big|\langle \sqrt{p_i}\, f,\,
                    T^s(e^{s v_i}\sqrt{p_i}\,g)\rangle\big| .
$$
用[端面收缩](ladder.md#一反向落差的指数矩) $\|T^s M_{e^{s v_i}}\|\le1$ 即得。负侧按镜像相同。

置
$$
 D_i=\max_{\pm,\,0\le t<i}
   \frac{\big(F_i(X_{\pm t})-t v_i(X_{\pm i})-(i-t)w_{i-t}(X_0)\big)_+}
        {i-t}.
$$
在 (4) 取 $f=g=1$ 并对 $s=1,\ldots,i$ 及两侧求和，即有
$\Pr(D_i>u)\le 2\sum_{s\ge1}e^{-su}$。代入 $v_i(X_{\pm i})\le M_i$ 和 $w_s(X_0)\le Z_0+B$ 得 (1)。尽管每个 $i$ 只选较高一侧的端点，另一侧的全部内层也已由相应的同侧估计覆盖。

## 四　同时取尺度

以概率 $1-o(1)$ 同时有
$$
      B\le(\epsilon/4)\log J,\qquad
          D_i\le(1+\epsilon/4)\log i\quad(J\le i\le L).
$$
确实对单个 $B$ 使用 (1)，其余对 $i$ 求可和级数的尾和即可。联合截断的原事件上 $M_i-Z_0\ge(2-\epsilon/4)\log i$，所以有 (2)。若 $D_i\le(\epsilon/4)\log i$，就有系数 $2-\epsilon$ 的加强式。在二进区间 $[2^b,2^{b+1})$ 内，超过此较低阈值的个数期望至多 $C_\epsilon 2^{b(1-\epsilon/4)}$。用 Markov 不等式，除去总概率 $O_\epsilon(J^{-\epsilon/8})$ 的部分，每个与 $[J,L]$ 相交的二进区间内例外都至多 $2^{b(1-\epsilon/8)}$。任意 $[m,2m]$ 由至多两段二进区间覆盖，得到第一节所述计数。在立方体中只需对三轴各去掉这些小概率，直接应用[三轴条件 (1)](cube.md#一结论)。

在真实单位球面上，[单点 Lipschitz 界](envelope.md#一同一读数的通量)还给出以下稳定性。在第 $i$ 个比较中，任意改动两张被读层上共 $k$ 个自旋，左端至少保留原下界减 $2\beta k$。这里可以沿用原先选定的高侧，也可按改动后两端的较高者重新选择。特别 $i\ge cL$、$|t|\le (1-\delta)i$ 时，任意改动 $o(\log L)$ 条完整横行仍保留同阶下界。对紧邻高端的最后一步，只允许 $o(\log i)$ 个点的任意改动。各步使用的 $F_i$ 不同，不能直接将最后一步的下界当成同一函数沿整条路径的逐步增加。
