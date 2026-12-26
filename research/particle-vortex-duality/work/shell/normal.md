# 一荷和二荷的球面插入有相同的最优型常数和算子常数

**条件定理，研究推导待复核。** 沿[二荷球面二次型](potential.md)取 $q=1,2$，$l=L_q<3/2$，$\gamma=l/3$，$C_q^*$ 为该文 (1) 的常数，$M_q=\mathfrak m_q$。$P_E=\mathbf1_{[0,E]}(D)$，$\mathcal E(v)=\|D^{1/2}v\|^2$。则
$$
 \boxed{\quad
   \|P_E M_q P_E\|\ \sim\
   \sup_{\substack{\|v\|=\|w\|=1\\\mathcal E(v),\mathcal E(w)\le E}}
                  |M_q(w,v)|
        \ \sim\ C_q^* E^\gamma .\quad}                              \tag{1}
$$
硬截能的下界可在[稀薄谱带](band.md)内取得。特别对任意固定 $q=1,2$，
$$
      f_{j,q}\le(C_q^*+o(1))L_j^{L_q/3}
                  =(C_q^* l_*^{L_q/3}+o(1))j^{L_q/2},               \tag{2}
$$
$l_*=\lim_j L_j/j^{3/2}$。这删去了由数值半径直接换范数时的因子二。一荷还有[等时磁迹取模](modulus.md)的另一证明。二荷没有使用普通二阶磁迹。式 (1) 不保证高荷基态达到最优上界。

## 能量壳上渐近正规

引入[频差滤波](commutator.md)，记 $A_N^\chi=A_{q,N}^\chi(1)$。取光滑实偶函数 $\chi_\epsilon$，在 $[-\epsilon/2,\epsilon/2]$ 为一，支在 $[-\epsilon,\epsilon]$，置
$$
                          B=N^{-\gamma} A_N^{\chi_\epsilon}.
$$
$\epsilon>0$ 暂固定。对每个固定 $a>0$，
$$
 \begin{aligned}
     \|P_{aN}[B^*,B]P_{aN}\|&=o(1),\\
     \|P_{aN}(B-N^{-\gamma}M_q)P_{aN}\|&=o(1),\\
     \|B P_{aN}\|+\|B^* P_{aN}\|&=O_{a,\epsilon}(1).
 \end{aligned}                                                      \tag{3}
$$
第一式用[交换子 (1)](commutator.md)，费用 $O(N^{2l-2-2\gamma})$ 趋零恰因 $l<3/2$。第二式在频差上用另一个紧支光滑函数，在 $[-a,a]$ 等于 $1-\chi_\epsilon$，并在原点附近为零。由[单侧降能 (2)](commutator.md)，付 $O(N^{l-1-\gamma})$。第三式用第二式在 $a+\epsilon$ 上和[能带内的粗界 (2)](potential.md)。$B,B^*$ 各自改变能量至多 $\epsilon N$，故固定长度词的中间态都在固定倍带内。

固定正整数 $n$ 及单位 $v=P_Nv$。由 (3)，
$$
         \|B^n v\|^2=(v,(B^*B)^n v)+o(1)
                         \ge \|Bv\|^{2n}+o(1).                     \tag{4}
$$
先在包含所有中间态的稍大能带作交换。每次交换的前后因子有统一范数，误差对 $v$ 一致，末步在更大的有限截能上用正算子 Jensen。令 $T=P_{(1+n\epsilon)N}B P_{(1+n\epsilon)N}$，则 $B^n v=T^n v$。由 (3) 及[数值半径上界](potential.md#最优幂次与荷段)，
$$
                  w(T)\le C_q^*(1+n\epsilon)^\gamma+o(1).
$$
对任意 $z$ 满足 $|z|>w(T)$，有
$\|(z-T)^{-1}\|\le(|z|-w(T))^{-1}$，直接在单位向量上先取内积即可。沿半径 $(1+1/n)w(T)$ 的圆用 Cauchy 积分，得
$\|T^n\|\le n(1+1/n)^{n+1}w(T)^n$。零数值半径时结论平凡。代入 (4)，先送 $N\to\infty$，再送 $\epsilon\downarrow0$ 和 $n\to\infty$。按 (3) 第二式即得
$$
                         \limsup_N N^{-\gamma}\|P_N M_q P_N\|
                                       \le C_q^*.                  \tag{5}
$$
下界由[窄带数值半径 (1)](band.md)。这个论证还给任意相对宽度趋零而达到该数值半径的窄带中，范数具有相同的常数。没有对硬截断后的交换子作小量假设。

## 任意两端的平均能量约束

给出从 (5) 到 (1) 的步骤，处理高能尾及不同能量层的交叉项。置
$$
             W_N=(1+D/N)^{-1/2},\qquad
                b_\gamma=\sup_{x\ge0}\frac{x^\gamma}{1+x}
                            =\gamma^\gamma(1-\gamma)^{1-\gamma}.
$$
则
$$
             \limsup_N N^{-\gamma}\|W_N M_q W_N\|
                                        \le C_q^* b_\gamma .        \tag{6}
$$
先把能量截在 $KN$，其中 $K$ 为任意固定的大数。高端落在 $[2^jKN,2^{j+1}KN]$ 的块，另端能量不超过 $2^{j+1}KN$，按 (5) 只用高端的 $W_N$ 即得 $C(2^jK)^{\gamma-1/2}$ 的归一费用。分块时可取同层方块与一端严格低于此层的两个矩形。此尾随 $K$ 增大趋零，因为 $\gamma<1/2$。

保留的有限带内可按 (3) 第二式把归一型换成 $B$。取 $0<\epsilon<\delta/10$，在能量轴按 $\delta N$ 等分，切口共同均匀平移一个格宽。每块删去距切口至多 $\epsilon N$ 的部分。对给定两端单位向量，存在一种平移使两端删去部分的平方范数之和至多 $4\epsilon/\delta$。按 (3) 第二式和粗压缩界，删去前后矩阵元的上极限误差至多 $C_K\sqrt{\epsilon/\delta}$，$C_K$ 与 $\epsilon$ 无关。余下异块无交叉项。每块能量位于 $[x N,(x+\delta)N]$，端块可以缩短，故矩阵元范数的上界由 (5) 给出为
$$
                  (C_q^*+o(1))\,\frac{(x+\delta)^\gamma}{1+x}.
$$
对首个碰到零的块可取 $x=0$。这里 $x$ 任意而 $\delta$ 已固定，(5) 可在所有 $\delta N$ 以上一致使用。按两端的分块范数作 Cauchy，先送 $N$、$\epsilon$、$\delta$，最后送 $K$，证得 (6)。

若 $\mathcal E(v),\mathcal E(w)\le E$，两端均为单位向量，则分别有 $\|W_N^{-1}v\|,\|W_N^{-1}w\|\le(1+E/N)^{1/2}$。令 $N=E(1-\gamma)/\gamma$，(6) 恰给 (1) 的上界。下界已有 (5) 的反向。取两端为最低整数荷即得 (2)。
