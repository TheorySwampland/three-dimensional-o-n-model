# 双副本开迹在已访点的带荷余图矩

**研究推导，待复核。** 有限连通无向图上的单位圆铁磁 XY，边权严格正，零场。记 $z_x=e^{\mathrm i\theta_x}$，$C_J(P)=\langle z^P\rangle_J$，点名兼指相应的单位荷。写 $G_{ij}=C_J(i-j)$，$H_{jk}(x)=C_J(2x-j-k)$。插入位置允许重合，仍带各自的标签。以下讨论两份有向流再配对后的开迹；它的一访质量为普通二点的乘积，区别于[普通单流](../../switch/visit/ordinary.md)的一访 $H_{ab}(x)$。

## 已用时间和带荷余图

取两份物理流的源 $a-b,0$，每份除以零源配分。设 $\alpha$ 为红减蓝的方向，$\eta$ 为红加蓝。在 $\alpha$ 中逐点均匀配对含外端的入、出半边，沿 $a\to b$ 的唯一开迹披露其边和相应 $\eta$ 方向。在有 $h>0$ 个开迹接合、$m$ 个闭迹接合的顶点 $i$，独立取 $t_i\sim\operatorname{Beta}(m+1,h)$，若 $h=0$ 则 $t_i=1$。记
$$
          p_i=\sqrt{t_i},\quad \ell_i=1-t_i,\quad
           K_{ij}=p_i J_{ij}p_j.
$$
$\ell_i$ 是开迹已用时间。把 $\eta$ 总源 $a-b$ 减去该迹所用的 $\eta$ 源，再除以二，记作 $Q$。它是中性整荷，因为去掉开迹后 $\alpha$ 剩余源为零。披露及 $p$ 的有限测度记作 $\mu_{ab}$，总质量 $G_{ab}$。

由[开迹披露](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)，余下部分给两份物理流的同一个源 $Q$，耦合改成 $K$。确实每点的配对阶乘拆法为
$$
     \frac1{(m+h)!}=\frac1{m!}\int_0^1
            t^m\frac{(1-t)^{h-1}}{(h-1)!}\,dt\qquad(h>0).
$$
因此在已披露的测度中给两份余流分别添任意中性带标签源，其乘子为两份 $C_K$ 的相对比，每个新增外端另乘该点 $p$。对应原图的条件是 $a$ 仍接 $b$，读取的 $\ell_i$ 仍只计这条迹；新增的接合都放入 $m$ 中。此处 $p_i>0$ 几乎处处，故 $C_K(Q)>0$。

固定一点 $x$ 和两个位置表 $U=(u_1,\ldots,u_n),V=(v_1,\ldots,v_m)$，允许空表。在余图上读
$$
    T_{xU}=p_x^n\prod_{j\le n}p_{u_j}
         \frac{C_K(Q+n x-\sum_j u_j)}{C_K(Q)},\qquad
    T_{Vx}=p_x^m\prod_{j\le m}p_{v_j}
         \frac{C_K(Q+\sum_j v_j-mx)}{C_K(Q)} .
$$
空表的读数为一。单枚时简记 $T_{xy}$，它一般不等于 $T_{yx}$。

## 一个精确积分

置
$$
    H_{bU}(x)=C_J((n+1)x-b-\textstyle\sum_j u_j),\qquad
    H_{aV}(x)=C_J((m+1)x-a-\textstyle\sum_j v_j).
$$
则任意有界 Borel 函数 $F$，只要 $F(0)=0$，就有
$$
 \boxed{\quad
  \int F(\ell_x) T_{xU} T_{Vx}\,d\mu_{ab}
    = H_{bU}(x)H_{aV}(x)
          \int_0^1 F(l)(1-l)^{n+m}\,dl .
       \quad}                                                       \tag{1}
$$

**证明。** 给红余流添 $n x-\sum_j u_j$，给蓝余流添 $\sum_j v_j-mx$。在 $\alpha$ 中除正端 $a$、负端 $b$ 外，有 $n+m$ 个在 $x$ 的正端，每枚 $u_j,v_j$ 都是负端。暂时不在 $x$ 配对。在要求 $a$ 接至 $b$ 且中间访问过 $x$ 时，$a$ 必须先到达 $x$。其余负端于是也全部接至 $x$，因为在 $x$ 之外没有剩余正端。落在 $x$ 的原端视作零长段。

先算这些端全部到达 $x$ 的总质量，不要求 $a$ 最终的搭档。把 $b$ 以及两表负端至 $x$ 的各段在 $\alpha$ 中一起反向，$\eta$ 不变。新 $\alpha$ 中全部外部标签 $a,b,U,V$ 为正，只有 $x$ 的 $n+m+2$ 个负端，故去掉 $x$ 配对后各外部标签必到 $x$。变换可逆，两边 $x$ 配对求和的权都是一；其余各点按段反向保留配对与阶乘。还原两物理源得到
$$
         a+\sum_j v_j-(m+1)x,\qquad
                       (n+1)x-b-\sum_j u_j,
