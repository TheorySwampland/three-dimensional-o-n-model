# 只撤内场的一荷小接线

研究推导，待复核。取三、四分量[无序带 (A) 及齐次小场定标](../passage/scale.md#结论)的同一好参数，使用[原表柱](../enhancement/beam.md#结论)、[硬端小盒](../enhancement/dock.md#结论)、[带场单根](../enhancement/mast.md#结论)，三分量用[逐环节移用](../loading/ratio.md#逐环节移用)。本页只在**零场原始表** $a\sim\lambda_q$ 上操作。每个格点 $i$ 的实际活动振幅为 $\sqrt{a_i}$。写 $a_R=\sqrt{g_R}$ 表格距单位，$g_R$ 为真零场活动二点轴值。

## 结论

在给定表的条件角图上，把 $Q_r$、$\partial Q_R$ 各接成一个自由角，写 $T(r,R)$ 为同向时相对转角曲率，$\tau_j(r,R)$ 为第 $j$ 阶相对角谐波。可将两个接线端内部各点的半径增至一。对固定 $\alpha>0,C<\infty$，$n$ 充分大时，以趋一的表概率，对 $Q_{Cn}$ 内任意同心几何、$n^\alpha\le r,\ 8r\le R\le Cn$ 同时有
$$
 \boxed{\qquad
       T(r,R)\lesssim_{\alpha,C} a_R/a_r,\qquad
        \tau_1(r,R)\lesssim a_R/a_r,\qquad
        \tau_2(r,R)\lesssim g_R/g_r\lesssim(r/R)^{1+\delta}.
       \qquad}                                                      \tag{1}
$$
这里 $\delta>0$。也可用任一删弱子图，或把外端扩至更远处的全部格点。不需要给 $\tau_2$ 证明尖锐的 $b_R/b_r$。最末幂严格大于一。

## 内盒外的带

先看 $r\ge\sqrt R$ 且 $R\ge16r$。端半径都取一，在中间角图用 $u,v$ 表外端、内端消去后产生的场，$h=u+v$。用 $K_h$ 表含实际振幅的横向单色核。曲率是 $K_h(u,v)$。记 $\mu=\mu_{u h,h}$ 为从外端 $u$ 到全场 $h$ 的真实横路。在距中心 $[3r/2,3r]$ 的带上取 $s\asymp r/K$ 二进，$K$ 充分大固定。由[小场定标 (3)](../passage/scale.md#结论)、普通相对幂，$\theta_j\lesssim a_j$，所以[硬端小盒](../enhancement/dock.md#结论)的 $V_j\lesssim a_j$。于是带内用到的三倍 $s$ 盒及其余图均有
$$
             B_s(m_h)\lesssim a_r,\qquad
             m_u(F_s)\lesssim a_R ,
$$
其中 $B_s$ 是带权上确界，$F_s$ 为三倍盒均匀概率。第一项用离两端均有固定倍 $r$ 的间隙。第二项指**撤去内端的场**，留原角图和外端场，把内洞补回只增加该磁化，所以可用距外端有固定倍 $R$ 间隙的硬端小盒平均。其边长 $s\gtrsim_K\sqrt R\gg R^{1/4}$ 足够。各小盒同时上盖，由所用表估计和多项式个位置的并界。单根的 $O(n^{-10})$ 例外已对所给区域内的全部中心和 $n$ 的固定正幂以上全部档取过上确界，直接在覆盖本区域的一档大二幂应用即可。

加大 $K$ 使 $B_s(m_h)\le\rho_0 a_s$。设 $P_s(z)=\mu\{\text{命中 }z+Q_s\}$。从[中间带入口 (4)](../enhancement/beam.md#中间带上的入口)的同一首入开始。停于放大盒 $z+Q_{(L+1)s}$，到达点 $w$，余图 $p$。给定该前缀时，对仍未触及的完整区用单根，命中余量至多 $C a_r G^p_0(w,F_s)/g_s$。此处 $G^p_0$ 是撤场点积，有
$$
                  G^p_0(w,F_s)\le 2K_h^p(w,F_s)+C a_r m_h^p(w).
$$
第二项接回为放大盒的命中量，第一项接回时仅需
$$
      K_h(u,F_s)\le K_u(u,F_s)=m_u(F_s)\lesssim a_R.
$$
不等式是固定表逐路撤掉 $v$，因余振幅与原配分的比随正场增加不增。故
$$
              P_s(z)\le C\frac{g_r}{g_s}
                          \left(\frac{a_R}{a_r}+P_{(L+1)s}(z)\right).
                                                                    \tag{2}
$$
这里不把 $K_h(u,F_s)$ 放大到 $m_h(F_s)$。

## 回到外端的路

由[整带返回 (4)](../../../ising-to-o-n/work/xy-cft/comparison/entry.md#无界纪录的真实路)，
$$
                \mu\{\text{命中 }Q_{3r}\}\le T(3r,R).
$$
具体在 $Q_{3r}$ 还在图中的点上另加趋向无穷的场 $w'$，指定两端的原 $K_{h+w'}(u,h)$ 中仍触及该区的部分趋于零。Ward 与磁化单调性给
$K_h(u,h)-K_{h+w'}(u,h)\le K_{u+w'}(u,w')$。送极限并把新硬端半径上调到一即得。各半径几乎处处正，也可先取严格正表。按[逐圈加厚](../../../ising-to-o-n/work/xy-cft/comparison/entry.md#选择一圈中心)，有 $m\asymp_L K$ 层中心表，$Y_j$ 记第 $j$ 层全部中心的 $P_s$ 和，
$$
    cK T(r,R)\le Y_0,\qquad
    Y_j\le C_L(g_r/g_s)\big(K^3a_R/a_r+Y_{j+1}\big),\qquad
    Y_m\le C K^3 T(3r,R).
$$
前式因每条 $u$ 至 $v$ 路至少穿过 $cK$ 只盒。中式用放大后覆盖重数及 (2)，系数在 $K$ 充分大后小于 $1/2$。于是
$$
           T(r,R)\le C_K a_R/a_r+C K^2 2^{-c_L K} T(3r,R).
$$
取 $K$ 使末项系数乘 $\sup_r a_r/a_{3r}$ 后至多 $1/2$，迭代到固定倍率，以[原表环带上盖](../enhancement/beam.md#结论)终止，得所需结论。用上取整的 $3r$ 或增至 $4r$ 均可。

最后用[串联 (1)](../../../ising-to-o-n/work/lee/series.md#串联与分片)在 $r<\sqrt R$ 时插入至多 $O_\alpha(1)$ 个半径，把各段 $\tau_1$ 的比相消。串联先用各处实际半径，原来的两端仍可取一，每段再把新端半径增到一。末段若倍率有界只用一。由同文 $T$ 与 $\tau_1/(1-\tau_1)$ 的比较及固定倍率的柱上盖得 $T$ 结论。[谐波次乘](../../../ising-to-o-n/work/os/terminal.md#两个应用)给 $\tau_2\le\tau_1^2$。角图逐边单调性给删弱版本。
