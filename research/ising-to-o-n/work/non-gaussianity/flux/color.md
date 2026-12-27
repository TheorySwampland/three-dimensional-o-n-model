# 四分量无色圈的中心化交叠

**研究推导，待复核。** 用[二次势重整](../fock/pressure.md)的无色圈，另取独立的第二份。在格点上让两份圈表的每一枚圈与对方全部圈求交叠。下面给出中心化的二次和、同一对圈的四次和及两端都不回原圈的四边闭路的界。未中心化的二次和可以发散。

## 结论

三维最近邻零场单位球面，$N=4$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。用固定倍数盒中的格点，$n=R^3,\ b=b_R$，
$$
       b_l\le C(R/l)^\rho b_R\qquad (1\le l\le R),\qquad
                           1<\rho<9/8 .
$$
所有定阶矩估计允许先在偶周期图取热力学上极限。无需 W。记 $z=s^1+\mathrm i s^2,\ w=s^3+\mathrm i s^4$，将[创新试验](innovation.md#试验和结论)的信号放大固定倍数二，写
$$
       Q_i=\frac{|z_i|^2-|w_i|^2}{\sqrt n\, b},\qquad
       U_{i\gamma}=\frac{T_i^\gamma}{\sqrt n\, b},
       \qquad K=UU^\top,\qquad A=\mathbb E K .
$$
$T^\gamma$ 为[一枚无色圈](../insert/sample.md#真空圈的大小)的实际时间。给定全部 $U$ 后以独立公平正负号 $\sigma_\gamma$ 染色，由[分色](../coloring/limit.md#无色表与独立染色)，$U\sigma$ 与 $Q$ 同律，$A$ 正是其协方差。取独立的第二份，用撇号区分，写
$$
        M=U^\top U',\qquad
        H_{ijkl}=\mathbb E\sum_\gamma
                      U_{i\gamma}U_{j\gamma}U_{k\gamma}U_{l\gamma},
        \qquad D_{ij,kl}=\operatorname{Cov}(K_{ij},K_{kl}).
$$
所有范数均按格点或圈的计数测度。则
$$
 \boxed{\qquad
          \|H\|_{\rm HS}+\|D\|_{\rm HS}+\operatorname{tr}A^4\le C .
       \qquad}                                                     \tag{1}
$$
特别有
$$
 \boxed{\begin{aligned}
       \mathbb E\left(\|M\|_{\rm HS}^2-\langle K,A\rangle
                         -\langle K',A\rangle+\operatorname{tr} A^2\right)^2
                        &=\|D\|_{\rm HS}^2,\\
       \mathbb E\sum_{\gamma,\delta} M_{\gamma\delta}^4
                        &=\|H\|_{\rm HS}^2,\\
       \mathbb E\sum_{\gamma\ne\eta,\ \delta\ne\xi}
           M_{\gamma\delta}M_{\eta\delta}M_{\eta\xi}M_{\gamma\xi}
                        &\le\operatorname{tr} A^4,\\
       \mathbb E\sum_{\gamma\ne\eta}|(U^\top A U)_{\gamma\eta}|^2
                        &\le\operatorname{tr} A^4 .
 \end{aligned}}                                                    \tag{2}
$$
第一行内积指矩阵逐元内积。这里没有对只在一端回到原圈的四步表给界。

## 四枚单圈标记的点值

以下 $B(r)=b(R/r)^\rho$。将最大模距离下截为一、上截为 $R$。给四个标号的最小生成树，边长按递增为 $d_1,d_2,d_3$。对任意 $\epsilon>0$，
$$
   \boxed{\quad
     \mathbb E\sum_\gamma T_i^\gamma T_j^\gamma T_k^\gamma T_l^\gamma
           \ \le C_\epsilon (R/d_1)^\epsilon
                        B(d_1) B(d_2) B(d_3)^2 .
        \quad}                                                      \tag{3}
$$
这里和下文允许同点多标记。证明先将四枚标号重命名。可选两枚 $i,l$ 间距至少为 $d_3$，使未选的 $j,k$ 各自到最近邻的距离正为 $d_1,d_2$。按 Kruskal 顺序，若前两边不相接，在各边中各留一枚做 $i,l$。若它们相接，第一边中留一枚做 $i$，前三枚以外的第四点做 $l$。同距可任取相容的处理顺序。

单圈的待估计量是一份固定的四个无迹二次型的混色矩的有限线性组合。确实按[指定一枚圈 (2)](../insert/sample.md#真空圈的大小)依四个带编号的标记切开，每个循环次序给一项指定配对乘固定常数，见[分格时的切口](../nullcone/wide.md#带圈编号的分格)。沿四边各配一根不同的实轴，在每个顶点取两条相邻边对应分量的乘积，实色配对只留下指定的那一份。同点时各腿仍带编号，每一根颜色恰出现两次，切口的时间单纯形照原次序计。由此可用[混色解析图 (1)–(2)](../symmetric/chart.md#点上的界)。

具体说明可将每枚标记 $v$ 移动到其最近邻距离 $r_v$ 的小固定比例内作有号平均。记 $d=d_1,\ \theta=c(d/R)^\eta$，$\eta>0$ 充分小，$c>0$ 充分小。平均权的绝对和至多 $C_\eta$，最大绝对值至多 $C_\eta(\theta r_v)^{-3}$，总误差至多 $C_\eta b^4$。

* 先对全部标记用尺度 $\theta d$ 的[消矩权](../symmetric/chart.md#保持消矩的逐层平均)，尺度有界时也可用原点。由该页 (1) 及差分界，这一步误差至多 $C_m \theta^m B(d)^4$，$m$ 可任意预先固定。若 $\theta d<1$，跳过本步。
* 再分别对初次平均后的插入用尺度 $\theta r_v$ 的消矩权。每份初次平均的八阶范数至多 $C_m b(R/(\theta d))^\rho$，用[二荷平均](../../large-charge/tensorhardy.md#结论)或同一解析图的盒矩估计。若第一步跳过，同一界仍由 $B(1)\gtrsim1$ 成立。每次固定其它标记的第二步移量，只移动当前标记。其它中心到该标记的距离仍至少为 $r_v/2$，各初次平均半径至多 $c r_v$。故用[局部插入的差分 (2)](../symmetric/chart.md#局部插入的差分)，误差至多
$C_m \theta^{m-4\rho}B(d)^4$。预取 $m$ 使 $\eta(m-4\rho)>4\rho$ 即可。消矩权可具体取 $I-(I-P_h)^m$，$P_h$ 是边长 $\lfloor h/m\rfloor$ 的立方平均，$h$ 为所需尺度，$h<2m$ 时用原点。用差分的展开将余项按 $m$ 次单位差估计。第二步平均与第一步卷积后仍有上述高度。

完成平均以后，对圈的非负表达式将每份权取绝对值。写 $V_{\gamma v}$ 为所得 $T^\gamma$ 的局部平均。由[圈盒矩 (1)](../nullcone/wide.md#高次和)取 $k=2$，对任一固定有限 $p$，
$$
      \left\|\left(\sum_\gamma V_{\gamma v}^2\right)^{1/2}\right\|_p
                    \le C_p\theta^{-3} B(r_v) .
$$
另一方面两枚保留标记平均以后仍有固定比例 $d_3$ 的空隙，或原来 $d_3=1$。由二荷二点
$$
        \mathbb E\sum_\gamma V_{\gamma i}V_{\gamma l}
                 \le C B(d_3)^2 .
$$
将该非负和的一次和二次范数插值，二次端至多 $C\theta^{-6}B(d)^2$。在四点乘积中以两个圈上确界取出 $V_{\gamma j},V_{\gamma k}$，用刚才的 $p$ 阶界，再对剩下的和用 $1/(1-2/p)$ 阶范数。因 $B(d)/B(d_3)\le (R/d)^\rho$，先选 $\eta$ 充分小，再选 $p$ 充分大，这些损失合计至多 $(R/d)^\epsilon$。这就得到 (3)。

## 两份二访的涨落

[两枚圈分平面](../fock/pressure.md#给两枚不同的圈分平面)在零势下逐项给出
$$
      \mathbb E\sum_{\gamma\ne\eta}
         U_{i\gamma}U_{j\gamma}U_{k\eta}U_{l\eta}
                            \le A_{ij}A_{kl}.
$$
确实两份二访分别开在两个正交平面，给定振幅后的角矩单调方向相反。于是 $D_{ij,kl}\le H_{ijkl}$。与独立符号的四阶公式合用，
$$
 \begin{aligned}
    \kappa_4(Q_i,Q_j,Q_k,Q_l)
       &=D_{ij,kl}+D_{ik,jl}+D_{il,jk}-2H_{ijkl},\\
    \kappa_4(Q_i,Q_j,Q_k,Q_l)&\le D_{ij,kl}\le H_{ijkl} .
 \end{aligned}                                                       \tag{4}
$$
特别负部也有逐表控制。[振幅树 (1)](../cascade/tree.md#模型和结论)给左端与 (3) 相同的上界再乘 $(\sqrt n\,b)^{-4}$。

求平方和时，对三条树边的固定二进档，标号表数至多 $C n d_1^3d_2^3d_3^3$。乘入 (3) 的平方并除 $n^4 b^8$，得
$$
        C (d_1/R)^{3-2\rho-2\epsilon}
                    (d_2/R)^{3-2\rho}(d_3/R)^{3-4\rho}.
$$
三项指数的逐段前缀和均正，因为 $8\rho<9$，$\epsilon$ 取充分小。故可和，证明 (1) 的头两项。最后一项用定标体积测度下核 $C(R/(1+|x-y|))^{2\rho}$ 的 $4/3$ 次界，沿四边卷积即可。

在 (2) 第一行将括号写成 $\langle K-A,K'-A\rangle$，用独立即得。第二行直接展开。末两行分别在两份样本或第一份样本用异圈不等式，所有余系数非负，所得都是 $\operatorname{tr} A^4$。这证明 (2)。
