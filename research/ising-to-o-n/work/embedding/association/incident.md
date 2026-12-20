# 相接微分边的双流命中下界

沿用[路径余量](ursell-path.md)的零场铁磁 Ising 有限图与测度 $\lambda_{rs}$。具体说，微分边为 $e=xy$，两份电流的源表依次为 $r,s,x,y$ 和空，权除以真空配分平方，并限制并图中 $r,s$ 不连通。记 $C_r,C_s$ 为并图中包含它们的分量，$G_{ij}=\langle\sigma_i\sigma_j\rangle$，$\lambda_{rs}(1)=G'_{rs}$，撇号为增加 $J_e$ 的导数。取 $r\ne s$，另取一点 $a$。

若微分边与 $r$ 相接，则
$$
 \boxed{\quad
 \lambda_{rs}(a\in C_r\cup C_s)
     \ \ge\ \tfrac12 G_{ra}^2\, G'_{rs}
           +(G_{sa}-G_{sr}G_{ra})G'_{ra}.
 \quad}                                                        \tag{1}
$$
第二项由 Griffiths 非负。微分边同时与 $s$ 相接时可交换 $r,s$ 再取较大的下界。系数 $1/2$ 对第一项本身不能统一提高。

## 两个平方和一项余量

对一般的微分边，写 $u=G_{ra},\ g=G_{rs},\ v=G_{sa}$。对两个端点取向 $(x,y)$ 分别取源 $s,y$ 和空的双流，记其中 $s$ 分量为 $T$。权照常除以全图真空配分平方，只保留 $r\notin T$。下文的 $\int$ 表示按这份有限测度积分并将两取向相加。固定 $T$ 后在余图 $M=V\setminus T$ 上置
$$
 D=G_{xr}^{M},\qquad U=G_{ra}^{M},\qquad
 L=G_{xa}^{M}-G_{xr}^{M}G_{ra}^{M}.
$$
涉及已删点的读数取零。这里 $0\le U\le u$，$L\ge0$。有精确公式
$$
 \begin{aligned}
 G'_{rs}&=\int D,\\
 \lambda_{rs}(a\in C_r)&=\int (DU^2+UL),\\
 \lambda_{rs}(a\in C_s)&=\int \big[D(u-U)^2-(u-U)L\big]
                              +(v-gu)G'_{ra}.
 \end{aligned}                                                   \tag{2}
$$

前两式分别是分量分解和余图内的切换。给定 $T$ 后，在 $M$ 上保留源 $r,x$ 和空的双流的质量为 $D$，再保留 $a$ 连到 $r$ 的质量为 $G^M_{ra}G^M_{xa}$。若 $r=x$，两份都是无源，公式仍然成立。

为证第三式，把 $r$ 钉正。全图中 $s,a$ 的截断二点为 $v-gu$。用[非负外场下的边响应公式](ursell-edge.md#非负外场下截断二点的边响应)对它求导，得到
$$
                  (v-gu)'=\int [L-2D(u-U)] .                       \tag{3}
$$
这里可先只在 $r$ 加一处外场，再送至正无穷。全图相对零场的配分比为该场的双曲余弦，余图的比在 $r\notin T$ 时相同，在 $r\in T$ 时为一。因此极限正好只留下上面的积分域。余图内 $x,a$ 的钉正磁化是 $D,U$，截断二点是 $L$。

由[两侧命中的差](response-ratio.md#连接哪一侧的差)，
$$
 \begin{aligned}
 \lambda_{rs}(a\in C_s)-\lambda_{rs}(a\in C_r)
   &= vG'_{ra}-uG'_{sa}\\
   &=(v-gu)G'_{ra}-u^2G'_{rs}-u(v-gu)'.
 \end{aligned}
$$
代入 (3) 及 (2) 的前两式就得第三式。

特别地，若微分边与 $r$ 相接，则 $y=r$ 的取向因 $r\in T$ 消失，$x=r$ 的取向中 $D=1,L=0$。于是两边的命中质量之和精确等于
$$
             \tfrac12 u^2 G'_{rs}
              +2\int (U-u/2)^2+(v-gu)G'_{ra}.
$$
这就证明 (1)。一般情形也有
$$
 \lambda_{rs}(a\in C_r\cup C_s)-\tfrac12 u^2 G'_{rs}
  = (v-gu)G'_{ra}+\int\big[2D(U-u/2)^2+(2U-u)L\big].                \tag{4}
$$
因此只需处理 $U<u/2$ 时余图内的钉正截断二点 $L$。例如若对每个保留下来的 $T$，余图中 $x$ 到 $a$ 的每条正耦合路都经过 $r$，则钉住 $r$ 后二者独立，$L=0$，结论仍成立。这里未判定 (4) 对任意图的符号。

## 系数

取三角形 $r,s,a$，令微分边 $e=rs$，$\tanh J_{rs}=t$，$\tanh J_{ra}=\tanh J_{sa}=b$。此时 $\lambda_{rs}$ 是限制 $r,s$ 不连通的双真空。直边没有副本，另两边在两份电流中重数均为偶数，且至多有一条边出现。计入各边的 $\cosh^2 J$ 权就得
$$
 \frac{\lambda_{rs}(a\in C_r\cup C_s)}{G'_{rs}}
       =\frac{2b^2}{1+b^2},\qquad
 G_{ra}=\frac{b(1+t)}{1+tb^2}.
$$
前式除以 $G_{ra}^2$，先送 $t\uparrow1$ 再送 $b\downarrow0$，得到 $1/2$。

## 四点应用

在四个不同标号 $o,g,j,k$ 中，若微分边与 $o$ 相接，取 $r=o,\ a=g$，分别令 $s=j,k$。将 (1) 代入[四点路径余量式 (5)](ursell-path.md#两个带标号的分量)，有
$$
 -U'(o,g,j,k)\ge \tfrac14 G_{og}^2
        (G_{gk} G'_{oj}+G_{gj} G'_{ok}).
$$
此处 $U$ 是四阶 Ursell 函数。若微分边本身是 $og$，还可同时使用 $r=g,\ a=o$ 得到另两项，总和给出
$\tfrac14 G_{og}^2(G_{oj}G_{gk}+G_{ok}G_{gj})'$。对一般微分边，仅用相接的结论还不能同时处理四条交叉响应。
