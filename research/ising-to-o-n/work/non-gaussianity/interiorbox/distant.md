# 原始步列从远处返回真实终点的一项统一截断

**研究推导，待复核。** 三维临界自由 XY，有限图 $0\le J\le\beta_\chi$。记 $h_b=G^J_{wb}$，$h(V)=\sum_{b\in V}h_b$，
$$
          A_l=2+\max_{1\le j\le l} X_j/j^{3/2}.
$$
对有限终点集 $E$ 设 $\operatorname{dist}(w,E)\ge 32r$，$H\ge 64r\ge64$。从 $b$ 往 $w$ 反读，先达到 $b+\partial Q_H$，其后又进入 $b+Q_r$，记为 $D_b(r,H)$。则
$$
 \boxed{\qquad
     \sum_{b\in E}\mu^J_{wb}(D_b(r,H))
        \lesssim A_H^8 \big(1+\log(H/r)\big)
                          (r/H)^{3/2}h(E+Q_{32r}).
     \qquad}                                                        \tag{1}
$$
$H$ 可以超过未动盒，也可以超过终点到 $w$ 的距离。仍含振幅，故只是一项截断。

## 两面之间留出间隔

从 $b$ 出发，用[局部均值式 (2)](../interior/mean.md#向外走时的核)的停止，取 $d=\lfloor H/8\rfloor$，在 $[2d,3d]$ 取向内折叠的六面。只要到达过 $b+\partial Q_H$，在此前必已首停。按停点 $z$ 分项，在失败入边切开。若是起点就失败，前段为空。每个 $z$ 的前段系数至多
$$
          C A_H^2 H^{-3/2}(1+|z-b|)^{-3/2},
                   \qquad |z-b|\le 3d .                            \tag{2}
$$
这里不要求 $w$ 在这些面以外，保证失败的条件是所读历史到过 $b+\partial Q_H$。保留这次切开后的图，后段从 $z$ 到 $w$ 必须经过 $b+Q_r$。若 $|z-b|<32r$，放开后段限制，只付 $h_z$。否则用[任意图小盒命中 (1)](../interior/late.md#外端也可任意弱的小盒命中)于后段改图。因它在所有边都至多为 $J$，其一腿求和至多 $h(b+Q_{3r})$。所以该后段至多付
$$
              C A_r^5 g_{\lfloor |z-b|/4\rfloor}
                               r^{-3/2} h(b+Q_{3r}).               \tag{3}
$$
两次展开保留同一份已读时间。按实际时间切开时的额外端点半径均至多为一。特别 (2) 的前段放大只在 (3) 已不再依赖前段时进行，并没有放大一条仍受后段约束的特定路径。

## 求和

将近项先按 $b$ 后按 $z$ 相加，至多
$$
               C A_H^2(r/H)^{3/2}h(E+Q_{32r}).
$$
远项在固定 $b$ 下按 $z$ 分壳。由 $g_{\lfloor j/4\rfloor}\lesssim A_H j^{-3/2}$，
$$
       \sum_{32r\le j\le 3d} j^2 j^{-3/2}g_{\lfloor j/4\rfloor}
                            \lesssim A_H(1+\log(H/r)).
$$
再用 $\sum_{b\in E} h(b+Q_{3r})\lesssim r^3 h(E+Q_{32r})$，即得 (1)。

在[反读步列](reverse.md)的条件下，真终点取固定光滑紧支窗，令 $r\le R$。原有内窗质量比较使右侧的总质量因子除以实际终点质量后有界。由 W 及无纯接触时的[振幅增长](../../large-charge/outerleg.md)，$A_H=H^{o(1)}$。因此任意固定 $\delta>0$，从 $H\ge R^{1+\delta}$ 返回 $r$ 盒的概率趋零。

另一方面，当内部响应极限恒定时，[固定大盒中的反读回返 (7)](reverse.md#内部响应恒定时可以把检验壳送到无穷)排除了先到 $cR$ 再在到达 $dR$ 以前返回 $o(R)$ 盒的事件，$0<c<d$ 固定。若仍有固定正概率先到 $cR$ 再返回 $o(R)$，就有子事件的反读最大半径 $M_R$ 满足
$$
           M_R/R\longrightarrow\infty,\qquad
                      \log M_R/\log R\longrightarrow1
$$
依该事件的条件概率收敛。这里最大半径只取至该次返回为止。若取 $H/R\to\infty$ 且 $H/R\ge A_H^6$，(1) 同样使返回概率趋零。因此尚需处理相对尺度发散而未超过这个振幅范围的路径。
