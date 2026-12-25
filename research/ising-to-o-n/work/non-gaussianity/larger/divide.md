# 任意分量按大实场二分的一访判据

**研究推导，待复核。** 固定任一有限整数 $N\ge3$，有限零场球面图列上采用[高斯行的传递](line.md)的假设及记号。原窗 $F\ge0$ 方差为一、第四亏损趋零，速率表 $v\ge0$ 满足 $K(v)\le K$。下文不用球面振幅 FKG。将[终窗选择](../arrival/subset.md)的能量换成[大实场的二次型](high.md)，可以将所需的额外条件全部放到余图二荷方差上。

## 结论

记 $q$ 为实际平方半径表。若
$$
                       K_*(v)=\sup_{0\le q'\le q}K_{q'}(v)\le C,
                                                                     \tag{1}
$$
则每个 $\eta>0$ 有只依赖 $N,C,\eta$ 的正数 $c$，对每个事先给定的格点集 $D$，充分靠后的图上都可取 $S\subset D$ 及 $p=g\mathbf1_S$，其中 $g_i=v_i B_i(F,F)/P_i(F)$，使
$$
      \boxed{\qquad
        \|g\mathbf1_D-p\|_V\le\eta,\qquad
          v_i B_i(p,p)\ge c p_i P_i(g)\quad(\text{所有 }i).
          \qquad}                                                   \tag{2}
