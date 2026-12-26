# 从双流横向桥把窗平均响应传到一枚好点

**研究推导，待复核。** [双流横向桥](bridge.md)允许在任意两腿之间插入自环探针。用其一阶下界和二阶上界，在纵场足够弱、削弱只损失小量体窗方差时，将窗平均响应传到每一枚好点。外端任意。在零场还可从一枚窗的两侧响应下界两外端之间的核，两个外端都不要求有好行。证明只用二点核在窗上的平方可积性，不另需四阶磁亏损。

## 有限图自环

用[横向桥](bridge.md#定义)的 $G,K,m$，令 $B(i,j)=2G(i,j)+m_i m_j$。给定 $w_i\ge0$，记
$$
 \begin{aligned}
    U_{xy}&=\sum_i w_i K(x,i)K(y,i),\qquad H=\sum_i w_i m_i^2,\\
    V&=\sum_{ij} w_i w_j B(i,j)^2,\\
    R_{xy}&=\sum_{ij}w_i w_j K(y,i)B(i,j)G(x,j).
 \end{aligned}
$$
则有绝对常数 $C$ 使
$$
    \boxed{\quad
       (U_{xy}-H K(x,y))_+^2
          \le C K(x,y)\,[K(x,y)V+R_{xy}].
    \quad}                                                           \tag{1}
$$
$x,y$ 可各自是任意非负权。$R_{xy}$ 也可换成 $R_{yx}$。

证明时在各点加一条自环，耦合 $t w_i$。每条自环的两枚半边分别编号，在 $A$ 展开中保留从第一半向第二半及反向两项，各有系数 $t w_i/2$。两项虽然都是 $|z_i|^2$ 的倍数，但当切开一个副本时会形成两枚有区别的标签。该作用是常数，所有归一物理矩不变。[切口证明](bridge.md#已指定终点时的下界)只要求副本和半边有标签，故 (2)、(3) 也适用于这些自环，尽管原普通图不带自环。

记 $L$ 为桥使用全部自环副本之数。一次切开给
$$
             \mu_{xy}(L)\ge 2t(U_{xy}-H K(x,y)).
$$
二次切开时用[交替取色 (3)](bridge.md#多次切口的交替取色)中 $k=2$ 的版本。两枚 $\mathcal X$ 标签在两条自环上各一枚，故给 $B(i,j)$。四枚 $\mathcal Y$ 标签中，若 $y$ 配到 $x$，另两枚给 $G(i,j)$，若 $y$ 配到 $i$，另两枚给 $G(x,j)$，反之同理。这里保留该证明中第一条横向路抽出后，剩余横向对的零场上界 $G$。故
$$
        \mu_{xy}(L(L-1))\le C t^2 [ K(x,y)V+R_{xy}].
$$
正反次序的因子二归入 $C$。由 $\mu_{xy}(L)^2\le K(x,y)\mu_{xy}(L^2)$，可知固定有限图、固定权时 $\mu_{xy}(L)=O(1+t)$。代入一次下界，除以 $t^2$ 后送 $t\to\infty$ 即得 (1)。端权版本在这几式中把测度作相应的非负混合即可。

## 三维窗

取三维零场 $\beta_\chi$ 自由 XY，假定[非零全格距极限](../normalization.md)。记全格单分量二点为 $G_\infty$，$a_s^2=G_\infty(0,se_1)$。由[严格端点](../endpoint/strict.md)，$a_s$ 正则变化，指数 $-\Delta$，$1/2<\Delta<3/4$。在有限子图及任意振幅削弱、任意非负纵场 $h$ 下，取边长 $s$ 的体窗 $Q$，均匀概率为 $f_0$。假设
$$
 \max_{i\in Q}m_i\le\epsilon a_s,\qquad
 (G_\infty-G)(f_0,f_0)\le\epsilon a_s^2 .
$$
令
$$
 Q'=\{x\in Q:(G_\infty-G)(x,f_0)\le\sqrt\epsilon\,a_s^2\},
             \qquad f=f_0|_{Q'}/f_0(Q').
$$
这里 $G$ 是同一削弱图的零场核。若 $\epsilon$ 足够小，则对充分大的 $s$，
$$
   \boxed{\quad
         K(x,y)\ge c K(f,y)\qquad(x\in Q',\ y\text{ 任意}).
   \quad}                                                            \tag{2}
$$
特别可取 $y=h$，得 $m_x\ge c m_f$。此式只给单点下界，没有假定 $y$ 到此窗的距离。

先说明所用的两条核估计。存在 $b>0,C<\infty$，满足
$$
   G_\infty(i,j)\ge 2b a_s^2\quad(i,j\in Q),\qquad
   \sup_{i\in Q}\sum_{j\in Q} f_0(j)B(i,j)^2\le C a_s^4 .
$$
第一式用全格二点的轴向比较和正则变化。第二式因 $G\le G_\infty$，可取 $2\Delta<\alpha<3/2$，用 $G_\infty(i,j)\le C a_s^2(s/(1+|i-j|))^\alpha$ 并逐壳求和，见[体积窗输入](../arm/power.md#每个小窗上的输入)。又有 $G(i,j)-K(i,j)\le m_i m_j/2$，见[正场横向核下界](../arm/vacuum.md#记号与抽路)。故 $Q'$ 占比至少 $1-\sqrt\epsilon$，对每个 $x\in Q'$，
$$
        E_x=\{i\in Q':K(x,i)\ge b a_s^2\}
$$
在 $Q$ 中占比至少 $1-C_b\sqrt\epsilon$。

在 (1) 取 $w=f_0|_{E_x}$，记 $k=K(x,y)$，$l=K(w,y)$。有
$$
    U_{xy}\ge b a_s^2 l,\quad H\le\epsilon^2 a_s^2,\quad
    V\le C a_s^4,\quad R_{xy}\le C a_s^4 l .
$$
末式先对 $j$ 求和，用 $B(i,\cdot)$ 与 $G(x,\cdot)$ 的二次均值上界。于是 $(b l-\epsilon^2 k)_+^2\le C k(k+l)$，即
$$
                K(x,y)\ge c\sum_{i\in E_x} f_0(i)K(i,y).
$$
对每个 $i\in E_x$ 再用同一式。因 $K$ 对称，对每个 $z\in Q'$，两次求和中 $K(z,y)$ 的系数至少为 $c^2 f_0(z)f_0(E_x\cap E_z)\ge c^2 f_0(z)/2$。这就给出 (2)，第二次求和避免了对响应在少数点上集中的额外假设。

## 通过一枚窗连接两端

在上面同一条件下，进一步有
$$
 \boxed{\quad
 K(x,y)\ \ge\
 c\,\frac{K(x,f)K(f,y)}{a_s^2}
       \max\!\left\{\frac{K(x,f)}{G(x,f)},\,
                     \frac{K(f,y)}{G(f,y)}\right\}.
 \quad}                                                               \tag{3}
$$
$x,y$ 为任意非负权，分母为零的比值取零。特别在 $h=0$ 时，两个比值同时为一或右边为零。

置 $A=K(x,f)$，$A_0=G(x,f)$，$D=K(y,f)$，假设 $AD>0$。取
$$
       w=f|_{\{i:G(x,i)\le 2A_0\}} .
$$
该权总质量至少为一半。在其支撑上由 (2)，$K(x,i)\ge cA$，$K(y,i)\ge cD$。所以
$$
   U_{xy}\ge c' A D,\qquad
   R_{xy}\le C A_0 a_s^2 D .
$$
后式先用 $G(x,j)\le 2 A_0$，再用 $B(i,\cdot)$ 的行和。$V,H$ 仍有上一节上界。在 (1) 中若 $a_s^2K(x,y)$ 已不小于 $AD$ 的固定小倍，则所需结果已得。否则移去 $H$ 项、吸收 $K(x,y)^2V$ 项，得到 $(AD)^2\le C K(x,y) A_0 a_s^2 D$。调换 $x,y$ 即得 (3)。

在[真实路径的余图](entrance.md#体窗裁剪后允许任意非负入口)上，(3) 有一个多尺度用法。以 $F$ 表边长 $s$ 的大窗，以 $f_r$ 表边长 $r\le s$ 的任一满足上述方差条件的裁剪小窗。若余图零场下 $G(F,f_r)\ge b a_s^2$，则所有点 $z$ 同时满足
$$
           \frac{G(z,f_r)}{a_r^2}
                 \le C_b\,\frac{G(z,F)}{a_s^2}.                     \tag{4}
$$
特别当外邻点对大窗响应很低时，它对所有仍看得见大窗的小窗也必须低响应。这里不需要在 $z$ 处保留任何二点行和或振幅下界。若一片小窗本身已被削弱到不能使用 (2)，或 $G(F,f_r)$ 同时很小，(4) 还不能将低响应继续传入。
