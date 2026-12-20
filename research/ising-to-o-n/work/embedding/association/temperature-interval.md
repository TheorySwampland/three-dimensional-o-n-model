# 二荷次幂窗内从一个逆温度传递幂指数

三维最近邻铁磁 XY，取零场普通自由立方盒的热力学极限。用[三荷边界幂](third-boundary.md)和[温度纪录比较](temperature-peak.md)的记号，逆温度用下标 $s$，特别
$$
        X_{s,R}=\sum_{Q_R}G_s,\qquad
        Y_{s,R}=\sum_{Q_R}K_s,\qquad
        D_{s,n}=2^{-3n/2} X_{s,2^n}.
$$
固定 $\beta_\chi\le\gamma\le\beta_m$，只假设上端
$$
                         Y_{\gamma,R}=R^{o(1)} .                     \tag{1}
$$
以下结论容许区间退化成一点。

## 单个普通指数或三荷指数

对任意 $\beta_\chi\le\beta\le\gamma$，若在这个**单独的** $\beta$ 有下列任一条件，其中 $\delta>0$，
$$
 \begin{gathered}
       X_{\beta,R}=R^{3/2+\delta+o(1)},\qquad
       g_\beta(R)=R^{-3/2+\delta+o(1)},\qquad
       k_{3,\beta}(R)=R^{-9/2-\delta+o(1)},
 \end{gathered}                                                       \tag{2}
$$
则在整个 $[\beta_\chi,\gamma]$ 上一致成立
$$
  \boxed{\quad
   \begin{aligned}
       X_{s,R}&=R^{3/2+\delta+o(1)},&
       g_s(R)&=R^{-3/2+\delta+o(1)},\\
       k_{2,s}(R)&=R^{-3+o(1)},&
       k_{3,s}(R)&=R^{-9/2-\delta+o(1)} .
   \end{aligned}\quad}                                               \tag{3}
$$
每个固定 $s$ 还有 $A_s(R e_1)=R^{-3/2+o(1)}$。于是如果区间非退化，(3) 中每个正读数的对数在整个区间上的总变差均为 $o(\log R)$。

边界值 $\delta=0$ 单列如下。

* 若 $X_{\beta,R}=R^{3/2+o(1)}$ 或 $g_\beta(R)=R^{-3/2+o(1)}$，则在 $[\beta_\chi,\beta]$ 上 (3) 的前三式取 $\delta=0$ 一致成立，且 $\liminf_R(-\log_R k_{3,s}(R))=9/2$。其中三荷的下界可以在一条共同子列上读取。
* 若 $k_{3,\beta}(R)=R^{-9/2+o(1)}$，则前一条的范围可扩展为 $[\beta_\chi,\gamma]$，而 $[\beta,\gamma]$ 上四式均有全半径结论。

这里没有证明其中任何一个指数的存在性。向较小逆温度传递时，先用三荷的必要下界排除较小端的边界指数，再比较相邻纪录。

## 一个逆温度的上指数等式

定义
$$
  e(s)=\limsup_R \log_R(X_{s,R}/R^{3/2}) .
