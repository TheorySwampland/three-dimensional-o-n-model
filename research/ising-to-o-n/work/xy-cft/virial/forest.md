# 多座四荷与连接标记的点态估计

**研究推导，待复核。** 沿用[两侧同号裂腿](envelope.md)的模型、$Y_R=R^{o(1)}$ 及记号。以下点数固定，距离上界 $R^A$，隐常数允许依赖 $A$ 及点数。取 $m$ 个不同中心 $x_j$，$k=2m-2$ 个标记 $u_i$，四个末端 $z_l$，$0\le\epsilon\le1/4$。先设 $t_i\le R^{1+\epsilon}$，又设
$$
 \begin{gathered}
       r(x_j,z_l)\ge c R^{1-\epsilon},\qquad
       t_i=\min_j r(x_j,u_i),\\
       r(u_i,u_h)\ge c\max(d_i,d_h)\ (i\ne h),\qquad
       t_i,\ r(u_i,z_l)\ge c d_i,\qquad \min_i d_i\to\infty .
 \end{gathered}
$$
$d_i$ 为给定半径。令 $T$ 为 $m$ 个中心上的任意生成树，边长记作 $r_e$。则存在 $\xi>0$ 使
$$
 \boxed{\quad
     C\left(4\sum_j x_j-2\sum_i u_i-\sum_l z_l\right)
       \preceq \frac{R^{C_m\epsilon}a_R^4}{L_R^3}\,
             \frac{\prod_{e\in T}L_{r_e}}
                  {\prod_{i=1}^k (t_i^3\sqrt{L_{d_i}}\, d_i^\xi)} .
     \quad}                                                         \tag{1}
$$
这里 $L_r=\max_{2^j\le r}(2^j)^{3/2}a_{2^j}$。最有用的是取最小生成树。$m=1$ 时空积为一。若允许 $\max_i t_i\le R^{1+\epsilon}$ 以外的尺度，下面给出 $R^{C_m\epsilon}$ 需再乘的因子。

## 一枚标记的辅助偶极

