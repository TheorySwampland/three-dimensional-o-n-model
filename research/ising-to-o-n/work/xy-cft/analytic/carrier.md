# 微观格位平均和私人核给出真实的闭合更新

**研究推导，待复核。** 用[移动参照及真壁](mobile.md)的 $q_j,S_j,r_j$，在第 $j$ 层的字母写作 $Y^j$。原格平移记为 $\vartheta$，字母平移仍用 $\tau$。令
$$
    \mathcal L_j F=E_{q_j}[F\mid Y^{j+1}],\qquad
              \mathcal P_j=\sum_{e\in J_b}\mathcal L_j\tau_e ,
                 \qquad J_n=\{-(n-1)/2,\ldots,(n-1)/2\}^3 .
$$
$W_{j,c}$ 是第 $j$ 层原点输出给定真角的概率核。根外每一处按平移有同一核，给定真角各处独立。按[真壁收缩](gain.md#设置和结论)取严格余量 $r_0<r_1<r_2<1/2$。取 $\epsilon_0$ 充分小，使 $8\epsilon_0$ 小于这些严格余量。凡支在根的 $Q_{r_1 S_j}$ 内的等变零和核 $V$，记
$$
     \mathfrak I_j V=E\left[\frac{V_{Y^j_0}}{W_{j,Y^j_0}}\ \middle|\ Y^j\right],
        \qquad
     \mathfrak Q_j V=E_\mu[V\mid \partial Q_{r_1 S_j}].
$$
可在 $\mathfrak I_j$ 内将 $V$ 换成 $\mathfrak Q_j V$。确实配任一字母柱，先积掉根字母，留下的其它概率核都在该壁外。给零和核的范数 $\|V\|_j$ 取各字母绝对值之和在 $Q_{r_2 S_j}$ 自由律中的一阶。

## 两种位移集合

对 $i\le j$，$D_{j,i}=S_i J_{b^{j-i}}$。另有 $D_{j,*}=J_{S_j}$，是整个微观格胞。用 $u=i$ 或 $u=*$ 标记两种选择。在 $Q_{r_j}$ 上的真角读数 $X$ 令
$$
       \mathfrak A_j^u X=\frac1{|D_{j,u}|}
           \sum_{v\in D_{j,u}} E[\vartheta_v X\mid Y^j] .
$$
这是一份字母上的局部势。每份 $D_{j+1,u}$ 都由 $S_j J_b +D_{j,u}$ 不重复铺满。

对常值 $u$，有精确递推
$$
 \boxed{\begin{aligned}
    \mathcal P_j\big(\mathfrak A_j^u X+\mathfrak I_j V\big)
           &=\mathfrak A_{j+1}^u A_j X+
                     \mathfrak I_{j+1}(B_j V+D_j^u X),\\
      \|B_j V\|_{j+1}&\le\tfrac12\|V\|_j ,\\
       \|D_j^u X\|_{j+1}&\le C m_j(X)
                             \qquad(X\text{ 为本壁函数}).
 \end{aligned}}                                                      \tag{1}
$$
低模板 $f_j$ 若用未投到本壁的有界版本，也有 $\|D_j^u f_j\|_{j+1}\le C$。$B_j,D_j^u$ 在上确界的算子范数不超过固定数 $C$。在全格真实一阶中同样有固定倍的上界，后两行此时只要求固定倍，不要求二分之一。$A_j=b^3 T_j$。

第一项先在 $V$ 上计算。原始字母的一个子位替换 $W$ 为 $V$，把给定原角的母位核微分并对所有子位求和得 $G_j V$。故 $B_j=\mathfrak Q_{j+1}G_j$，由[真壁收缩 (1)](gain.md#设置和结论)。给定一整层 $Y^j$ 后，下一层只按共同通道抽样，故对物理项使用塔式，先得到对 $D_{j+1,u}$ 平均的 $b^3 X$。与 $b^3 T_j X$ 的差在每个位置仅能碰到终端根，因位移在本格胞内，其它字母严格内支。若碰根，所移的小壁及根信号均在 $Q_{r_1 S_{j+1}}$。具体地，在 $v$ 的小壁与根支撑相交时用逐输出零和核
$$
       (W_{j+1,c}-p_c)\,\vartheta_v(X-T_j X)
$$
其中 $p_c$ 取固定的等变常概率向量。若不相交，用零。配任意字母柱时，被减掉的常向量项为零，因为其余信号在小壁外。把这些核按 $D_{j+1,u}$ 平均、乘 $b^3$ 并作 $\mathfrak Q_{j+1}$，就是 $D_j^u X$。整体求和仍等变。对壁函数 $X$，$Q_{r_2 S_{j+1}}$ 的自由律足以围住相应的 $X$ 及其四倍自由盒，故用条件 Jensen 和一次固定比例删边得到 (1)。用到的平移与本层字母信号相交只因有共同的真角，不另猜测给定其它字母的后验。

对微观位移平均的读数 $\mathfrak A_j^* X$、其余 $\mathfrak A_j^u X$、$\mathfrak I_j V$ 有
$$
 \begin{gathered}
     \|\mathfrak A_j^u X\|_{1,q_j}\le\mu(|X|),\quad
     \|\mathfrak I_j V\|_{1,q_j}\le\mu\sum_c|V_c|,\\
      \|(1-\Pi_{j,n})(\mathfrak A_j^u X+\mathfrak I_j V)\|_{1,q_j}
           \le C e^{-cn}(\|X\|_\infty+\|V\|_\infty).
 \end{gathered}                                                       \tag{2}
$$
$\Pi_{j,n}$ 是 $q_j$ 的半宽 $n$ 表条件期望。第二式由[完整报告环](../relative/matched.md#结果)，因原始真记录只读固定胞距，$W_{j,c}$ 有共同正底。模上界亦至多为右端括号的固定倍。
