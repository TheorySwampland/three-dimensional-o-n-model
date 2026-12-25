# 任意分量的一访迫使真空圈有三次时间

**有限图推导，待复核。** 在任意有限零场铁磁球面图，任意整数 $N\ge2$，实际半径可不等。按[普通桥的约定](../traceaxis/active.md#普通链的绝对时间)取一根实轴 $X_i$ 为实际自旋坐标乘 $\sqrt2$。给定磁窗 $F\ge0$、时间速率 $v\ge0$，记
$$
 \begin{aligned}
   G(i,j)&=\langle X_i X_j\rangle,\qquad
    x=\sum_i v_i T_i^\gamma,\qquad V=G(F,F),\\
   B&=\int x\,d\mu_{F,F},\qquad
   D=\sum_i v_i\int x\,d\mu_{ii},\qquad
   R=\sum_i v_i\int x^2\,d\mu_{ii}.
 \end{aligned}
$$
则
$$
 \boxed{\qquad V=1,\quad D\le K,\quad B\ge b>0
                       \quad\Longrightarrow\quad R\ge c(K,b)>0.
        \qquad}                                                    \tag{1}
$$
这里的常数与分量数无关。直接按[三圈的记号](triangle.md#三圈的比较)，$D=\sum_{ij}v_i v_j K_{ij}$ 是一半的二荷二阶矩，$R=2 M_3$。后式将两切口依时间排序，即使它们落在同一次停留内亦然。

若 $N=2$，(1) 就是[真空圈的三次时间](../slow/normal.md#结论)。若 $N>2$，先按零场原图读出前两轴在每点的实际平方半径 $a$，以下标 $a$ 表示这份确定半径的 XY 条件图。由[普通桥的共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)，
$$
       \mathbb E_a (V_a,B_a,D_a,R_a)=(V,B,D,R).
$$
确实四个量各自只用一条普通桥的未归一化线性读数。将它分给前两轴的块，余块不放路径即可，不需在不同振幅表之间比较桥。

按单色磁窗的四阶和八阶高斯上界，
$$
     B_a\le\sqrt{3 D_a}\,V_a,\qquad
     \mathbb E_a V_a^4\le \langle X_F^8\rangle\le105 .
$$
第一式也在[平面证明的末节](../slow/normal.md#高斯测度不能承受这样的正位移)给出。由 Hölder 有 $\|B_a\|_{4/3}\le \sqrt{3K}\,105^{1/4}$。可取 $L=L(K,b)$ 充分大，使 $D_a>L$ 或 $V_a>L$ 的部分对 $\mathbb E_a B_a$ 总贡献至多 $b/4$。故
$$
           D_a\le L,\qquad V_a\le L,\qquad B_a\ge b/4
$$
同时成立的部分对 $\mathbb E_a B_a$ 贡献至少 $b/2$。其上 $B_a\le\sqrt{3L}L$，所以概率有正下界。将磁窗改为 $F/\sqrt{V_a}$，则 $B_a/V_a\ge b/(4L)$。对每份这样的 XY 图用平面证明，$R_a$ 有统一正下界，再平均即得 (1)。

## 在原图统一选窗

若另有 $H_0^2=\sum_{ij}v_i v_j G(i,j)^2\le C$，则 $D\le H_0^2$，所以只要 $V=1,\ B\ge b$ 即可应用 (1)。由[逐点删除和实际概率 (3)–(4)](triangle.md#逐点删除)，可以在原图预先选定集合 $S$，令
$$
            p_i=\mathbf1_{\{i\in S\}}v_i
                  \left(\sum_j v_j G(i,j)^2\right)^{1/2}.
$$
有只依赖 $C,b$ 的常数 $\epsilon>0$ 使
$$
     G(p,p)\ge\epsilon,\qquad
      \mu_{u,p}\left\{\sum_{i\in S}v_i T_i^\gamma\ge\epsilon\right\}
                        \ge\epsilon G(u,p)\qquad(u\ge0).
$$
$N=2$ 时三圈的比较直接用[平面比较 (8)](../slow/circuit.md#选择三个位置中的一个)。所选窗无须等于原窗的限制，也没有保证它保留原窗对给定弱端的响应比例。[高斯窗的结论](uniform.md)在原窗亏损很小时对 $p$ 与 $F$ 有更精确的联系。这里 $D$ 的控制足以给 (1)，$H_0^2$ 的上界在后面的选窗和二访中使用。
