# 指定两端的过点权在星伸缩下的空间平均

研究推导，待复核。固定有限 $N\ge2$，三维最近邻零场偶周期极限 $\pi$，$\beta\in\mathcal D_N$，逆温限制在给定正紧区间内。端点 $a,b$ 任意，允许相同。取 $z=X+\mathrm iY$，
$$
 \begin{gathered}
        G_{ab}=\pi(s_a\cdot s_b),\quad g=G_{0,e_1},\quad
                   u_2=\frac8{N(N+2)},\\
        H_i=\pi(z_i^2\bar z_a\bar z_b)/u_2,\qquad
        A_{ij}=\pi(z_i z_j\bar z_a\bar z_b)/u_2 .
 \end{gathered}
$$
在有限周期中 $H_i/G_{ab}$ 为[实际开迹的命中概率](share.md#以开迹的不同访问点为权)。记 $\delta_i$ 为把接触 $i$ 的六条边同乘 $e^s$ 后在零处求导，在 $\pi$ 上按有限条边的有界重权理解。$H_i$ 的归一化 $u_2$ 始终保持不变。

## 结论

设 $\kappa=6\beta(1-g)-(N-1)$。有 $c>0,C<\infty$，对任意非负有限支撑表 $w_i$，令
$$
      E_w=C\left[(w_a+w_b)G_{ab}
                   +\sum_{\{i,j\}:i\sim j}|w_i-w_j|(H_i+H_j)\right],
$$
则
$$
 \boxed{\quad
      (\kappa+c)\sum_i w_i H_i-E_w
       \ \le\ \sum_i w_i\delta_i H_i\
       \le\ (\kappa+1-c)\sum_i w_i H_i+E_w.
       \quad}                                                       \tag{1}
$$
$\kappa$ 有一致正下界，见[对称共端点的磁化率式 (3)](../inequality/triangle.md#传递图的磁化率)，沿固定逆温周期磁化率趋于无穷，因 $G$ 不可和。常数可与 $a,b$ 及表的支撑无关。特别地，两端很远时在中部宽窗内按对数缓变的权求和，过点贡献有严格正号。尚未控制真正改变此星后，绕行开迹的归一权变化。

## 两标签的角核

在一条边 $ij$ 上用[闭迹估计](return.md#不对称的两端)的记号 $x,U,V$。先设 $i,j$ 均非端点。给定 $s_i,s_j$，将该页中的二阶矩改成
$$
       A=\mathbb E[(s_a\cdot U)(s_b\cdot U)\mid s_i,s_j],
       \qquad B=\mathbb E[(s_a\cdot V)(s_b\cdot V)\mid s_i,s_j],
$$
$D$ 表示两项混合积的平均，$E$ 表示沿另一垂直轴 $Z$ 的乘积。$N=2$ 时省去 $E$。用 $\langle\cdot\rangle$ 表示对 $x$ 的真实边缘平均。令
$$
 \begin{aligned}
    P_i&=\frac{N(s_i\cdot s_a)(s_i\cdot s_b)-s_a\cdot s_b}{N-1},\\
    P_{ij}&=\frac{N[(s_i\cdot s_a)(s_j\cdot s_b)
                    +(s_i\cdot s_b)(s_j\cdot s_a)]/2
                                -x(s_a\cdot s_b)}{N-1}.
 \end{aligned}
$$
以 $p_i,p_j,q$ 记 $P_i,P_j,P_{ij}$ 的条件均值，$p=(p_i+p_j)/2$。共同转动给 $\langle p_i\rangle=H_i,\ \langle q\rangle=A_{ij}$。此式对两端相同也适用。

设 $R=\max(|a-i|_2,|b-i|_2)$ 充分大，交换端点使 $a$ 为较远者。以下比较
$$
  \boxed{\qquad
         H_j\asymp H_i,\qquad
         \langle N(q-p)-(q-xp)\rangle \ge c H_i.
          \qquad}                                                   \tag{2}
$$
这里无需较近的 $b$ 也离边很远。

确实在[固定两点的展开](return.md#固定两点的展开)中，先插入 $s_a$ 的一枚正荷，再插入 $s_b$ 的一枚正荷。两枚同号仍必须分别到达两固定端之一，合并点的占用仍受相同控制。故该页 (4)、(5) 原样成立，第二阶的 $H_{iu}$ 改成 $H_i$。特别 $H_j\asymp H_i$，并有
$$
    |A-B|+|D|+(N-2)|B-E|+|p_i|+|p_j|+|q|
                                      \le C H_i .
$$
末三项用 $A+B+(N-2)E=\mathbb E[s_a\cdot s_b\mid s_i,s_j]$。该页 (7) 只需先作一次在 $a$ 的微分，再在 $b$ 读对数导数，故仍成立。令 $m_U,m_V$ 为 $s_a$ 的条件均值在两轴上的分量，$x\ge-1+\eta$ 上有
$$
     A-B\ge c(1+x)H_i-C_\eta\frac{|m_V|}{G_{ia}}H_i,\qquad
                         m_U\ge c_\eta G_{ia}.
$$
又 $|m_V|\le C G_{ia}$ 由一阶展开即得。$N\ge3$ 时沿与 $s_a$ 条件均值垂直的
$\xi=V-(m_V/m_U)U$ 取一根轴，空轴取 $Z$。由[两荷源稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)在 $a,b$ 用同号两枚导数，得
$$
  \mathbb E[(s_a\cdot\xi)(s_b\cdot\xi)\mid s_i,s_j]
               -|\xi|^2 E
      \le \mathbb E[s_a\cdot\xi\mid s_i,s_j]\,
                          \mathbb E[s_b\cdot\xi\mid s_i,s_j]=0.
$$
这是两个变量的实稳定二阶式，坐标特化与[空轴证明](../neutrality/bisector.md#固定一条边的两端)相同，实背景允许沿平面内剩余方向。因而
$B-E\le C_\eta |m_V| H_i/G_{ia}$。代入
$$
    N(q-p)-(q-xp)
        =\frac N{N-1}(1-x)
                   \left[\tfrac12(1-x)(A-B)+(N-2)(E-B)\right].
$$
先取 $\eta$ 充分小，以角边缘的统一密度界控制 $x<-1+\eta$ 的损失。再用[反对称键 (1)](odd.md#结论)，有 $\langle|m_V|\rangle\le C R^{-1/2}G_{ia}$。取 $R$ 充分大即证 (2)。

## 求和

由根处球面分部，
$$
 \begin{aligned}
    \beta\sum_{j\sim i}\langle q-xp_i\rangle
          &=N H_i-\tfrac N2 d_i G_{ab},\\
    \delta_i H_i
          &=\beta\sum_{j\sim i}(A_{ij}-gH_i)
                          -N H_i+\tfrac N2 d_i G_{ab},\qquad
                  d_i=\mathbf1_{i=a}+\mathbf1_{i=b}.
 \end{aligned}                                                      \tag{3}
$$
这里 $q,p_i$ 对每条边分别计算。推导与[根荷分部](charge.md#逐阶比较)相同，每端落在 $i$ 时给
$(2u_1/u_2-1)G_{ab}=N G_{ab}/2$，其中 $u_1=2/N$。

将 (2) 左侧拆成两项的平均，分别把 $p$ 改作 $p_i,p_j$。各项绝对值均至多 $C(H_i+H_j)$。故对两项分别乘 $w_i,w_j$ 再加，至少为
$$
              c(w_iH_i+w_jH_j)-C|w_i-w_j|(H_i+H_j).
$$
若 $ij$ 碰到端点，仍有相同的绝对值界，此时用 $H_a=H_b=G_{ab}$，其相邻 $H$ 也与之可比。具体地，原角展开把直接在固定端上的标签看成零长路，$r$ 仍只计选择 $j$ 的腿数，证明不变。若 $R$ 未达所需固定阈值，只用绝对值界即可。所有这些例外键的费用可由 $E_w$ 支付，因为它们位于端点的固定邻域，沿有界长的路相邻 $H$ 一致可比。对无向键求和用 (3)，得 (1) 下界。

对上界，当 $i$ 非端点且 $R$ 充分大，先插入较远的 $a$，用[指定位置的星伸缩上界](upper.md#指定外腿的位置)得
$$
      \delta_i\log H_i\le 1-\epsilon+\delta_i\log G_{ia}
                          =1-\epsilon+\kappa
                             +\beta\sum_{j\sim i}
                                      \frac{G_{ja}-G_{ia}}{G_{ia}} .
$$
最后一项由[反对称键 (1)](odd.md#结论)为 $O(R^{-1/2})$。其余固定邻域用 (3) 的绝对值界如前处理。这证明 (1)。所有过程只先在有限周期上取固定局部插入再过周期极限，未对无穷个键同时求导。
