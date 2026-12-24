# 三端系数的三阶子式与两个真二荷标记

**研究推导，待复核。** 任意有限零场 XY 铁磁图，单位圆自旋 $z_j$，耦合 $J_{ij}\ge0$。记
$$
 G_{ab}=\langle z_a\bar z_b\rangle,\qquad
 K_{ab}=\langle z_a^2\bar z_b^2\rangle,\qquad
 A_x(f,h)=\langle\bar z_x^2 z_f z_h\rangle,\quad z_f=\sum_i f_i z_i .
$$
下标中的点也代指其单位质量。以下容许 $f,h$ 为非负实窗，只有特别注明时允许带号。

## 三端比较

固定不同两点 $x,y$，写 $g=G_{xy},\,k=K_{xy}$。则
$$
 \boxed{\quad
    g(1-k)G_{fx}\ \ge\
       (g^2-k)G_{fy}+(1-g^2)A_x(f,y).
 \quad}                                                             \tag{1}
$$
等价地，将 $x$ 钉在实轴正向，写 $X=\operatorname{Re}z,\ Y=\operatorname{Im}z$。此时
$$
  \operatorname{Cov}(X_f,X_y)\langle Y_y^2\rangle
      \le \operatorname{Var}(X_y)\langle Y_fY_y\rangle .
$$
用 $\langle Y_fY_y\rangle=(G_{fy}-A_x(f,y))/2$ 和 $\langle X_f\rangle=G_{fx}$ 即可核对。

更一般地，整数 $j$ 上取
$$
      b_j=\langle(z_x\bar z_y)^j\rangle,\qquad
      c_j=\langle z_f\bar z_x(z_x\bar z_y)^j\rangle.
$$
则三行 $b_j,c_j,b_{j-1}$ 按任意三列递增顺序取的行列式非负。相邻两行的任意二阶子式也非负。取 $j=-1,0,1$ 即
$$
             \det\begin{pmatrix}
               g & 1 & g\\
               A_x(f,y)& G_{fx}&G_{fy}\\
               k & g & 1
             \end{pmatrix}\ge0,
$$
这就是 (1)。二阶子式特别给出 $G_{fx}\ge g G_{fy}$ 与 $G_{fy}\ge g G_{fx}$。同法还给出
$$
                A_y(f,h)\ge k A_x(f,h),\qquad
                A_x(f,h)\ge k A_y(f,h).                            \tag{2}
$$

### 实稳定逼近

可以先给所有点对严格正耦合，最后取连续极限。由线性只须处理确定的端点。把每条边 $ij$ 的指数权替换成
$$
       \left[\frac{(z_i+\lambda z_j)(z_j+\lambda z_i)}
                          {z_i z_j}\right]^m,\qquad
                         \lambda=\frac{J_{ij}}{2m}.
$$
圆周上一致趋于原边权。分子乘积是实稳定多项式，即各自变量都在开上半平面时不为零。令 $D_i$ 为点 $i$ 分母中的次数。置 $z_x=1,\ z_y=t$，其余变量全部提取 $D_i$ 次系数，最后乘 $t^{-D_y}$，所得 Laurent 多项式记为 $B(t)$。其 $j$ 次系数就是未归一的 $b_j$ 逼近。的确共同旋转可把 $z_x$ 固定为一，最后对 $z_y$ 的积分正好提取该系数。

插入 $z_f\bar z_x$ 后所得多项式记 $C(t)$。若端点为 $x$ 或 $y$，便是 $B$ 或 $tB$。否则将该端点 $i$ 的提取次数减一。实稳定性在取实边值、偏导和提取指定次数后保持，允许得到零多项式。这分别由 Hurwitz、单变量导数的零点凸包性质及在零点取值给出。此处取 $m$ 足够大，所需的有限个系数为正，可只沿直连 $x$ 的边移送所需的有限份数。因此约去共同的 Laurent 移位后，$B,C$ 皆只有非正实根。

同时 $C/B$ 将上半平面映入闭上半平面。事实上在变量 $s=z_i$ 先只作 $D_i-1$ 阶偏导，其他变量按原来提取，记所得二元多项式为 $P(s,t)$。对 $\operatorname{Im}t>0$，$P$ 的 $s$ 根均在闭下半平面。故
$$
              \frac{\partial_s P(0,t)}{P(0,t)}
                           =D_i\frac{B(t)}{C(t)}
$$
虚部非正。于是有部分分式
$$
           \frac{C(t)}{B(t)}
                  =a+bt+\sum_{r>0}u_r\frac{t}{t+r},
                 \qquad a,b,u_r\ge0 .                             \tag{3}
$$
为说明符号，由上半平面映射性质，每个实极点只能是一阶且留数为负，最高多项式次数至多一且一次项非负，否则考察半圆上的幅角就会变号。因正实轴上比值非负，零点不可能是极点，常数 $a$ 是零处的值。即得 (3)。

### 用系数行计算

任意只有非正实根且系数非负的多项式 $D$，令第 $i$ 行为 $t^iD(t)$ 的系数，则其所有递增行列的子式非负。确实对一次因子这是双对角矩阵，乘积用 Cauchy–Binet，另允许整体平移。现在三行 $B,C,tB$ 的子式对中行线性。由 (3) 仅须考虑 $C=tD,\ D=B/(t+r)$，此时
$$
          \det[B,tD,tB]=r\det[D,tD,t^2D]\ge0
$$
在每个三列选择上成立。相邻两行的二阶子式同理。这证明三端比较。

