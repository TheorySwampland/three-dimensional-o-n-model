# 同时给多个颜色块加场及零场的联合大偏差

**研究推导，待复核。** 取[临界磁窗与共同子列](apply.md)，假设 W 和可积二荷纪录。以下场强尺度 $T\to\infty$ 满足 $N=3,4$ 时 $\eta T=O(1)$，其它固定 $N\ge5$ 时 $\eta T^2\to0$，其中 $\eta^4$ 是单轴单位方差磁窗的四阶亏损。可用固定光滑体窗，也可用立方体主磁窗。

把颜色空间正交直和分成 $m\ge2$ 个非空块，投影为 $P_j$，各选一根单位轴 $e_j$。用同一窗记
$$
        X_c=\sqrt2\sum_i f_i\,c\cdot s_i,\qquad M_j=X_{e_j},
        \qquad a_{ij}=|P_j s_i|^2 .
$$
观察全图各块的平方振幅表 $a$。以 $\mathbf h$ 记物理场 $\sum_j h_j M_j$，$\pi_{\mathbf h}$ 为此时表的边缘。零场时令 $Z_j(h)=\mathbb E_0[e^{hM_j}\mid a]$，$R(h)=\mathbb E_0 e^{h M_j}$。$Z_j$ 只依赖本块的表。由条件独立及全局旋转，
$$
    \ell_{\mathbf h}(a)=\frac{d\pi_{\mathbf h}}{d\pi_0}
           =\frac{\prod_j Z_j(h_j)}{R(|\mathbf h|)} .               \tag{1}
$$

## 同时预测

固定 $r\in[0,\infty)^m$。对每个 $r_j>0$，
$$
 \boxed{\quad
       \mathbb E_{Tr}\operatorname{Var}_{Tr}(M_j\mid a)\to0,\qquad
       T^{-2}\log Z_j(Tz)\to r_j z\quad(\Re z>0)
       \quad}                                                        \tag{2}