$$
由[折叠下界](../../xy-threshold/mirror.md#定理)，$e(s)\ge0$。若 $e(s)\le0$，可直接按[边界输入](third-boundary.md#边界指数下的全半径输入)得到 $g_s=R^{-3/2+o(1)}$ 及 $X_{s,R}=R^{3/2+o(1)}$。上界 $e(s)\le1/2$ 来自[两尺度界](../../infrared/sharpness/extension.md)。在 (1) 下还有
$$
  \boxed{\quad
     \limsup_R\log_R (R^{3/2}g_s(R))=e(s),\qquad
     \limsup_R(-\log_R k_{3,s}(R))\ge 9/2+e(s).
  \quad}                                                             \tag{4}
$$
第一式上界直接用 $g_s(R)\lesssim X_{s,R}/R^3$，下界可对轴值的任意严格更低的上指数按壳求和反证。第二式由 $k_{3,s}g_s\le k_{2,s}^2\le R^{-6+o(1)}$，这里已用温度单调性把 (1) 传到所有 $s$。

如果 $p_3=\lim_R(-\log_R k_{3,s}(R))$ 存在，则
$$
                            p_3=9/2+e(s) .                            \tag{5}
$$
确实由[三荷边界幂 (1)](third-boundary.md#结论)可取子列 $k_{3,s}g_s=R^{-6+o(1)}$，在这条子列上 $R^{3/2}g_s=R^{p_3-9/2+o(1)}$。与 (4) 合用给出 (5)。

## 相邻纪录的长度

固定 $s$ 使 $e(s)>0$，取 $0<\sigma<e(s)$，称 $n$ 为纪录若 $2^{-\sigma n}D_{s,n}$ 创历史纪录，允许平手。若沿所有充分大的纪录 $n$ 有
$$
          D_{s,n}=2^{\delta n+o(n)}\qquad (\delta>\sigma),
                                                                        \tag{6}
$$
则 (6) 对所有 $n$ 成立。事实上任意两个相邻纪录 $a<b$ 满足
$$
                   D_{s,b}\le C 2^{\sigma(b-a)}D_{s,a},
$$
由 $b-1$ 时的纪录定义以及单步增幅有界即得。于是 $(\delta-\sigma)(b-a)=o(b)$。纪录无界，利用 $X_{s,R}$ 不减在相邻纪录间插值即得。

先在 (2) 的第三项成立时用这一点。由 (5)，$e(\beta)=\delta>0$。对 $s=\beta$ 的每个充分大纪录 $n$，[三荷纪录比较 (3)](temperature-peak.md#纪录比较)在 $j=n-o(n)$ 给
$$
              k_{3,\beta}(2^j)g_\beta(2^j)=2^{-6j+o(j)} .
$$
故 $D_{\beta,j}\gtrsim 2^{3j/2}g_\beta(2^j)=2^{\delta j+o(j)}$，而 $D_{\beta,n}\ge D_{\beta,j}2^{\sigma(n-j)}$。配合上指数界即有 (6)，从而在 $\beta$ 得到 (2) 第一项。若从 (2) 第二项出发，按壳求和立即得到第一项。

## 向两边传递

由[温度纪录的上行推论 (7)](temperature-peak.md#幂指数的传递)，(2) 第一项给出 $[\beta,\gamma]$ 上的 (3)。现在只须得到 $\beta_\chi$ 的同一盒和指数。

若 $e(\beta_\chi)=0$，则[三荷边界值 (2)](third-boundary.md#结论)给出 $k_{3,\beta_\chi}(R)=R^{-9/2+o(1)}$ 的一列半径。但 $k_{3,\beta_\chi}\le k_{3,\beta}=R^{-9/2-\delta+o(1)}$，矛盾。故 $e(\beta_\chi)>0$。取 $0<\sigma<e(\beta_\chi)\le\delta$，对 $s=\beta_\chi$ 的每个充分大纪录 $n$ 用[温度比较 (2)](temperature-peak.md#纪录比较)，
$$
    D_{\beta_\chi,n}\gtrsim 2^{3n/2}g_{\beta_\chi}(2^n)
                      \ge 2^{3n/2-o(n)}g_\beta(2^n)=2^{\delta n+o(n)}.
$$
另一侧用温度单调性，得到 (6)。因此该指数传到全部半径。最后再从 $\beta_\chi$ 应用一次上行推论即得 (3)。

在 $\delta=0$ 的前一情形，由单调性 $e(\beta_\chi)\le e(s)\le e(\beta)=0$，故两端均有边界输入，夹住前三式。由 $\beta_\chi$ 的三荷边界值取共同下界子列，上界用 $k_{3,s}g_s\le k_{2,s}^2$。若另从三荷边界指数存在出发，则 $s\ge\beta$ 时有 $k_{3,s}\ge k_{3,\beta}=R^{-9/2+o(1)}$，所以由 (4) 连上端的 $e(\gamma)$ 也只能是零。其余结论同样由两端夹逼。
