# 用有界窗的变分检验任意弱端的一访

**有限图推导，待复核。** 零场铁磁球面图，固定有限整数 $N\ge2$，允许各点取不同的正平方半径。每条腿带当地实际半径。以下 $V(i,f)=\langle z_i\bar z_f\rangle$，$z$ 为两实轴组成的复色，
$$
      B_i(f,g)=\tfrac12\langle z_i^2\bar z_f\bar z_g\rangle,\qquad
      B_S(f,g)=\sum_{i\in S} B_i(f,g)
                        =\int T(S)\,d\mu_{f,g}.
$$
最后是[真实时间切口](../traceaxis/active.md#普通链的绝对时间)。下面给出[一张末图上的局部试验](visit.md)到任意弱臂试验的一项充分条件。后者在该页中没有验证。

## 保留一个有正体积的窗

给定格点集 $D$，$F=\mathbf1_D$，$V_0=V(F,F)>0$，$m>0$。设固定 $0<e<r^2<1$，$c_0,C_0>0$，且
$$
    \begin{aligned}
          B_D(F,F)&\le C_0m V_0,\\
          B_{\{i\in D:f_i\le r\}}(f,f)&\ge c_0 m V_0
                &&(0\le f\le F,\ V(f,f)=e V_0).
    \end{aligned}                                                   \tag{1}
$$
则存在一枚 $0\le f\le F$，$V(f,f)>e V_0$，使
$$
       \boxed{\qquad
          B_i(f,f)\ge c m f_i V(i,f)\quad(i\in D),\qquad
          B_D(w,f)\ge \tfrac c2 m V(w,f)\quad(w\ge0).
       \qquad}                                                     \tag{2}
$$
其中 $c>0$ 只依赖 (1) 的常数。$w$ 的选取可晚于 $f$。若原来的均匀窗有特别好的上界，也可用较小的 $e$，但 $c$ 会变化。

取 $a>0$ 充分大，$\delta>0$ 充分小，使
$C_0 2^{-a}+\delta<c_0(1+r)^{-a}$。在 $0\le f\le F,\ V(f,f)\ge e V_0$ 上最小化
$$
             J(f)=\sum_{i\in D}(1+f_i)^{-a}B_i(f,f)
                                      +\delta m V(f,f) .
$$
由紧性有最小点。代入 $F$ 并同 (1) 比较，最小点有 $V(f,f)>e V_0$。因此在每个 $f_i>0$ 的位置都可以单独向下变动。所得单侧导数不等式为
$$
      a(1+f_i)^{-a-1} B_i(f,f)\ge 2\delta m V(i,f)
                  +2\sum_{j\in D}(1+f_j)^{-a} B_j(i,f).
$$
最右和非负。于是 (2) 第一式成立，且在 $f_i>0$ 处连 $f_i$ 因子都可去掉。按[一访在核上的符号](../traceaxis/active.md#一访的矩阵)，取 $d=w-fV(i,w)/V(i,f)$，有 $B_i(d,d)\le0$。舍去 $B_i(w,w)$ 得
$$
                   2B_i(w,f)V(i,f)\ge V(i,w) B_i(f,f).
$$
每个 $f_i>0$ 处都有 $V(i,f)>0$。对这些位置求和即可。这一步没有对弱端密度作正则性要求。

反过来，在一列图上首项上界成立，而对给定的 $e$，所有 $V(f,f)>eV_0$ 的窗均不能有统一的 (2) 第一式。取容许常数上确界趋零的子列，则对每个 $r\in(\sqrt e,1)$，有窗 $f$ 使 $V(f,f)=e V_0$，且
$$
                           B_{\{f_i\le r\}\cap D}(f,f)=o(m V_0).
                                                                    \tag{3}
$$
否则就能在一条进一步子列上使用相同常数的 (1)。特别地，如果用 (3) 的窗抽 $f\to f$ 桥，$m$ 单位的占用仅可能留在高权位置，或者在整个 $D$ 内都趋零。

## 两个方向的版本

给定不交两块 $D,E$，$F=\mathbf1_D,G=\mathbf1_E$，$V_0=V(F,G)>0$。假定
$$
  \begin{aligned}
    & B_D(G,G)+B_E(F,F)\le C_0 m V_0,\\
    & B_{\{f_i\le r\}\cap D}(g,g)+
            B_{\{g_i\le r\}\cap E}(f,f)\ge c_0 m V_0
 \end{aligned}                                                       \tag{4}
$$
第二式对全部 $0\le f\le F,0\le g\le G$ 且 $V(f,g)=e V_0$ 的窗要求。则存在这样的两窗，改为 $V(f,g)>e V_0$，使
$$
     \boxed{\begin{aligned}
            B_D(w,g)&\ge c m V(w,f),\\
            B_E(w,f)&\ge c m V(w,g)
            \qquad (w\ge0).
     \end{aligned}}                                                \tag{5}
$$
只须在 $V(f,g)\ge e V_0$ 的约束下最小化
$$
       \sum_{i\in D}(1+f_i)^{-a} B_i(g,g)
        +\sum_{i\in E}(1+g_i)^{-a} B_i(f,f)+\delta m V(f,g).
$$
在最小点沿 $i\in D,\ f_i>0$ 作同样的单方向变分，得 $B_i(g,g)\ge(\delta/a)m V(i,g)$。可先对所有边补严格正的小耦合，或在每个不与 $g$ 支撑连通的分量上将 $f$ 的该分量直接置零。后一操作保持 $V(f,g)$，只会降低目标的第二个和，第一个和中该分量的 $B_i(g,g)$ 为零。两边都如此处理以后，(5) 仍由核上符号得出。

若对这两枚窗还可分别控制
$$
              \int T_D^2\,d\mu_{w,g}+
                 \int T_E^2\,d\mu_{w,f}
                       \le C m^2 (V(w,g)+V(w,f)),
$$
则 (5) 给 $V(w,f)\asymp V(w,g)$，且每个方向的试验都有正比例的质量花费介于 $c' m,C' m$ 的时间。只须对 (5) 用 Cauchy，再截去过小和过大的时间。这里二访是额外条件。

## 一项直接的核检验

回到 (1)。令 $K(S,S)=\langle|\sum_{i\in S}z_i^2|^2\rangle$。对任意 $S$ 有
$$
              B_S(f,f)\le\frac1{\sqrt2}
                                \sqrt{K(S,S)}\,V(f,f),            \tag{6}
$$
由 Cauchy 及平面磁窗的四阶上界 $\langle|z_f|^4\rangle\le2V(f,f)^2$。当 $S=\{i\in D:f_i>r\}$ 且 $V(f,f)=e V_0$ 时，$V(\mathbf1_S,\mathbf1_S)\le e V_0/r^2$。所以若每个 $V(f,f)=eV_0$ 的窗有 $B_D(f,f)\ge c_*m V(f,f)$，且所有这种小磁二次型的集合均有 $\sqrt{K(S,S)}\le c_*m$，就有 (1) 的下界，常数可取 $(1-1/\sqrt2)c_* e$。这一充分条件中两项的常数需能同时满足。

在条件 XY 图上，[小一访的独立性](../replica/orthogonal.md)还可用于 (3) 中的 $v=\mathbf1_{\{f_i\le r\}\cap D}/m$，先按 $\sqrt{V_0}$ 除过每个磁窗。若 $K(D,D)\lesssim m^2$，则该方向的实二荷极限和此磁窗独立。若这枚磁窗另有趋零的四阶亏损，还可把混合一访变小。以上均未用普通二点的分离上界替代 (1) 或 (4) 中对所有有界非负窗的要求。
