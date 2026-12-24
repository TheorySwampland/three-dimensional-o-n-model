# 有限荷端的相对分流迫使真实时间增加

**研究推导，待复核。** 先用有限零场铁磁单位球面图，固定有限整数 $N\ge3$。用[两窗角流](../replica/ward.md)的规范。记 $z=s^1+\mathrm i s^2$，$P,W$ 为非负窗，$k\ge2$ 为固定整数，
$$
  A=\frac{\langle z_P^k\bar z_W^k\rangle}{k!}>0,\qquad
  \lambda(I)=\frac{\langle z_P^k\bar z_I\bar z_W^{\,k-1}\rangle}{k!\,A}.
$$
将非负窗的列表 $L=(p_1,\ldots,p_m)$ 写作标号的乘积，定义
$$
   M(L)=\left\langle\prod_{j=1}^m z_{p_j} e^{\bar z_W}\right\rangle
        =\frac1{m!}\left\langle\prod_{j=1}^m z_{p_j}\bar z_W^m\right\rangle .
$$
例如 $M(\varnothing)=1,M(P^k)=A$。在[指定普通桥](../traceaxis/active.md#普通链的绝对时间)的实际时间规范下，$\Pi$ 是 $k$ 条指定 $P\to W$ 臂的共同未归一测度，$\|\Pi\|=A$。用 $T_i^1$ 表第一条臂在 $i$ 的实际时间。

## 一枚真点的交错

取 $I=\delta_i$。有
$$
 \boxed{\qquad
     2 M(P^k,I)\int T_i^1\,d\Pi
             \ \ge\ A\,\lambda(I)\,M(P^k,I^2).
             \qquad}                                                 \tag{1}
$$
这一步不限于 $k\le4$。证明先用连通图和非零窗。取 $\xi=2(e_1+\mathrm i e_3)$，它与 $z,\bar z$ 对应的两种零向量各有双线性内积二，本身也是零向量。置
$$
       F_j(v)=\big\langle z_P^k(\xi\cdot s_i)^j
                                       e^{-\mathrm i v\bar z_W}\big\rangle,
                                   \qquad j=0,1,2 .
$$
除去总相位后，相邻两项的实根交错。确实按[共用纵轴的稳定性](../replica/hit.md#三个共用纵向的零方向)，先给三种方向各加独立的 $-\mathrm i$ 倍源，在 $P$ 处微分 $k$ 次后特化到零，再在 $I$ 处微分 $j$ 次后特化到零。相邻项之比即实轴特化的对数导数，相邻多项式的实根交错，允许共同零点。等价地，在实稳定逼近中取比，将上半平面映入闭下半平面后取极限。各 $F_j$ 只有有限次，因为 $W$ 上的标签互不自接。

记 $M_j=M(P^k,I^j)$ 及 $J=\int T_i^1\,d\Pi$，则
$$
 \begin{aligned}
     F_1(v)&=(-\mathrm i v)^{k-1}
                       \big(k A\lambda(I)- v^2 M_1\big),\\
     F_2(v)&=(-\mathrm i v)^{k-2}
           \left(\frac{\langle z_P^k\bar z_I^2\bar z_W^{k-2}\rangle}
                                   {(k-2)!}
                              - 2k v^2 J+v^4 M_2\right).
 \end{aligned}                                                       \tag{2}
$$
最高次项中固定标号都接 $W$，可把 $\xi$ 换成 $z$。最低次项中 $\xi$ 只接 $P$，可换成 $\bar z$。在 $F_2$ 中间项里，一枚 $\xi$ 接 $P$、另一枚接 $W$。两段合并即一条带时间标记的臂，两枚 $\xi$ 有两种编号，$k$ 枚 $P$ 中可任选一枚。各指定桥的颜色因子已是 $V$ 规范，$W$ 的 $k!$ 种排列抵消指数中的阶乘。这给出 (2)。

按 (2) 写 $F_2$ 的四个非零根为 $\pm\sqrt{\alpha},\pm\sqrt{\beta}$，其中 $0<\alpha\le\beta$。交错给 $\alpha\le k A\lambda(I)/M_1\le\beta$，于是
$2kJ/M_2=\alpha+\beta\ge kA\lambda(I)/M_1$，即 (1)。不连通图可用连续性。

## 多组双标记与额外 $k$ 根

取 $n>k$ 个非负窗 $I_j$。给 $0<c\le1$ 及固定 $C\ge1$，假设
$$
 \begin{aligned}
   &M(I_j)\le C,\qquad M(I_j^2)\le Cc,\qquad
     M(I_1^2,\ldots,I_n^2)\ge c^n/C .
 \end{aligned}                                                       \tag{3}
$$
则在 $M(P^k,I_j)>0$ 的位置中，至少有一处
$$
 \boxed{\qquad
      \frac{M(P^k,I_j^2)}{M(P^k,I_j)}
                     \ge c/C',\qquad C'=C'(C,k,n).
       \qquad}                                                       \tag{4}
$$
这里用连通图和非零窗陈述。更一般地，在有零权时，可仅计入 $M(P^k,I_j)>0$ 的位置，下述论证不变。

取实变量 $x,t$，并令
$$
 \begin{aligned}
   Z(x,\mathbf u)&=\left\langle
              \exp(x z_P+\textstyle\sum_{j=1}^n u_j z_{I_j}
                                                   +\bar z_W)\right\rangle,\\
   B_l(t)&=\left.\partial_x^l \prod_{j=1}^n(1+t\partial_{u_j})^2
                                       Z(x,\mathbf u)\right|_{x=\mathbf u=0}.
 \end{aligned}
$$
对 $t>0$ 有
$$
               t B_k'(t)/B_k(t)\ge t B_0'(t)/B_0(t)-k.             \tag{5}
$$
由[平面荷的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)，$Z$ 有非负系数实稳定逼近。对实稳定多项式作 $B\mapsto B+t\partial_u B$，$t$ 先取一个独立变量，仍保持实稳定。确实各参数在上半平面时，$\partial_u B/B$ 的虚部非正，不能等于 $-1/t$。重复后将新变量都合成 $t$，再在实轴特化、取极限。$B_l$ 是次数至多 $2n$ 的实多项式，系数非负，$B_l(0)=M(P^l)>0$。连续两行按同一对数导数论证有根交错。沿负半轴从零向左，消去共同根后先遇前一行的根。对任一 $t>0$，$t B_l'/B_l$ 就是对该行所有根 $-a$ 求和 $t/(t+a)$，故每步下降至多一，得到 (5)。

把 $B_l(t)$ 的每一项视为下列正权，以其和归一，$m_j$ 只取 $0,1,2$，
$$
     M(P^l,I_1^{m_1},\ldots,I_n^{m_n})
                \prod_{j=1}^n\binom2{m_j}t^{m_j}.
$$
$tB_l'/B_l$ 是 $\sum_j m_j$ 的均值。令 $t=K/c$，其中 $K\ge1$。在第零行，全取二的份额至少 $c^nt^{2n}/C$。每个非满项都至多为这下界的 $C_{n,C}/K$ 倍。事实上用[同号逐组上界](../reconnect/pin.md#钉点后的同号源)把各组分开，相对 $ct^2$，取一次只付 $2C/(ct)$，不取付 $1/(ct^2)$。故可先选 $K=K(C,n,k)$ 使第零行的总次数均值至少 $2n-(n-k)/2$。

由 (5)，在第 $k$ 行至少有一个 $j$ 满足
$$
           \Pr_k(m_j=2)\ \ge\ \mathbb E_k m_j-1
                                      \ \ge\ (n-k)/(2n).
$$
另一面，固定其余标记，只把 $m_j=1$ 改为 $m_j=2$。由同号 Rayleigh，保留的其它标记只会减小追加一枚 $I_j$ 的比值。故
$$
       \Pr_k(m_j=2)
          \le \frac t2\frac{M(P^k,I_j^2)}{M(P^k,I_j)}\Pr_k(m_j=1).
$$
若 $M(P^k,I_j)=0$，含 $I_j$ 的所有权均为零，这样的位置不能满足上式之前的正下界。代入 $t$ 得到 (4)。

## 晶格轨道

在三维最近邻模型的偶周期图或其保持带号坐标置换对称的极限中取 $P=\delta_0$，要求 $W$ 对带号坐标置换不变。取固定 $0<a<b<\infty$，$a r\le|i|\le b r$。该点轨道中能选出六个点 $i_1,\ldots,i_6$，两两距离至少 $\delta r$，其中 $\delta>0$ 只依赖 $a,b$。事实上每个非零实向量均有至少六个不同的带号坐标置换像。取所有六元选择的最小互距的最大值，它在紧环带内是正的连续函数，故有严格正下界。

若 (3) 对每个所选六元组的 $I_j=\delta_{i_j}$ 一致成立，则对 $2\le k\le4$，
$$
 \boxed{\qquad
         \int T_i^1\,\frac{d\Pi}A
                         \ \ge\ c\,\lambda(\delta_i)/C'' .
       \qquad}                                                       \tag{6}
$$
确实同一轨道的 (4) 左边完全相同，故选出一处后即可用于原来的 $i$。代入 (1) 即得。各尺度先取热力学极限时，涉及的全是固定阶磁矩，假设与证明同样适用。

特别对[两窗角流](../replica/ward.md#两个半径)的壳形 $h_r$，若 (3) 的 $c=c_r=b_r/(\sqrt2 g_r)$，且 $g_r\asymp r^{-1}$，则
$$
       \lambda(h_r)\ \lesssim\
              \int \frac{\sum_{a r\le|i|\le b r} T_i^1}{r^3 b_r}
                                                    \frac{d\Pi}A .   \tag{7}
$$
这里只用 $h_r(i)\lesssim r^{-2}$ 及 (6)。这是对每个真点先比较再求和，不要求 $\lambda(\delta_i)$ 在体积平均下预先一致可积。应用仍须验证 (3) 中六个分离二荷的共同下界。
