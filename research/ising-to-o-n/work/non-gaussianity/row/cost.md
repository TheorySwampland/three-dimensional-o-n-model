# 把一批初访点的下降一起计入

**研究推导，待复核。** 用[先删外区](supply.md)的格点、单位、前缀和 $a_v,l_v$。本页把所需的旧点权换成高于一次幂的量，且不要求承担下降的旧点恰在首触该层的那一步。

## 任意一批位置的估计

令 $E$ 是该前缀上的一批不同初访点，满足
$$
               \#(E\cap(y+Q_d))\le M d^\beta
                \quad(y\in\mathbb Z^3,\ d\ge1),\qquad 0<\beta<3/2.
$$
可以每一层任取至多一个点，取 $\beta=1$ 和 $M=3$。记 $V$ 为已访点，$T_v$ 为整个前缀在 $v$ 的实际时间，$E^{+Ls}$ 是 $E$ 的 $Ls$ 邻域。假设 $l_x(s)\le c/2$ 对所有 $x\in E$ 成立，$c,L$ 如[初访估计 (1)](supply.md#一个初访点必须从哪些旧点得到下降)。则每个 $1<\theta<2-2\beta/3$ 都有
$$
       \boxed{\quad
           |E|\lesssim_{\beta,\theta} M
               \sum_{v\in V\cap E^{+Ls}}
                         T_v\, l_v((L+1)s)^\theta .
               \quad}                                               \tag{1}
$$
特别地，若所有计入的 $v$ 满足 $l_v((L+1)s)\le b a_v$，则
$$
       \sum_{v\in V\cap E^{+Ls}} T_v a_v^\theta
                       \gtrsim_{\beta,\theta} b^{-\theta}|E|/M.      \tag{2}
$$

取 $\eta>0$ 足够小，由[远端传递 (2)](../../large-charge/outerleg.md)有
$g_d\le C_\eta d^{-3/2+\eta}$。写 $w_v=l_v((L+1)s)\le1$。对每个 $x$，在初访估计中先去掉
$$
            w_v\le c_\eta d^{-3/2-2\eta},\qquad d=|v-x|\ge1
$$
的贡献。逐点 $T_v\le1$，故该部分总计至多为 $C_\eta c_\eta\sum_{d\ge1}d^{-1-\eta}$，可将常数取小使其被左端吸收。这里 $c_\eta$ 是可选的小数，与其它比较常数区分。其余各项的距离满足 $d\gtrsim_\eta w_v^{-1/(3/2+2\eta)}$。交换 $x,v$ 的求和并舍弃先后条件，由 $E$ 的体积上界，按二进距离有
$$
     \sum_{\substack{x\in E\\ |x-v|\gtrsim_\eta w_v^{-1/(3/2+2\eta)}}}
              g_{|x-v|}
        \lesssim_{\beta,\eta} M\, w_v^{(3/2-\eta-\beta)/(3/2+2\eta)} .
$$
这里 $w_v=0$ 时读零，且排除 $x=v$。再乘回 $T_v w_v$，取 $\eta$ 充分小，得 (1)。

## 多层的用量

取[窄带筛选 (4)](position.md#同时留出多个小带)及该页所选的路径。取 $s=\lfloor 2^{-j}R_n\rfloor$。在 $[-R_n/2,R_n/2]$ 中舍去 $j$ 档和相应放大档的加宽违例区间，按[两档配合](supply.md#与层号筛选的配合)可保留至少一半层号。每层选第一次到达的位置作 $E$。对所有充分大的 $j\le n$ 和任意固定 $\gamma<1$、$1<\theta<4/3$，有
$$
         \sum_{\substack{v\in V\\|v_1|\le 3R_n/4}}
                        T_v\,a_v^\theta
                    \gtrsim R_n\, 2^{\gamma\theta j}.                 \tag{3}
$$
选取的路径可以依赖 $\gamma>0$。内区点均在所选固定盒中，故 $a_v$ 一致有界。取 $j=n$ 给出
$$
                    2^{\gamma\theta n}\lesssim
                                   S_{R_n} m_{R_n}/R_n .
$$
$S_{R_n}$ 是定标后的首穿时间。本页的贡献在于 (1) 的任意空间子集、(2) 中同一次序的远端权，以及去掉最近的旧点后仍保留下降。仅在全程上用 (3)，在 $n=o(\log R_n)$ 时还达不到[已知的单独步数下界](../speed/crossing.md#结论)。
