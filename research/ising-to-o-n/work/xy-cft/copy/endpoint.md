# 固定热长的单枚磁场损耗

**条件定理，研究推导待复核。** 三维自由零场 XY 在 $\beta_\chi$ 只取 [W](../normalization.md)。沿用[分数次热步损耗](lossrate.md)的记号
$$
  H=\mathsf M^2/4,\quad Q=R^2,\quad g_t=e^{-tH}\gamma,\quad
  g=g_1,\quad d=\Delta-1/2,\quad
  \Delta_b(s)=\|g\|^2-\|F_b(s)g\|^2,\quad
  F_b(s)=e^{e^{-s}Q/b}e^{-b(e^s-1)H}e^{-Q/b}.
$$

## 三个无损指数判据

下列各项任一即推出全阶磁共形。都只在一枚真实磁输入上检验。没有压强、角算子域或外加曲率条件。未在实际 XY 取得这些上界。

* **固定热长，只有一个大参数。** 对每个 $h<d$，在 $u\to\infty$ 有
$$
  \boxed{\quad
    \|g\|^2-
       \big\|e^{\frac{u}{1+u}Q}e^{-H}e^{-uQ}g\big\|^2
                               =O_h(u^{-2h}) .
       \quad}                                                       \tag{1}
$$
* **沿任一列大时刻。** 用[正向终点](../weakform/outward.md)的
$D_T[g]=\lim_{b\downarrow0}\Delta_b(T)/(2b)$，只要
$$
       \boxed{\quad \liminf_{T\to\infty}
                T^{-1}\log(2+D_T[g])\le 1-2d .
                  \quad}                                           \tag{2}
$$
这把[对数凸性判据](convex.md)的上极限换成下极限。
* **一段分数次损耗，配一列有限窗。** 某个 $T_0>0,\ \theta>d$ 下
$\Delta_b(T_0)=O(b^\theta)$ 于 $b\downarrow0$。再记
$$
        b_T=(e^T-1)^{-1},\qquad
        B(T)=\sum_{j=0}^{\lceil T\rceil}
                       \sqrt{\Delta_{b_T e^{-j}}(T)} .
$$
只要
$$
       \boxed{\quad\limsup_{T\to\infty} -T^{-1}\log B(T)\ge d .
                 \quad}                                             \tag{3}
$$
允许 $B(T)=0$，此时负对数读正无穷。

