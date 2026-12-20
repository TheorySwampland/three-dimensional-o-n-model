# 固定配对的收缩比较

取[双流测度](ursell-path.md#两个带标号的分量) $\lambda_{rs}$，微分边为 $xy$，先假设 $r,s,x,y$ 互异。对给定的一个取向，保留 $r,x$ 在同一分量 $S$，$s,y$ 在另一分量 $T$。记该有限测度为 $\nu$，其质量为 $D$。对任意标号 $a$，记
$$
    A=\nu(a\in S),\qquad B=\nu(a\in T),\qquad
    m=\mathbb E[\sigma_a\mid \sigma_r=\sigma_x=\sigma_s=\sigma_y=+1].
$$
以下给两条估计。第一条允许 $s,y$ 或 $r,x$ 这一对有给定强度的直接边，第二条不要求这一条件。

* 若同一分量中的任一标号对有直接边，记该边的 $\tanh J$ 为 $h$。则
  $$
              A+B\ge \frac{2h}{(1+h)^2}m^2 D .                       \tag{1}
  $$
* 对任意耦合，令 $V=-U(r,x,s,y)$ 为全图四点 Ursell 函数的相反数。则
  $$
             A+B\ge \tfrac12 m^2 D-\tfrac12 V.                        \tag{2}
  $$
  特别地，将两取向相加后得到
  $$
             \lambda_{rs}(a\in C_r\cup C_s)
                       \ge\tfrac12 m^2 G'_{rs}-V.                     \tag{3}
  $$
  若 $V\le(1-\epsilon)m^2 G'_{rs}/2$，右侧至少为 $\epsilon m^2 G'_{rs}/2$。

## 余图权重

用源 $r,x$ 和空的双流先定 $S$，权除以全图真空配分平方。只保留 $s,y\notin S$，用 $\int$ 表示该有限测度。写
$$
   \ell=G_{sy}^{\bar S},\quad b=G_{sa}^{\bar S},\quad c=G_{ya}^{\bar S},
   \quad I=\mathbf1_{\{a\in S\}}.
$$
已删点的读数取零。固定 $S$ 后，余图中源 $s,y$ 和空的双流质量为 $\ell$，其中 $a$ 连到 $s$ 的质量由切换为 $bc$。故
$$
                D=\int\ell,\qquad A=\int I\ell,\qquad B=\int bc.      \tag{4}
$$
把 $s,y$ 合为一点 $p$，保留其余端点。考虑合并图上源 $r,x$ 和空的双流，要求 $r,p$ 不通。这正是[三点全钉不等式](triple-pin.md)的情况，取该文的分离点为 $p$，另两点为 $r,x$。该双流可在 $p,r$ 之间用强度零的边作微分。三点同向固定的磁化恰好为 $m$。

合并图在原图的余图配分中插入 $1+\sigma_s\sigma_y$，配分比为 $1+\ell$，双流需要它的平方。余图内合并点到 $a$ 的相关为 $(b+c)/(1+\ell)$，由固定 $s=y$ 时的条件期望得到。这里 $s=y$ 指两处自旋值相同。原来 $s,y$ 间的边在合并后成为常数因子，保留在配分中不影响相关。因此忽略只依赖全图的公共正规化因子，合并图的总质量与两侧命中质量分别为
$$
      D_0=\int(1+\ell)^2,\qquad A_0=\int I(1+\ell)^2,\qquad
      B_0=\int(b+c)^2 .
$$
也可直接在 $S$ 内固定两份重数。合并只改变余图的两份配分，对 $S$ 内的重数权以及跨出 $S$ 的零重数要求无影响。故
$$
                    A_0+B_0\ge\tfrac12 m^2 D_0.                    \tag{5}
$$

## 比较

置 $f(t)=t/(1+t)^2$，它在 $[0,1]$ 上非减。由 Griffiths，$b\ge\ell c,\ c\ge\ell b$。于是
$$
       (1+\ell)^2bc-\ell(b+c)^2=(b-\ell c)(c-\ell b)\ge0 .
$$
取 $R=I(1+\ell)^2+(b+c)^2$。当 $I=1$ 时 $b=c=0$，当 $I=0$ 时合并点的二点函数至多为一。因此
$$
     0\le R\le(1+\ell)^2,\qquad
     A+B\ge\int f(\ell)R,\quad A_0+B_0=\int R .                      \tag{6}
$$
若 $s,y$ 有直接边，则 $\ell\ge h$。由 $D\le D_0/4$ 与 (5)、(6) 即得 (1)。同理，若对积分中的所有余图都有同一个下界 $\ell\ge h$，(1) 仍适用。交换两个分量即可处理 $r,x$ 有直接边的情形。

对 (2)，记 $g=G_{sy}$，故 $\ell\le g$。由 (6)，
$$
 \begin{aligned}
 A+B
   &\ge f(g)(A_0+B_0)-\int [f(g)-f(\ell)](1+\ell)^2\\
   &\ge \tfrac12 m^2D-\int\frac{(g-\ell)(1-g\ell)}{(1+g)^2}.
 \end{aligned}
$$
其中用了 $D\le f(g) D_0$。将末项积分上界为 $\int(g-\ell)$，并补回 $S$ 含 $s$ 或 $y$ 的情形，此时约定 $\ell=0$。因此误差至多 $G_{rx}G_{sy}-D$。而由双流切换，$G_{rx}G_{sy}$ 等于 $D$ 加上四标号全部连通的质量，后者正是 $V/2$。由此得 (2)。也可以保留稍小的误差 $V/[2(1+g)^2]$，并在 $G_{rx},G_{sy}$ 中选较大的作为 $g$。

(1) 的直接边须在当前取向的同一分量内。跨分量的边在限制事件中必无副本。(2) 的误差在强连通时可能超过主项，所以这两条估计尚未给出任意图上无误差的四端命中下界。