$$
特别在同一个终窗上对所有非负弱端均有一访下界 $B_{v\mathbf1_S}(w,p)\ge(c/2)V(w,p)$。这里只给[预留分母](../arrival/damped.md#在逐点下界中预留分母)的结论，未对弱端得出一访的概率下界。

更精确地，若仅假设初图 $K(v)$ 有界，而 (2) 的常数沿一列图趋零，则有进一步子列及逐图的 $0\le f\le g$、$0\le u\le v$，使
$$
 \boxed{\begin{gathered}
         B_u(f,f)\to0,\qquad
      \liminf_{t\to\infty}\liminf_n\frac1{t^2}
          \langle|\textstyle\sum_i u_i z_i^2|^2\rangle_{n,t}>0 .
 \end{gathered}}                                                    \tag{3}
$$
这里 $t$ 仍是 $tX_f$ 的实场强度，$z=(Y+\mathrm i Z)/\sqrt2$ 位于正交平面，$n$ 为图列下标。后一量也能用**极限律本身**的相应二阶矩，即便大值处有二阶矩损失。按普通桥在 $X$ 轴上的展开，正交平面二荷方差恰是按 $t$ 场抽取的若干条 $f,f$ 桥走完以后的余图二荷方差的平均。因此 (1) 排除 (3)。没有从初图 $K(v)\le K$ 单独推出 (1)。

## 一访趋零时二荷的方向不变

对 $0\le u\le v$ 置
$$
 D_1=\sum_i u_iX_iY_i,\qquad
 D_2=\sum_i u_i Y_iZ_i=\Im\Big(\sum_i u_i z_i^2\Big).
$$
考虑 $0\le f\le g$，假设 $B_u(f,f)\to0$。取 $D_1,D_2$ 及磁窗的联合弱极限，这里用到初图 $\langle D_j^2\rangle=K(u)/2\le K/2$。任意固定 $t>0$ 下，在 $tX_f$ 倾斜后的极限律中，$D_1,D_2$ 的分布相同。

事实上，把 $X,Y$ 转成 $X'=(X+Y)/\sqrt2,Y'=(X-Y)/\sqrt2$。对有界 Lipschitz 测试 $\psi$，把 $\langle\psi(D_1)e^{tX_f}\rangle$ 在新轴中展开。给每对磁端配一条实际普通桥，每条以不同实色区分时只须保留同色端对。按[共同染色](../traceaxis/color.md#一份公共的底层测度)的公式，将 $N$ 根轴各自作一块，先读指定配对的无色桥，再在余图上重抽自旋，第 $j$ 轴的实际平方振幅须加回所有该色桥的实际时间。该公式对多块也成立，逐次分成两块即可，或直接按独立半径分解消去全部中间配分。

所以 $D_1$ 在测试中等于余图的相应读数再加 $\sum_\gamma\epsilon_\gamma T^\gamma(u)$，其中 $\epsilon_\gamma$ 取 $1,-1$ 各半，来自每条同色桥的两端展开系数 $1/2$。对 $D_2$ 则只需在 $Y,Z$ 内转角，所有磁端在 $X$ 轴，因而无时间移位。余图旋转对称，裸配对测度相同。故两式之差至多为 $\psi$ 的 Lipschitz 常数乘
$$
    \frac{t^2}2\int T^\gamma(u)
                   \langle e^{tX_f}\rangle_{q-T^\gamma}\,d\mu_{ff}^q .
$$
这正是 $\langle \Re\sum_i u_i (X_i+\mathrm i Y_i)^2
                      \,e^{tX_f}\rangle/2$。用[同号二荷交错上界](../../large-charge/uniformtilt.md#有限图估计)除以场配分，至多为 $t^2 B_u(f,f)/2$。固定 $t$ 传到极限即可。

## 大实场下的混合项

令 $\tilde g_i=u_i B_i(F,F)/P_i(F)$。同时取 $f,\tilde g,F$ 的联合极限。由[传递 (2)](line.md#结论)和实色配对，
$$
       \tfrac t2 V_t(f,\tilde g)
                  \le t B_u^t(f,F)+o_t(1)
                   =\langle D_1 Y_F\rangle_t+o_t(1).
$$
等号中 $Y_i$ 接到 $Y_F$，$X_i$ 接到一枚同色磁源，余下的场腿在余图上，选伙伴正给 $t$。$V_t(f,\tilde g)=t^{-1}\langle X_{\tilde g}\rangle_t$ 由转角。含 $D_1$ 一次的乘积可直接取限，用初图二阶矩和磁场的任意固定指数矩即可。由[回归](../arrival/gaussian.md#结论)，在极限律中 $\mathbb E_t Y_F^2=1$。故用上一节，
$$
    \frac{t^2}{4}\left(\frac1t\mathbb E_t X_{\tilde g}\right)^2
                     \le\mathbb E_t D_1^2=\mathbb E_t D_2^2 .
$$
若 $A(f,\tilde g)>0$，由[大实场 (1)](high.md#结论)立即有 (3)，格点版右侧再用下半连续性。因此只要没有子列出现 (3)，就有
$$
                  B_u(f,f)\to0\quad\Longrightarrow\quad
                                A(f,\tilde g)=0 .                    \tag{4}
$$
这里未将 $A$ 换回初图 $V$。

## 二分过程中只需大实场的正交

反设 (2) 失败且没有 (3)。先取 $F,g$ 共同收敛，$g$ 有界磁范数见[映射估计](../arrival/subset.md#映射和一个小重叠估计)。按[有限图上的共同场强](high.md#在有限图上同时使用)，用 $F+g$ 作支配，先固定 $t_n$，记
$$
             H_n(k)=2t_n^{-2}\log\langle e^{t_n X_k}\rangle .
$$
在任一进一步联合收敛子列上 $H_n(k)\to A(k,k)$，$0\le k\le F+g$。每个 $H_n$ 连续，零窗值为零。

取使 (2) 失败的 $c_n\downarrow0$，如[逐点预留分母](../arrival/damped.md#在逐点下界中预留分母)，在 $D$ 中选满足后半式的最大子集 $S$，置 $J_0=D\setminus S$，对位置集 $J$ 写 $g_J=g\mathbf1_J$。有 $\|g_{J_0}\|_V>\eta$。由[映射估计 (3) 和 (4)](../arrival/subset.md#映射和一个小重叠估计)，每个 $J$ 均满足
$$
       \|g_J\|_V^{4/3}
               \le C'\sqrt{K(v\mathbf1_J)}\,V(F,g_J)^{1/3}.        \tag{5}
$$
故 $V(F,g_{J_0})$ 有正下界。取联合极限，大实场保持 $F$ 行，因而 $A(g_{J_0},g_{J_0})\ge A(F,g_{J_0})^2>0$。

对任一 $J\subset J_0$ 且 $H_n(g_J)\to e>0$，仍能选 $0\le h\le g_J$ 及 $r_n\uparrow1$，使
$$
       H_n(h)=H_n(g_J)/2,\quad
        B_{v\mathbf1_{J_2}}(h,h)\to0,\qquad
        J_2=\{i\in J:h_i\le r_n g_i\}.
$$
只须在所引预留分母的变分中将约束改为 $H_n(k)\ge H_n(g_J)/2$。若固定 $r<1$ 及固定 $\xi>0$ 时不能在等号边界上将一访降到 $\xi$ 以下，则在最小化
$$
       \sum_{i\in J} v_i(1+k_i/g_i)^{-\ell} B_i(k,k)
                                      +\delta V(k,g)
$$
时先取 $\ell$ 大、$\delta>0$ 小，代入 $g_J$ 的值严格小于 $\xi(1+r)^{-\ell}$，故约束未取等号。连续性已足以逐点向下变动，因而对最小点的支集 $I$ 有 $v_i B_i(g_I,g_I)\ge(\delta/\ell)g_i P_i(g)$，与 $S$ 最大矛盾。所有 $J_0$ 中的 $g_i$ 都正。于是对角选取即得所需 $h$。

令 $J_1=J\setminus J_2$，取包含这些子窗的联合极限。由 (4)，$A(h,g_{J_2})=0$。该型在非负窗间非负，故 $A(h\mathbf1_{J_2},h\mathbf1_{J_2})=0$，且 $\|h\mathbf1_{J_1}-g_{J_1}\|_V\to0$。因此
$$
    A(g_{J_1},g_{J_2})=0,\qquad
          A(g_{J_1},g_{J_1})=A(g_{J_2},g_{J_2})=e/2 .
$$
上面使用了大实场型的 Cauchy 及 $A(k,k)\le V(k,k)$ 对非负窗成立。

迭代任意固定次，分出 $m=2^d$ 份 $I$，各有 $A(g_I,g_I)=A(g_{J_0},g_{J_0})/m$。由二荷和磁二点非负，至少一份同时有 $K(v\mathbf1_I),V(F,g_I)\le C''/m$，可先逐图选择再取子列。由 (5) 得该份 $\|g_I\|_V^2\le C'''m^{-5/4}$，与前述 $A$ 的下界在固定充分大的 $m$ 时矛盾。这证明 (3) 是失败的必要条件。由于所有图上 $K_{q'}(u)\le K_{q'}(v)$，(1) 排除这一条件，得到 (2)。