说明第三条涵盖前两条。由[耗散与单调公式](../weakform/outward.md#端点与实时间积分)，$\Delta_b(s)$ 随 $s$ 不减且 $\Delta_b(s)\le2bD_s[g]$。在 (2) 下即得短时条件，且
$B(T)\le C\sqrt{b_T D_T[g]}$，故 (3) 成立。(1) 左侧就是 $b=1/u$、$s=\log(1+u)$ 的 $\Delta_b(s)$。先取 $d/2<h<d$，由时间单调性得任意固定短时的 $\theta=2h$。在 $B(T)$ 的第 $j$ 项取 $u=(e^T-1)e^j$，则 $\log(1+u)\ge T$，故由 (1) 对每个 $0<h<d$ 有 $B(T)\le C_h e^{-hT}$。

## 在末段搬运半径

以下只用第三条。记
$$
      q=\lim_{x\to\infty}-x^{-1}\log\|e^{-e^{2x}Q}g\|
          \in[0,d] .
$$
极限由[小半径对数凸性](lossrate.md#结论)给出。若 $q=d$，该处已经得证。反设 $q<d$，取 $q<h<d$。由 (3) 可沿一列 $T\to\infty$ 取 $B(T)\le e^{-h T}$。固定这样的 $T$，写
$$
      b=b_T,\qquad b_j=b e^{-j},\qquad b_*=b_{\lceil T\rceil},
      \qquad y_j(s)=F_{b_j}(s)g,\quad y=y_0,\quad y_*=y_{\lceil T\rceil}.
$$
由[两槽耗散配对 (7)](../weakform/outward.md#流动截断的配对)，
$$
  \begin{aligned}
     2 b_j \int_0^T e^s H[y_j(s)]\,ds &=\Delta_{b_j}(T),\\
     \|y_j(s)-y_{j+1}(s)\|^2
          &\le \frac{b_j+b_{j+1}}{\sqrt{b_jb_{j+1}}}
                 \sqrt{\Delta_{b_j}(T)\Delta_{b_{j+1}}(T)} .
  \end{aligned}
$$
于是
$$
     \sup_{s\le T}\|y(s)-y_*(s)\|\le C e^{-hT},\qquad
     \int_{T-1}^T H[y(s)]ds\le C e^{-2hT}.                          \tag{4}
$$
第二式用 $b e^{T-1}\ge e^{-1}$。

对任意 $r\ge1$，$s\in[T-1,T]$，有
$$
   \boxed{\qquad
         \|e^{-Q/r^2}y(s)\|
         \le \|e^{-e^{2s}Q/r^2}g\|+ C e^{-hT}.
          \qquad}                                                   \tag{5}
$$
为见此，先对 $y_*$ 用[流动高斯的局部范数](lossrate.md#沿流动高斯的局部范数)，追踪尺度。固定上端 $s$，对 $0\le t\le s$ 写
$$
       D(t)=e^{-2 e^{2(s-t)}Q/r^2},\qquad
       m(t)=\|\sqrt{D(t)}y_*(t)\|.
$$
由同一切开式和高斯图界，缩放后有
$$
     \sqrt{H[D(t)y_*(t)]}\le C
               \left(\sqrt{H[y_*(t)]}+ e^{s-t}m(t)/r\right).
$$
故由 $(m^2)'=-2b_*e^t\Re H(y_*,D y_*)$，以
$\epsilon=\sqrt{\Delta_{b_*}(T)}$ 记，
$$
     |m(t)^2-m(0)^2|\le C
       \left(\epsilon^2+
                    \epsilon\sqrt{b_*}\,e^s r^{-1}\sup_{u\le s}m(u)\right).
$$
这里积分交叉项用 $\int_0^s e^{-t}dt\le1$。因 $b_*\le C e^{-2T}$，系数 $\sqrt{b_*}e^s/r$ 一致有界，故 $\sup m\le m(0)+C'\epsilon$。由 (4) 换回 $y$ 得 (5)。这一步只取有限个相邻参数，没有假设 $b\downarrow0$ 时存在强极限轨道。

## 大半径窗令磁迹有严格余量

对 $v\in E=\operatorname{Dom}\sqrt H$ 和 $r>0$，
$$
       |\langle\gamma,v\rangle|
            \le C\left(r^{-d}\|e^{-Q/r^2}v\|
                                +r^{1-d}\sqrt{H[v]}\right).          \tag{6}
$$
事实上 $e^{-2Q/r^2}\gamma=\gamma$，且
$|\langle\gamma,u\rangle|\le C(r^{-d}\|u\|+r^{1-d}\sqrt{H[u]})$
由 $\gamma\in E^*$ 与齐性得到。应用于 $u=e^{-2Q/r^2}v$，再用上节的高斯图界即得 (6)。

取 $0<c<1$ 满足 $h-(1-d)c>q$，置 $r=e^{cT}$。由 (4)–(6)，
$$
  \begin{aligned}
     \|\langle\gamma,y(\cdot)\rangle\|_{L^2(T-1,T)}
      &\le C \left(
         e^{-cdT}\big(e^{-(1-c)qT+o(T)}+e^{-hT}\big)
                        +e^{-(h-(1-d)c)T}\right)\\
      &\le C e^{-(q+\epsilon_0)T}
  \end{aligned}                                                     \tag{7}
$$
对某个固定 $\epsilon_0>0$ 成立。第一项能取严格余量，正因 $q+c(d-q)>q$。第二项只用原热步在最后一段的耗散。

## 恢复精确端点

几乎每个 $s\in[T-1,T]$，$y(s)\in E$。由原点支撑，
$$
    \langle\gamma,y(s)\rangle
       =\langle\gamma,e^{-e^{-s}Q/b}y(s)\rangle
       =\langle g_{b(e^s-1)},e^{-Q/b}g\rangle
       =:A_T(s).
$$
右端给整个末段的光滑代表。对每个固定整数 $n$，$\sup|A_T^{(n)}|\le C_n$ 与 $T$ 无关，因热长和全部正阶导数在正紧段内，且 $\|e^{-Q/b}g\|\le\|g\|$。特别端点读数为
$$
           A_T(T)=\|e^{-Q/(2b)}g\|^2=e^{-qT+o(T)} .                 \tag{8}
$$
这与 (7) 矛盾。具体取 $0<l<1$，以 $[T-l,T]$ 上 $n-1$ 次 Taylor 多项式的端点值用其 $L^2$ 范数控制，得
$$
      |A_T(T)|\le C_n
         \big(l^{-1/2}\|A_T\|_{L^2(T-1,T)}+l^n\big).
$$
取 $l=e^{-\epsilon_0 T}$，再取固定 $n$ 使 $n\epsilon_0>q$，右端指数严格快于 (8)。故 $q=d$，全阶磁共形。