$$
故所求质量等于 (1) 的两个 $H$ 之积。

回到变换前，记 $d=1+n+m$。在 $x$ 有 $d$ 条入段、$d$ 条出段及 $k$ 条有编号有向回返段。均匀补配时 $d$ 对外部段的配法均匀，故 $a$ 接 $b$ 概率为 $1/d$。给定配法，把 $k$ 条回返段分到 $d$ 条开迹和闭迹余部，长度表在所有弱合成上均匀。事实上每组长度有 $k!$ 种安排，开迹中各自排序，余部任意置换。若分给 $a\to b$ 的回返段有 $r$ 条，$\ell_x$ 则为 $\operatorname{Beta}(1+r,d+k-r)$。混合后它服从 $\operatorname{Beta}(1,d)$。直接把密度乘
$$
       \binom{k-r+d-1}{d-1}\big/\binom{k+d}d
$$
再对 $0\le r\le k$ 相加，得到 $d(1-l)^{d-1}$。搭档的 $1/d$ 恰好消去系数。于是 (1) 成立。

## 入端与出端的混合矩

空表给出 $\mu_{ab}\{\ell_x>0\}=G_{ax}G_{xb}$，条件时间均匀。在这一事件上取给定 $\ell_x=l$ 的条件期望 $\mathbb E_l$，则
$$
 \begin{aligned}
   \mathbb E_l T_{xU}&=(1-l)^n H_{bU}(x)/G_{xb},&
   \mathbb E_l T_{Vx}&=(1-l)^m H_{aV}(x)/G_{ax},\
   \mathbb E_l[T_{xU}T_{Vx}]&=
             \mathbb E_l[T_{xU}]\,\mathbb E_l[T_{Vx}] .             \tag{2}
 \end{aligned}
$$
各式对几乎处处的 $0<l<1$ 成立。这里每表只取一份带荷余图读数。不能把同表的多个插入改为若干 $T$ 的乘积，也不能据此断言两族独立。

允许两端按同一非负窗 $f$ 混合，仍在未归一质量上求和。置 $u_x=G_{xf}$，$H=H_{ff}(x)$，$D_{ij}=G_{ij}-T_{ij}$。由 (2)，在 $x$ 已访且给定时间时
$$
    \mathbb E_l[D_{xf}D_{fx}]
        =\left[u_x-(1-l)H/u_x\right]^2 .
$$
故精确地有
$$
 \boxed{\quad
  \int_{\ell_x>0}D_{xf}D_{fx}\,d\mu_{ff}
        =u_x^4-u_x^2H+H^2/3\ge u_x^4/3 .
       \quad}                                                       \tag{3}
$$
最后用 $0\le H\le u_x^2$，见[同位两端](../../embedding/gram.md#局部读数与尺度)。没有断言被积式逐项非负，也未加入没访问到 $x$ 的部分。

## 单向带荷源的逐阶上界

对固定 $a,b$，还有
$$
        \mathbb E_l T_{xU}
                \le\prod_{j=1}^n \mathbb E_l T_{x u_j},\qquad
        \mathbb E_l T_{Vx}
                \le\prod_{j=1}^m \mathbb E_l T_{v_j x}.             \tag{4}
$$
事实上任意中性背景 $P$ 上有
$$
 C_J(P) C_J(P+2x-u-v)
      \le C_J(P+x-u) C_J(P+x-v).
$$
在[带背景三角式](../../switch/background.md#定理)中取背景 $P+x-u$ 和端点 $u,x,v$ 即得。于是向 $P=x-b$ 逐次添加 $x-u_j$，每一比值至多为尚未添加任何标签时的比值。结合 (2) 即得 (4)。同一证明对给定余图本身也有 $T_{xU}\le\prod_j T_{x u_j}$；它与 (4) 方向相同，所以 (4) 不直接给出单向响应的高矩上界。

例如取 $J$ 的自由盒穷竭和[三维母尺度](stopping.md#三维母尺度)的 $f$，先固定 $R$。设 $G(f,f)=1$，$x\in Q_{R/2}$。以 $a,b$ 均按 $f$ 混合，在已访及给定 $l$ 时，
$$
   \mathbb E_l\frac{T_{xf}}{(1-l)u_x}
       =\mathbb E_l\frac{T_{fx}}{(1-l)u_x}
       =\frac{H_{ff}(x)}{u_x^2}\lesssim b_R/u_R .
$$
右端先取大盒极限；沿[严格幂降](power.md)的母尺度它按正幂趋零。这是完整的带荷余图中，两方向在已访点上的相对响应同时趋零。未说明未访邻域也有同样的衰减。
