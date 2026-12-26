# 一次读去一批键的移荷比较

研究推导，待复核。取[任意历史](history.md)中的有向物理 Taylor 流。以下在**读前**给定一切历史，当前余图为 $J$，余荷为 $q$，$A$ 是一批待测键。读出全部 $A$ 上的有向重数，去掉这些边得连通图 $H$、余荷 $q'$。以 $F$ 为未归一荷配分，记
$$
       K_{uv}=\frac{F_J(q+u-v)}{F_J(q)},\qquad
       T_{uv}=\frac{F_H(q'+u-v)}{F_H(q')}.
$$
写 $B$ 为 $A$ 的全部端点，$N_e$ 为这次读到的该键上两向总数。以下假定对 $e=ij\in A$ 有 $J_e\le b,\ \max(K_{ij},K_{ji})\le M$，其中 $M\ge 1$。置
$$
                  c_e=N_e+bM+2,\qquad C_A=1+2\sum_{e\in A} c_e.
$$

## 只交换一条开迹

对任意 $x,y$ 逐读数有
$$
 \boxed{\begin{aligned}
    (T_{xy}-K_{xy})_+
       &\le C_A\max_{v\in B} K_{xv}\max_{u\in B}T_{uy},\\
    (K_{xy}-T_{xy})_+
       &\le C_A\max_{v\in B} K_{vy}\max_{u\in B}T_{xu}.
 \end{aligned}}                                                     \tag{1}
$$
也可把 $K,T$ 全部转置并交换 $x,y$。比较中只付本次所读总次数的一次幂。如果 $A$ 为空，右侧取零。

在同一张图 $H$ 两个背景 $r,s$ 下，写 $U_{ab}(r)=F_H(r+a-b)/F_H(r)$。由[两张带荷表之间交换一条开迹](../../../ising-to-o-n/work/large-charge/isolation.md#三种基本估计)，
$$
       U_{xy}(r)\le U_{xy}(s)+
               \sum_v (s_v-r_v)_+ U_{xv}(s)U_{vy}(r).               \tag{2}
$$
确实原两表为 $r+x-y,s$，在差方向把 $r-s$ 约去同址反号端，再加上两枚有标签的 $x,y$。从 $x$ 沿配对开迹交换到 $y$ 给第一项，至其余负端 $v$ 给第二项。转向时保留原无序配对和全部标签，注意新图上标签没必要约掉。丢弃每次交换后规定这两标签必须相接的限制只使各项增大。例如 $x$ 与一枚负端同址时，右侧该负端直接贡献左边整个值。

给定实际读数，令 $r=q'$，另从同一读前条件律独立抽取一份读数生成 $s$。有 $|r_v-s_v|\le\sum_{e\ni v}(N_e+\widetilde N_e)$，波浪号取第二份。对 $s$ 平均时，$U_{xv}(s)$ 的平均正是 $K_{xv}$，由[移荷鞅](history.md#两侧都可用的条件矩)。带 $\widetilde N_e$ 的平均是 $K_{xv}$ 乘把原余荷换成 $q+x-v$ 后在 $J$ 图上该键重数的平均。这个平均至多是原值加二，因为[任意背景中移动一枚偶极 (1)](../xy/coin.md#只在两个点不配对)改变一条真键每个方向的重数均值至多一。原均值为 $J_e(K_{ij}+K_{ji})/2\le b M$。代入 (2)，并用交换 $r,s$ 的同一论证，得到稍强于 (1) 的逐读数式
$$
   \begin{aligned}
      (T_{xy}-K_{xy})_+
         &\le\sum_{e\in A} c_e\sum_{v\in e} K_{xv}T_{vy},\\
      (K_{xy}-T_{xy})_+
         &\le\sum_{e\in A} c_e\sum_{v\in e} T_{xv}K_{vy}.
   \end{aligned}                                                    \tag{3}
$$
把两背景和全部箭头反向得到上文所说的转置版本。

所以对读前取条件一阶矩，无须为整批的直径付费，
$$
 \boxed{\quad
    \mathbb E_-|T_{xy}-K_{xy}|
        \le4 (bM+2)\sum_{e\in A}\sum_{v\in e}K_{xv}K_{vy}.
       \quad}                                                       \tag{4}
$$
这里 $N_e T_{vy}$ 再用一次上述单键费用即可。对 $T_{xy}$ 的读中过程，(4) 右侧除以任意正门槛就控制最大偏差超过门槛的条件概率，因绝对偏差是次鞅。

## 在整批的直径上付费

令
$$
        D_B=\max_{u,v\in B}[-\log G_H(u,v)],\qquad
                   A_*=1+|A|.
$$
对任意整数 $d\ge2$，有
$$
      \|T_{xy}-K_{xy}\|_{d\mid-}
       \le C_{b,d}(1+M)^2 A_*^2 e^{2d D_B}
                           \max_{u\in B}K_{xu}\max_{u\in B}K_{uy}.
                                                                    \tag{5}
$$
确实在 (3) 第一式中，令 $T_{vy}$ 以同式的转置上界，得
$$
     (T_{xy}-K_{xy})_+
         \le\sum_e c_e\sum_{v\in e} K_{xv}
                  \left[K_{vy}+\sum_f c_f\sum_{u\in f}T_{vu}K_{uy}\right].
$$
对 $T_{vu}$ 用[条件矩 (1)](history.md#两侧都可用的条件矩)，以 $K_{vu}$ 作初值，$2d$ 阶范数至多 $e^{(2d-1)D_B}K_{vu}$，再用 $K_{vu}K_{uy}\le K_{vy}$。由 (3) 第二式同法处理另一侧。各边的读前总次数有参数 $bM$ 的 Poisson 下降阶乘上界，理由见[单步条件尾](weight.md#一次读数的矩随阶数只作幂次增长)，故 $\|c_e c_f\|_{2d\mid-}\le C_{b,d}(1+M)^2$。对每一项用 Hölder 后求和即得 (5)。

在[实心盒强侧移动](history.md#短距离移动端点)的几何中，如果 $B$ 在同一强侧，直径至多 $l$ 且距外边界足够远，则 $e^{2dD_B}\le C_d(2+l)^{C d}$。跨过有界厚度的弱区且各边强度有固定正下界时也一样，可先用有界长路进入强侧。这里只在高阶矩时付直径费用。一阶矩允许在任意位置按键数直接求和，但多批叠加时还缺平方和型的无损控制。