对两次插入 $z_f\bar z_x,z_h\bar z_x$，每步均可把相应端点的提取次数降低一，允许同址。每步新系数除以旧系数随 $j$ 不减，这是相邻两行的二阶子式。故两次插入和未插入的系数比亦不减。取 $0,2$ 两列，归一后即得 $A_y(f,h)\ge k A_x(f,h)$，交换 $x,y$ 得另一式。最后送 $m$ 趋于无穷，退去多加的正耦合。

## 两标记的秩一式

对 $f\ge0$ 任意，令 $Q=h_x z_x^2+h_y z_y^2$，$h_x,h_y$ 为任意带号实数。则
$$
             \boxed{\qquad
           \langle\bar Q z_f^2\rangle^2
                    \le G_{ff}^2\langle |Q|^2\rangle .
                         \qquad}                                   \tag{4}
$$
先取 $h_x,h_y\ge0$。定义
$$
 \begin{gathered}
   u=\frac{G_{fx}-gG_{fy}}{1-g^2},\qquad
   v=\frac{G_{fy}-gG_{fx}}{1-g^2},\qquad
   p=u\delta_x+v\delta_y .
 \end{gathered}
$$
由二阶子式 $u,v\ge0$。这是 $G$ 内积下向两端的正交投影，故 $G_{pp}\le G_{ff}$。

实双线性型 $C_x=G_{\cdot x}\otimes G_{\cdot x}-A_x$ 半正定。确实在[开迹 Gram 式](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)的 $L_{xx}$ 中代入 $l-G_{lx}\delta_x$，得到 $C_x(l,l)/2\ge0$。于是 $g^2-k=C_x(y,y)\ge0$。由 (1)
$$
        C_x(f,y)\ge(g^2-k)v,\qquad
        C_x(f,f)\ge(g^2-k)v^2.
$$
第二式用 Cauchy，$g^2=k$ 时直接用半正定。故
$$
     A_x(f,f)\le G_{fx}^2-(g^2-k)v^2=A_x(p,p),\qquad
     A_y(f,f)\le A_y(p,p).
$$
两项非负，因而只需处理 $p$。此时只涉及两点边缘，边角差关于零对称，$0\le g,k<1$，[树上证明 (2)](tree.md#结论)对该边缘直接适用。$gk=0$ 时可先加正耦合再取极限。于是 (4) 得证。

在二荷协方差矩阵 $\left(\begin{smallmatrix}1&k\\k&1\end{smallmatrix}\right)$ 下，最优标记系数可取
$$
       (h_x,h_y)=(A_x(f,f)-k A_y(f,f),\
                       A_y(f,f)-k A_x(f,f)).
$$
这两个数由 (2) 都非负，故任意实标记也适用。(4) 尚未覆盖标记点数随磁窗增长的检验。

## 两次插入的三阶子式

还可得任意非负 $f,h$ 的四点下界
$$
    \boxed{\qquad
      \langle z_f z_h\bar z_x\bar z_y\rangle
              \ \ge\ \frac{g}{1+k}\big[A_x(f,h)+A_y(f,h)\big].
          \qquad}                                                   \tag{5}
$$
因 $\langle z_x z_y\bar z_x^2\rangle=\langle z_x z_y\bar z_y^2\rangle=g$，这表示 $z_x z_y$ 减去向 $z_x^2,z_y^2$ 的正交投影后，与任意一对同号腿的内积非负。

先取确定端点，令 $C_1,C_2$ 为上述一次、两次插入的 Laurent 多项式。由于每步只改变一个提取次数，或引入因子 $1,t$，两个比 $C_1/B,C_2/C_1$ 都有 (3) 的形式。特别地 $B/C_1$ 在上半平面虚部非正，在正实轴上非负，故可写为 $1,1/t,1/(t+r)$ 的非负线性组合，其中 $r>0$，每个有限负极点都是 $C_1$ 的根。

下证三行 $B,C_2,t^2B$ 的系数表中所有三阶子式非负。每一行分别以 $C_1$ 为公因子，把比值按部分分式展开，三行可分别选不同项。只须处理
$$
              \frac{C_1}{t+r},\qquad
              \frac{t C_1}{t+s},\qquad
              \frac{t^2 C_1}{t+p}.
$$
若出现 $1/t$、常数或一次项，允许相应极点参数趋于零或无穷。严格地，可先给 $C_1$ 每个这样的端点各补一个 $(t+\epsilon)/t$ 或 $(1+\epsilon t)$ 因子，另在分式前乘适当正常数，使三行都逐系数趋于所选项。故只需参数严格正且负参数全是 $C_1$ 根的情形。

若三参数互异，从 $C_1$ 除去三个一次因子，所得仍有全非正实根。只须检查
$$
   (t+s)(t+p),\qquad t(t+r)(t+p),\qquad t^2(t+r)(t+s)
$$
的三行系数表，乘回公因子时再用 Cauchy–Binet。两相邻行的二阶子式非负，可先去掉共同的一次因子；两行剩下的一次因子相差一个单项式移位。若选第零列或第四列，按该列展开即可。其余只须看第一至第三列，行列式为
$$
       (s+p)(r+p)(r+s)-rp(r+s)-rs(s+p)
                  =p^2r+p^2s+ps^2+r^2s\ge0 .
$$
若参数有重合，只需除去每个不同的一次因子一遍。三行的支撑分别在 $[0,1],[1,2],[2,3]$，按递增列号选择的三阶行列式中非零排列只能是顺序排列。这就证明了所需符号。

取第零、一、二列并退去逼近，用 $F=\langle z_f z_h\bar z_x\bar z_y\rangle$，得到
$$
     0\le\det\begin{pmatrix}
          1&g&k\\ A_x(f,h)&F&A_y(f,h)\\ k&g&1
        \end{pmatrix}
       =(1-k)\big[(1+k)F-g(A_x(f,h)+A_y(f,h))\big].
$$
由线性即得 (5)。
