# 低底荷已消去时两端估计的可用幂

**研究推导，待复核。** 三维临界自由 XY。固定伸缩不动磁聚点 $P$，对每个非磁物理荷 $\chi$ 写 $d_\chi$ 为径向底能。置
$$
       D(P)=\inf\{d_\chi:\chi\ne1,\ d_\chi\ge3\},
                     \qquad\inf\varnothing=+\infty.
$$
取任意固定 $0<\alpha<D(P)$。以下用 $p$ 表实际真角律，$m_r$ 是[四倍自由盒下的壁预测一阶范数](../screen/crossbox.md)。可取 $P$ 的固定邻域和晚期门槛。在此邻域内的一段实际访问上，$1\ll r<R$，$\log r,\log R$ 都在段内，记 $h=R/r$，$T$ 为 $\log R$ 到访问右端的时间。私有实验在两端条件独立。$F,G$ 均在 $[0,1]$ 内，分别在 $Q_r$ 内及 $Q_R$ 外，$f=p(F),\,g=p(G)$。任意固定 $A>0$ 有
$$
 \boxed{\begin{aligned}
        m_R(F)&\le C(f+h^{-\alpha}\sqrt f+h^{-A}+e^{-cT}),\\
        p(FG)&\le C(fg+h^{-\alpha}\sqrt f+h^{-A}+e^{-cT}).
 \end{aligned}}                                                       \tag{1}
$$
常数可依赖 $P,\alpha,A$。第二行只在内端用平方根。不要求外端在单个小盒。若另有尺度 $r<V<R/2$ 满足 $m_V(F)\le v$，则对某个固定 $\delta_0>0$，
$$
       |p(FG)-fg|\le C(V/R)^{\delta_0}(v+f).                         \tag{2}
$$
(2) 是[只去真空的第二行](../rarity/pair.md#三段壁传递)逐步用于 $F-f$，不需要完整磁空间。可以取 $\delta_0$ 小于完整物理非真空谱隙，缩小邻域即可。

## 带高度误差的投影

取 $\alpha<\alpha'<\alpha''<D(P)$。在[两端有界模板 (3)](../rarity/transfer.md#两个有界模板)中只取 $\alpha''$ 以下磁空间的模板，截止可在隙中取，真空也列入。记向外一步为 $T_{Bu,u}$，投影为 $P_u$。有固定大整数 $B$ 及 $\sigma>0$，使对任意有界壁输入 $X$，
$$
 \begin{aligned}
     \|P_u X\|_\infty&\le C_B p(|X|),\\
     m_{Bu}(T_{Bu,u}(1-P_u)X)
       &\le B^{-\alpha'}m_u(X)+C_B e^{-\sigma T_u}\|X\|_\infty .
 \end{aligned}                                                       \tag{3}
$$
$T_u$ 为 $\log u$ 到右端的距离。首行按[有界内外磁列](../rarity/transfer.md#两个有界模板)取，内外点可先在各自小壁投影。后一行是[高度余项 (2)](../extended/height.md#在全部真实前向段上)在所选磁截止下的标量版。

具体地，先让 $\sigma$ 严格小于[实际高度消去 (1)](../extended/restriction.md#结论)的上限。若第二行失败，取一列缩至 $P$ 的邻域、增长门槛及增长误差常数，按 $m_u(X)=1$ 归一。由一步粗界有 $T_u\to\infty$、$\|X\|_\infty\le C_B e^{\sigma T_u}$。扣去模板后可同样应用该消去，所有 $d_\chi<3$ 的非磁荷都在全扇区消失。其它非磁态均在 $\alpha''$ 以上。低于截止的磁分量可按[整步消元](../copy/filter.md#单镜给整步)的外列精度压到任意小，故同一证明给第二行，单镜到整壁的幂取大于 $\alpha''$。先定内列和所需的 $B$，再定外列精度。有界代表及具体的 $C_B$ 在此后使用。所用邻域以 $P$ 为中心，不要求邻场重新计算的非磁底能有同一间隙。

## 两段传播

先取 $v\asymp r h^\zeta$，$\zeta>0$ 使 $(1-\zeta)\alpha'>\alpha$。由[真实二阶起步](../analytic/remote.md#任意三以下幂)，$m_v(F)\le C(\sqrt f+h^{-A})$。从 $v$ 起令 $u_i=B^i v$，$j$ 为 $u_j<R$ 的最大指标。小倍率可以直接按有界性处理。为明确高度余项，以下先在 $T\ge C_0\log h$ 使用，$C_0$ 取充分大。在 $T<C_0\log h$ 时可令 $c$ 充分小，用同样方法只传到几何中段，详见下文。

记 $z=C(\sqrt f+h^{-A})$，$X_i$ 为 $F$ 到 $u_i$ 的完整预测。由 (3) 及 $p(X_i)=f$，
$$
                 m_{u_i}(X_i)\le C_B(f+e^{-\sigma T})+
                                                 z B^{-\alpha'i}.
$$
传至终端即得 (1) 首行。在 $0\le i\le j$ 选首个 $i=k$ 使 $z B^{-\alpha'i}\le f$。若无此步，直接以终端的 $m$ 配 $G$，因 $f<z B^{-\alpha'j}$，第二行也成立。

若有此步，在 $k$ 以后传 $U_k=X_k,\ U_{i+1}=T_{Bu_i,u_i}(1-P_{u_i})U_i$。投影及转移在上确界的粗界给 $\|U_i\|_\infty\le C_B^{j+1}\le C h^{C'}$。故
$$
         m_{u_i}(U_i)\le C B^{-\alpha'(i-k)} f
                                       +C h^{C'}e^{-\sigma T}.
$$
在 $p(FG)$ 中展开，从 $k$ 至 $j-1$ 的投影项用 (3) 首行和 $p(|U_i|)\le C m_{u_i}(U_i)$，各多乘 $g$。末项只用壁一阶上盖。由 $k$ 的最小性，$f B^{-\alpha'(j-k)}\le C B^{-\alpha'j} z$。合并并吸收 $h^{C'}(1+\log h)$，得到第二行。

若 $T<C_0\log h$，把终端半径改为 $r e^{T/C_0}$ 附近，不超过 $R$。新终端到右端的余量至少为 $T$，上述证明适用，未变的 $G$ 仍是外测。两项空间负幂都可计为 $O(e^{-cT})$。若新倍率有界，$T$ 亦有界。首行本就只用完整预测，所有 $T$ 均适用。

在同一邻域内部的固定磁不动律上，任意给定的有限形状可沿[原格实现](../analytic/cover.md#沿真实原格选步)过极限，余量 $T$ 可以趋于无穷。所以 (1) 第二行也给其字母记录，无须 $e^{-cT}$。若用首行合 (2)，可先在原格选定中间尺度作完估计，再传两端记录的结论。
