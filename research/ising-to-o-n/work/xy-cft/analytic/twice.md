# 邻格和中保留下来的大值在远镜上消失

**研究推导，待复核。** 取三维临界自由 XY，$\mu$ 为全格真角律。用[全部聚点不动](../equator/global.md)和[单列内洞的外部估计](../armmotion/outer.md#结论)。以下读数都逐格有界，允许上确界随格长改变。这里**没有**条件限制非磁荷的底能。

## 具有外面表示的和

取奇数格长 $s=s_i\to\infty$，以每个 $s$ 格胞的中心作原点，$Q_l$ 表最大范数半宽 $l$ 的原格盒。在指标格上置 $B_l=[-l,l]^3\cap\mathbb Z^3$。固定整数 $K\ge4$、实数 $1<p<\infty$，取支在 $Q_{Ks}$ 的实读数 $X_i$，记 $X_e=\theta_{se}X_i$。假设 $X_i$ 关于过原点的第三轴法平面对称，且
$$
           E_{\pi_i}|X_i|^p\le1,\qquad
                   \pi_i=\mathrm{free}(Q_{8Ks}).
                                                                    \tag{1}
$$
对每个固定的指标长方块 $D$，假设有
$$
 \begin{aligned}
                F_D&=\sum_{e\in D}X_e=U_D+R_D,\qquad
                             \|R_D\|_{3p}\le C_D,\\
         U_D&\text{ 只读指标在 }
             \{e:\operatorname{dist}_\infty(e,D^c)\le K\}
                            \text{ 的真格胞}.
 \end{aligned}                                                       \tag{2}
$$
此处矩至少在全格 $\mu$ 下成立。后面在[一张自由图上同时求和](spike.md)时，也要求对相应大自由盒成立。

例如取[真面左端点读数 (1)](tile.md#所有短矩形的左端点)，可作立方对称平均。允许加任意有限份
$$
                     \theta_{s e_j}G_j-G_j
$$
再除以任一不小于一的数，使 (1) 及反射对称成立。$e_j$ 是单位坐标向量，$G_j$ 和它的该平移都要求支在 $Q_{(K-1)s}$，不对它们单独规定高度或矩。由[任意两个相邻分割 (4)](tile.md#任意两个相邻分割)，按 $D$ 和全一边带求得 $Z[D,\mathbf1]$。它的每个长方块的相邻外面至少在一个轴上落在 $D$ 之外或最外一格内，故可放到 $U_D$。反射后亦同。上面的平移差在指标求和中只留下边界项，全部放在 $U_D$。$R_D$ 只需支付所引 (4) 的余项，不依赖各个 $G_j$ 的高度。在完整地包括 $D$、边带和与其直径可比的额外余量的任何自由盒下有同样的界。

## 两枚同号的大值

固定 $L\ge40K$，$\epsilon>0$，$\delta\in\{-1,1\}$。给任意 $T_i\to\infty$，置
$$
       Y_i=|X_0|^p
              \mathbf1_{\{|X_0|>T_i\}}
              \mathbf1_{\{\delta F_{B_L}\ge\epsilon |X_0|\}} .
$$
以 $t_h(Y_i)^2=E_\mu Y_i\vartheta_hY_i$ 表第三坐标为 $h$ 的格点镜的平方，$m_l(Y_i)$ 为在 $\partial Q_l$ 作预测后于 $Q_{4l}$ 自由参考下的一阶范数。则
$$
 \boxed{\begin{aligned}
        t_{hs}(Y_i)&\longrightarrow0
                                   &&(h\ge10L\text{ 固定整数}),\\
          \limsup_i m_{d s}(Y_i)&\le C_{a,K,L}d^{-a}
                                   &&(d\ge 8L,\ a>0).
 \end{aligned}}                                                       \tag{3}
$$
常数与 $T_i,\epsilon,\delta$ 无关。第一式中还可以让镜距与 $s$ 的比趋于任一充分大的实数，见下文。特别，$Y_i$ 的[完整径向向量](../pairball/radial.md#结论)为零，包括所有非磁分量。另有 $E_\mu Y_i\to0$，而 (1) 所用的自由参考下不必有此结论。

固定 $h\ge 10L$，令 $y=2he_3$。由对称性，$\vartheta_{hs}Y_i$ 即 $\theta_{sy}Y_i$。记
$$
             W=Y_i\theta_{sy}Y_i,\qquad M=\max(|X_0|,|X_y|).
$$
两处各用一次[分离自由盒同时删边](../transmission/finite.md#一份真场上的多盒)，得 $E_\mu W\le C$。先取收敛到一份磁聚点的子列，以 $s$ 的固定大整数倍 $r$ 为单位，使整个 $W$ 支在 $Q_r$ 深处。$W$ 在 $Q_{8r}$ 自由律下的均值也由相同两盒上盖，故 $m_{2r}(W)\le C$。固定倍率的磁极限仍是这份不动场。由[带任一枚内测的外部平方界 (1)](../armmotion/outer.md#结论)，取 $D=B_l$，$l$ 足够大且固定，使 $U_D$ 的支撑落在该估计准许的外部。这一步把**两处的乘积**放在同一只内盒里。

由 (1)、(2) 和一次切盒，$\|U_D\|_{p,\mu}\le C'_D$。于是
$$
               E_\mu W\mathbf1_{\{|U_D|>\epsilon T_i/4\}}\to0 .
                                                                    \tag{4}
$$
在 $D\setminus(B_L\cup(y+B_L))$ 中，任一位 $e$ 与上述两处均可同时切三只自由盒。故
$$
     E_\mu W\mathbf1_{\{|X_e|>\epsilon T_i/(4|D|)\}}
                \le C(4|D|/(\epsilon T_i))^p\longrightarrow0 .
                                                                    \tag{5}
$$
对于未分离的 $R_D$，在 $W>0$ 处用 $M\ge|X_0 X_y|^{1/2}$。由 Hölder，
$$
 \begin{aligned}
 E_\mu W\mathbf1_{\{|R_D|>\epsilon M/4\}}
   &\le (4/\epsilon)
       E_\mu|R_D|\,|X_0 X_y|^{p-1/2}
                \mathbf1_{\{\min(|X_0|,|X_y|)>T_i\}}\\
   &\le (4/\epsilon)
      \big(E_\mu |R_D|^{2p}
                   \mathbf1_{\{|X_0|>T_i\}}\big)^{1/(2p)}
        \big(E_\mu|X_0 X_y|^p\big)^{1-1/(2p)} .
 \end{aligned}                                                       \tag{6}
$$
第一个矩因子按 (2) 的 $3p$ 阶上盖及 (1) 的概率界趋零，第二个因子只用两盒同时删边，故 (6) 趋零。

在 $W>0$ 时两只近盒的有号和至少为 $\epsilon M$。除去 (4)–(6) 的事件，其余项的总绝对值至多 $\epsilon T_i/4$，而 $|F_D|\le\epsilon T_i/4+\epsilon M/4$。矛盾。故 $E_\mu W\to0$，第一式成立。由于任一子列可再取上述磁收敛列，结论适用于整列。

以 $2L s$ 为起始半宽，(1) 给 $m_{2Ls}(Y_i)\le C$。反射正转移使 $t_l(Y_i)$ 在 $l\ge 2Ls$ 非增，也可直接用整面条件平均的塔式。因此所有 $l\ge 10Ls$ 的镜范数一致趋零，更近的镜 $l\ge4Ls$ 范数由两只自由盒给共同常数。用[单镜到真壁的任意幂比较 (11)](../screen/crossbox.md#任意幂的传递)，先固定 $d$ 取上极限，得 (3) 第二式。$E_\mu Y_i$ 可直接由镜范数上盖。最后按[径向热式 (2)](../pairball/radial.md#结论)的单射，整份径向向量为零。

这里的同号条件放在**近盒总和**上。$X_0$ 可取任意符号，$X_e$ 间也没有同号要求。单独的大值若在附近已经相消，以上两枚镜像的证明不再适用。