取[历史比 (1)](envelope.md#两侧同号裂腿的历史比及稀疏偶极)的 $\delta$，可设 $0<\delta<1/2$。在该文[允许的共同背景](envelope.md#允许的共同背景)中稍放长偶极，$s_i$ 改取在 $d_i^{1+\delta/2}/L_{d_i}$ 之前达到相应 $L$ 的纪录点。此时
$$
    s_i/d_i\lesssim d_i^{-\delta/2},\qquad
    L_{s_i}\gtrsim \sqrt{L_{d_i}}\,d_i^{\delta/4},\qquad
    W_i\gtrsim d_i^{-3/2-\delta/2}L_{d_i}^2 .                        \tag{2}
$$
该文 (7) 仍成立。两腿距离可比到对数损失时，$T^{-\delta}$ 支付新添的 $d_i^{\delta/2}$。一长一短时，短腿与 $W_i$ 的比至多 $C d_i^{\delta/2}/L_{d_i}$。故 (8)–(11) 均原样适用。

记 $I$ 为全部标记的任一子集，$D_I=\sum_{i\in I}(v_i-u_i)$，$v_i=u_i+s_i e_1$，$C_I(P)=C(D_I+P)/C(D_I)$。负标签 $a$ 可为外点、$u_i$ 或 $v_i$，$i\in I$，各定义
$$
      \alpha(a)=1,\quad L_{s_i},\quad W_i
$$
对应这三种情形。外点指距每个 $u_i$ 至少 $c d_i$ 的点，允许固定倍缩小 $c$。对外点 $p,q$，有
$$
 \begin{aligned}
   C_I(p-a)&\preceq G_{pa}/\alpha(a),\\
   F_I(p,q;a,b):=C_I(p+q-a-b)
       &\preceq \phi(r(p,q),t(p,q;a,b))
                       \frac{M(p,q;a,b)}{\alpha(a)\alpha(b)} .
 \end{aligned}                                                      \tag{3}
$$
以下用到的 $M=G_{pa}G_{qb}+G_{pb}G_{qa}$、$\phi(r,t)=\min(1,L_r/L_t)$、$t$ 为正负间最短距离，与该文一致。

先证一腿。外点用该文 (8)。若 $a=v_i$，则直接消去该标签并付 $1/W_i$，两普通二点可比由该文 (7)。若 $a=u_i$，置 $J=I\setminus\{i\}$，则按该文 (8)、(9)，
$$
     C_I(p-u_i)\lesssim F_J(p,v_i;u_i,u_i)/W_i\preceq G_{pu_i}/L_{s_i}.
$$
用到 $p,v_i,u_i$ 均为 $J$ 的外点，且重复负荷在 (9) 取得 $1/L_{s_i}$。

二腿按 $|I|$ 归纳。两负标签皆为外点用该文 (9)。若有一枚负标签为 $v_i$，先消去该标签，第二标签若不是 $u_i$，即可按 $J$ 的归纳界，新增的负端 $u_i$ 视为外点。若第二标签为 $u_i$，则还需一个 $1/L_{s_i}$，可直接用该文 (9) 于 $F_J(p,q;u_i,u_i)$，其负侧取得 $1/L_{d_i}$。此处即使两负标签都为 $v_i$，消去一次以后余下的 $v_i$ 已为外点，因 $W_i\le1$ 得所求。

余下可设 $a=u_i=u$，写 $v=v_i,W=W_i$。用[差方向交换](../../large-charge/dipole.md#输入和交换)的第二表 $D_J+p-u$，从 $v$ 出发，终点为 $u,b$，
$$
 \begin{aligned}
      W G_{pu} F_I(p,q;u,b)\lesssim {}
          &F_J(p,q;u,b) F_J(p,v;u,u)\\
          &+F_J(p,q;u,u) F_J(p,v;u,b).
 \end{aligned}                                                      \tag{4}
$$
若 $b=u$，两项相同，该文 (9) 给
$$
 \begin{aligned}
       F_J(p,q;u,u)&\preceq
            \phi(r(p,q),t(p,q;u,u)) G_{pu}G_{qu}/L_{d_i},\\
       F_J(p,v;u,u)&\preceq G_{pu}W/L_{s_i}.
 \end{aligned}
$$
故有两份 $1/L_{s_i}$。若 $b\ne u$，$\alpha(b)$ 在 $J$ 不变。首行对第一因子用归纳，第二因子仍用上式。次行第一因子用上式，第二因子用归纳并注意
$$
            M(p,v;u,b)\lesssim W G_{pb}
$$
由该文 (7)。因 $t(p,q;u,u)\ge t(p,q;u,b)$，代回即得 (3)。

## 对每条树边使用一次同号比较

取 $I$ 为全部标记。设
$$
      L_*=\max\{L_R,\max_i L_{t_i}\}
$$
并令 $s_*$ 为达到此值的二进纪录点。对每个 $x_j$ 取一个额外外点 $y_j$，使 $r(x_j,y_j)\asymp s_*$ 且到全部中心距离至少 $c' s_*$。这是可行的。半径 $d_i\gg s_*$ 的禁区取足够小固定比例即自动避开，其它有限个禁区可同时压至体积和小于候选壳。相同体积比较排除全部中心的小邻域。由[普通纪录的固定倍率比较](../winding/record.md#两方向的纪录传递)，有 $G_{x_jy_j}\asymp a_{s_*}$。

考虑共同的非负负荷源 $\omega$，在下列各点加上对应的权重
$$
 \begin{array}{c|cccc}
      a & z_l & u_i & v_i & y_j\\ \hline
      \omega_a
          & L_R/(a_R L_*) & L_{s_i} t_i^{3/2}/L_*
          & W_i t_i^{3/2}/L_* & 1/a_{s_*} \\
      h_a & R & t_i & t_i & s_*
 \end{array}
$$
其中 $h_a$ 只作记号，重合点可分开计。任一正中心 $p$ 对每个标签均有
$$
         \frac{\omega_a G_{pa}}{\alpha(a)}
                   \lesssim R^{3\epsilon} L_{h_a}/L_* .             \tag{5}
$$
两列标记和额外外点由 (1) 所引历史包络。末端 $z_l$ 用
$G_{pz_l}\lesssim R^{3\epsilon}a_R$，由位置比较和 $X$ 单调。又对两正中心 $p,q$，
$$
       L_{t(p,q;a,b)}\gtrsim R^{-\epsilon/2}\min(L_{h_a},L_{h_b}).
$$
记 $Z_\omega=\sum \omega_a z_a$，$z_a=e^{i\theta_a}$，此处指标 $a$ 是格点。由 (3)、(5)，
$$
 \begin{aligned}
     1&\lesssim C_I(p-\omega)\preceq R^{3\epsilon},\\
      C_I(p+q-\omega^2)&\preceq R^{7\epsilon}
                                            L_{r(p,q)}/L_* .        \tag{6}
 \end{aligned}
$$
$-\omega^n$ 表示乘入 $\bar Z_\omega^n$。第一式下界保留 $p$ 自己的额外外点，用[共同背景一腿 (8)](envelope.md#允许的共同背景)。第二式对每对负标签保留 $\phi$，它同 $L_{h_a}L_{h_b}/L_*^2$ 相乘，给出所写的一次历史比。

对正荷标签多重集 $S$ 令
$$
        c(S)=\frac1{|S|!} C_I\left(\sum_{p\in S}p-\omega^{|S|}\right).
$$
由[固定背景的同号稳定性](../axis/pair.md#同号稳定性与系数)，
$$
       \frac{c(S+p)}{c(S)}\le\frac{c(\{q,p\})}{c(\{q\})}
                                     \qquad(q\in S).
$$
确实在有限图将 $D_I$ 中的各标签先作正负源微分，再特化反号源为 $\omega$。每个正标签的微分比对补入的其余正标签非增，见[同号比 (3)](../axis/shift.md#反号源固定后的同号比)。最后固定位置取自由极限。

任选一根，沿 $T$ 先父后子安放各中心的首枚正荷，每次用父亲作 $q$。每个中心的后三枚都用自己的首枚作 $q$。乘起 (6) 得
$$
          C_I\left(4\sum_j x_j-\omega^{4m}\right)
                \preceq R^{C_m\epsilon} L_*^{-(4m-1)}
                                            \prod_{e\in T} L_{r_e}.
$$
只取四个 $z_l$、各一枚 $u_i,v_i$。加上背景 $D_I$，它们正好给 (1) 的负标签。乘回 $C(D_I)\asymp\prod W_i$，再除所选的源权重，所得为
$$
        R^{C_m\epsilon}\frac{L_*}{L_R}\frac{a_R^4}{L_R^3}
             \frac{\prod_{e\in T} L_{r_e}}{\prod_i t_i^3 L_{s_i}} .
$$
由 (2) 可取 $\xi=\delta/4$。在所给 $t_i$ 上限下，$L_*/L_R\lesssim R^{\epsilon/2}$，并入常数即得 (1)。若无该上限，保留 $L_*/L_R$ 即可。