$$
后式为 $\pi_{Tr}$ 概率下的解析紧收敛。每个这样的块在自身场强 $Tr_j$ 处同时满足[条件谱的反正弦律](law.md#结论)。

证明中设 $r\ne0$，$n=\sum_j r_j e_j/|r|$，$t=T|r|$。圈号表示在 $tX_n$ 场下中心化。对任意实对称无迹矩阵 $S$ 写
$$
             D_S(v)=\frac{1}{R^3 b_R}
                 \sum_i v(i/R)s_i^{\mathsf T}S s_i ,
$$
此处 $R$ 不带自变量指格距尺度。沿[磁窗逼近](apply.md#系数及实际观测)取固定紧区内非负光滑 $v_l\to F/(\alpha p)$ 于 $L^2$，则
$$
       \lim_{l\to\infty}\limsup_R
          \left\|t^{-1}D_S(v_l)^\circ-X_{Sn}^\circ\right\|_{2,Tr}=0 . \tag{3}
$$
为核对常数，先以 $n$ 为第一轴，$u\perp n$ 为任意横向单位轴。$S=nn^{\mathsf T}-uu^{\mathsf T}$ 的情形就是[实部预测 (4)](apply.md#系数及实际观测)。两个这样的式子相减并允许转动横轴，便覆盖横向子空间上全部对称无迹矩阵。还需 $S=nu^{\mathsf T}+un^{\mathsf T}$，即将 $\Re Q$ 换成 $\Im Q$。将场朝 $u$ 旋转后对角度求导得
$$
      t\operatorname{Cov}_{Tr}(\Im Q,X_u)=2\mathbb E_{Tr}\Re Q,
                  \qquad \operatorname{Var}_{Tr} X_u
                               =\mathbb E_{Tr} X_n/t\to1 .
$$
对每个固定 $v_l$，[中等场的方差证明](middle.md#纵向方差)及[极点证明末段](pole.md#再用横场得到方差的正确常数)都给出
$$
      \limsup_R t^{-2}
            \big(\operatorname{Var}_{Tr}\Re Q+\operatorname{Var}_{Tr}\Im Q\big)
             \le L_* .
$$
后者用 $w(x)\le B(x)^2$。实部的方差除以 $t^2$ 下极限至少为 $B_*^2$，由它与 $X_n$ 的协方差。虚部与 $X_u$ 的协方差除以 $t$ 趋于 $B_*$。于是虚部预测误差平方上极限至多 $L_*-B_*^2+1-2 B_*$。随 $l\to\infty$ 有 $B_*\to1,L_*\to2$，证完 (3)。

取 $S=P_1-\lambda I$，$\lambda=\operatorname{tr}(P_1)/N$。$D_S$ 可从表读取，$X_{Sn}=\sum_j c_j r_j M_j/|r|$，其中 $c_1=1-\lambda$，其余 $c_j=-\lambda$，均不为零。给定表后，各块有本块的场且相互独立。因此 (3) 控制
$$
        \sum_j\frac{c_j^2r_j^2}{|r|^2}
                 \mathbb E_{Tr}\operatorname{Var}_{Tr}(M_j\mid a),
$$
即得 (2) 首式。这里实际上只用第一块平方振幅就可预测整个线性组合。沿 $n$ 和横向的磁方差都趋一，$\mathbb E_{Tr}M_j/(Tr_j)\to1$ 对 $r_j>0$ 成立。所以[解析刚性引理](law.md#一个由复源模界得到的刚性引理)适用于本块的条件配分，给出 (2) 余下结论。

## 只读振幅时的局部场变化

假定 $r_j>0$ 对所有块成立。令 $\widehat M=\mathbb E_{Tr}[(M_j)_j\mid a]$，则
$$
 \begin{gathered}
             \widehat M-\mathbb E_{Tr}\widehat M
                                    \Longrightarrow \mathcal N(0,I_m),\\
 \left\|\frac{d\pi_{Tr+h}}{d\pi_{Tr}}
          -\exp\!\left(h\cdot(\widehat M-\mathbb E_{Tr}\widehat M)
                                      -|h|^2/2\right)\right\|_{L^1(\pi_{Tr})}
                          \longrightarrow0 .                        \tag{4}
 \end{gathered}
$$
误差对有界实 $h$ 一致。事实上 $\log R(|\cdot|)$ 的 Hessian 在 $Tr$ 的任意固定邻域一致趋于单位阵，沿半径与切向分别用单轴方差及磁化除以场强的乘积估计，误差为 $O(\eta^4(T+1)^2)$。Taylor 积分余项给出物理中心向量矩母函数收敛及固定指数矩界。由 (2) 换成表上预测的向量只差均方小量。物理似然取给定表的条件期望就是表的似然。用 $|e^x-e^y|\le|x-y|(e^x+e^y)$、Cauchy 和条件 Jensen 得 (4)。

## 同一张零场表上的联合概率指数

对每块取一个固定概率密度 $w_j$，在 $[0,\infty)$ 每个非空开区间积分为正。把各块单独加场的似然在场强上平均，令
$$
           L_j(a)=\int_0^\infty
                    \frac{Z_j(Tu)}{R(Tu)} w_j(u)\,du,\qquad
                  Y_j=T^{-2}\log L_j .
$$
注意各 $L_j$ 均在同一张表上计算，未取独立副本。则在 $\pi_0$ 下 $Y$ 满足速度 $T^2$ 的大偏差原理，良速率函数是
$$
 \boxed{\qquad
         I(y)=\begin{cases}
                  \sum_j y_j,&y_j\ge0\ \text{对所有 }j,\\
                  +\infty,&\text{其它情形}.
                \end{cases}
       \qquad}                                                       \tag{5}
$$
特别对固定 $b_j>0$，同时有 $L_j\ge e^{T^2 b_j}$ 的概率为
$\exp[-T^2(\sum_j b_j+o(1))]$。概率指数相加未声称各似然独立。

先证上界。单轴 Lee–Yang 乘积逐因子给 $R(|h|)\le\prod_j R(h_j)$。因此由 (1) 和非负积分交换，
$$
                         \mathbb E_{\pi_0}\prod_j L_j\le1 .          \tag{6}
$$
另一方面 $Z_j\ge1$ 在实轴成立，$R(Tu)\le e^{T^2u^2/2}$。在 $0\le u\le\epsilon$ 上积分即知所有表上 $Y_j\ge-o(1)$，先固定 $\epsilon$ 再送零。对任一闭集 $C$ 在 $Y\in C$ 上用 (6) 的 Markov 界，指数至少为 $\inf\{\sum y_j:y\in C,\ y_j\ge-o(1)\}$。其下极限至少是 $\inf_C I$，因为总和有界且各项有下界就能抽出收敛子列。

为证下界，固定 $y\ge0$，取 $r_j=\sqrt{2 y_j}$。由 (1)、(2) 及 $T^{-2}\log R(Tu)\to u^2/2$ 在实紧集上一致，
$$
                 T^{-2}\log\ell_{Tr}\to |r|^2/2=I(y)
                                       \quad\text{于 }\pi_{Tr}\text{ 概率}.
$$
在每个 $r_j>0$ 的小邻域用 (2) 积分给 $Y_j\ge y_j-o_{\pi_{Tr}}(1)$，$r_j=0$ 用确定性下界。反过来由 (6)，
$$
             \mathbb E_{\pi_{Tr}}\frac{\prod_j L_j}{\ell_{Tr}}\le1 .
$$
故 $\sum_jY_j\le I(y)+o_{\pi_{Tr}}(1)$，遂 $Y\to y$ 于 $\pi_{Tr}$ 概率。任意包含 $y$ 的开集与 $\log\ell_{Tr}\le T^2(I(y)+\epsilon)$ 相交后仍有 $\pi_{Tr}$ 概率趋一。换回零场即得下界。原点也包括在内，此时不需用 (2)。

(5) 对全部块一起成立，包括把每轴各自作为一块。它给出一类明确的稀有表及其代价。双层问题中的投影余量事件还涉及两份表之间的空间耦合，不能将其替换成这些单层似然事件。
