# 共同报告沿割点拼接

**研究推导，待复核。** [整对角比较](diagonal.md)一般为假。以下给它的一类无秩限制、无弱相关要求的正例。另在重复槽的物理极限中证明扣去一半对角的界，所用割点是在物理图上。重复一个物理点以后，其全部槽未必能只靠一个槽分隔，所以两条证明分开。

## 槽图的割点

沿用[整对角稿](diagonal.md#结论)的记号。$G$ 逐项非负、半正定、对角严格正。用非对角正元连边。设指标分成 $A,\{r\},B$，$G_{AB}=0$。用 $P_A,H_A^0$ 表示只在 $A$ 的主子阵上重算的真空及开路权，$B$ 同理。令
$$
     u_A=G_{rA}H_A^0G_{Ar},\qquad
     G^L=G|_{A\cup\{r\}}+u_B e_r e_r^\top,\qquad
     G^R=G|_{B\cup\{r\}}+u_A e_r e_r^\top .
$$
两份附加对角非负。$H=H(G)$ 限到两侧的主子阵恰为 $H^L=H(G^L), H^R=H(G^R)$，并有
$$
           H_{AB}=H_{Ar}D_r^{-1}H_{rB},\qquad D_r=H_{rr}.          \tag{1}
$$
事实上，按含 $r$ 的置换圈分类，
$$
        P(G)=\alpha P_A P_B(G_{rr}+u_A+u_B).
$$
若两端在左，开路不能进入 $B$。余下真空的 $r$ 圈若能进入 $B$，其贡献相当于给 $r$ 增加自步 $u_B$。除掉共同的 $P_B$ 就得到所称限制。跨两侧的开路只过 $r$ 一次，去掉 $r$ 后两边真空与路都分离，故
$H_{Ar}=D_r H_A^0G_{Ar}$，$H_{AB}=D_r H_A^0G_{Ar}G_{rB}H_B^0$，给出 (1)。

用帽号表示零延拓，$D^L,D^R$ 各取 $H^L,H^R$ 的对角阵。由 (1) 对 $r$ 作 Schur 补，两侧完全分离，故
$$
     H^{-1}-D^{-1}
        =\widehat{(H^L)^{-1}-(D^L)^{-1}}
         +\widehat{(H^R)^{-1}-(D^R)^{-1}} .                         \tag{2}
$$
例如 $H^{-1}$ 本身是两边逆阵延拓之和减 $D_r^{-1}e_r e_r^\top$，$D^{-1}$ 完全相同。又 $G^\circ$ 按两侧相加，不用分配对角。

因此若图沿割点拆开后每块都满足下列两条中的任一条，则
$$
                   H^{-1}+G^\circ\succeq D^{-1}.
$$

* 块上有非负列 $a$，该块主子阵减 $aa^\top$ 是非负对角阵。
* 该块把对角归一成一后，非对角部分的算子范数至多 $1/4$。

确实这两条在增加非负对角后仍成立，第二条的归一矩阵在两侧各乘一个对角收缩。于是可以从各块的[同向比较](diagonal.md#任意强度的同一方向)或[弱相关界](diagonal.md#弱相关时控制删槽误差)向回拼接。特别是任意森林都满足第一条，单边时只需对应二阶主子式非负。

只求[高斯回归式 (1)](../onset/score.md#单个矩阵)时，若
$G=U+\operatorname{diag}(c_i/\alpha)$，$U$ 又按这些块分解为若干逐项非负半正定阵的延拓之和，还可允许各块对应的 $U$ 各自秩小于 $N$。在该块把其它块留在割点的 $U$ 对角也收入 $c_i/\alpha$，用所引的低秩定理，再按 (2) 相加即可。各块可以分别选用上述三种条件。可先让所有 $c_i>0$ 再由连续性取极限。

## 物理图的割点

现在取有限零场 $O(N)$ 单位球面图，$N\ge3$。耦合 $J_{ij}\ge0$ 按无向边计一次，$J_{ii}=0$，记
$$
    C_{ij}=\mathbb E(s_i\cdot s_j),\qquad
    M=N C^{-1}+J-\operatorname{diag}\left(
                             N-1+\sum_j J_{ij}C_{ij}\right).
$$
在[重复槽极限 (7)](diagonal.md#至多扣去一半对角)中，$M$ 正是 $2(L+I/2)$。若沿割点拆开后每块都有非负列 $a$ 使块内 $J_{ij}=a_i a_j$ 对 $i\ne j$ 成立，则对任意根 $r$ 有
$$
                     \boxed{\,M\succeq e_r e_r^\top .\,}            \tag{3}
$$
这包括任意树，点度和边强均无限制。这里没有从极限矩阵推出固定重复次数的界。

先说明拼接。给定割点 $p$ 的方向，两侧条件独立，每侧配分都与该方向无关。故各侧的点积阵等于该侧单独的点积阵，且 $C_{AB}=C_{Ap}C_{pB}$。与 (2) 一样，
$$
                 M=\widehat M^L+\widehat M^R-e_p e_p^\top .
$$
在包含 $r$ 的一侧用根 $r$，另一侧用根 $p$ 即可。下面只证一块。

## 钉住根以后

先在任意连通物理图钉住 $s_r=e_1$。以下向量及矩阵除非写出根，都只取余点。令
$$
  h_i=J_{ir},\quad m_i=C_{ir}=\mathbb E s_i^1,\quad
  T_{ij}=\mathbb E(s_i^2 s_j^2),\quad
  Q_{ij}=\operatorname{Cov}(s_i^1,s_j^1),\quad
  R=(N-1)T+Q .
$$
上标为坐标。由[钉点后的横纵比较](../continuation/ising/pair.md#固定方向后留下的空轴)与旋转 Ward 等式有 $Q\preceq T$ 和 $T h=m$。又 $R=C_{-r,-r}-mm^\top$。将点 $r$ 排在最前，记
$$
     M_\perp=T^{-1}+J_{-r,-r}
        -\operatorname{diag}_{i\ne r}
                 \left(N-1+\sum_j J_{ij}C_{ij}\right).
$$
对 $C$ 分块求逆得精确式
$$
    M=\begin{pmatrix}1&0\\0&M_\perp\end{pmatrix}
       +\begin{pmatrix}m^\top\\-I\end{pmatrix}
           (N R^{-1}-T^{-1})
        \begin{pmatrix}m&-I\end{pmatrix}.                           \tag{4}
$$
第二项半正定。这一步没有假定耦合的秩。只需再得 $M_\perp\succeq0$。

## 一块的同向耦合

设 $J_{ij}=a_i a_j$，先取全部 $a_i>0$。以下公式中 $a$ 作为向量只含余点。加一根标准 $N$ 维高斯报告
$$
            Y=a_r e_1+\sum_{i\ne r}a_i s_i+\xi
$$
其中噪声 $\xi$ 独立。给定 $Y$，余点独立，各自受场 $a_iY$。记 $u=|Y|$，$b(x)$ 为单位球面受场 $x e_1$ 后第一轴均值。则
$$
     \mathbb E(s_i\mid Y)=w_i(u)Y,\qquad w_i(u)=b(a_i u)/u.
$$
$b$ 递增，$b(x)/x$ 在正半轴递减，因为导数 $b'(x)$ 是纵向方差，至多为横向方差 $b(x)/x$，亦见[秩一割证明](../../dimer-hit/pin.md#秩一割的自由子图比较)。故各 $w_i$ 同向递减。

将自步 $a_i^2$ 同时加至 $J_{-r,-r}$ 与右侧对角，可写
$$
      M_\perp=U^{-1}-D_*,\quad U=(T^{-1}+aa^\top)^{-1},\qquad
      (D_*)_{ii}=N-1+a_i\mathbb E(s_i\cdot Y).
$$
其中 $D_*$ 正对角。$U$ 逐项非负，因其为各 $s_i^2$ 对 $Y^2$ 作线性回归后的残差阵，异点元由条件独立等于
$$
   U_{ij}=\mathbb E[(Y^2)^2]\operatorname{Cov}_\nu(w_i(u),w_j(u)),
          \qquad d\nu=\frac{(Y^2)^2}{\mathbb E[(Y^2)^2]}\,d\mathbb P .
$$
同向单调使右侧非负。

另一方面，$T^{-1}m=h$ 和球面分部给
$$
               (M_\perp m)_i
                       =\operatorname{Cov}(s_i^1,a_i s_i\cdot Y).
$$
确实给定其它自旋，点 $i$ 感受的场是
$B_i=h_i e_1+\sum_{j\ne i,r}J_{ij}s_j$。
用 $\mathbb E B_i^1=(N-1)m_i+\mathbb E[s_i^1(s_i\cdot B_i)]$，再补上 $a_i^2s_i$ 与均值为零的独立噪声即可。

这个协方差非负。给定 $Y$ 的条件协方差为
$a_i Y^1 b'(a_i u)$。给定 $u$ 后，$Y/u$ 的方向律只带场 $a_r u e_1$，因为积分掉各点后其它因子只依赖 $u$。故条件协方差的平均非负。两个条件均值之间的协方差则等于
$$
            \operatorname{Cov}\big(b(a_i u)b(a_r u),\
                                           a_i u b(a_i u)\big)\ge0 .
$$
于是 $M_\perp m\ge0$ 逐项成立。由 $U$ 逐项非负，$U D_*m\le m$。又 $m_i>0$，故 $U D_*$ 的谱半径至多一，即 $D_*^{1/2}U D_*^{1/2}\preceq I$，给出 $M_\perp\succeq0$。与 (4) 合用并按连续性放开 $a_i=0$ 就证明了 (3)。
