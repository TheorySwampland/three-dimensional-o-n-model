# 以两份样本的较小余量控制三分量的角流

研究推导，待复核。用[真实两场比较](../enhancement/cross.md)的有限图、两种场和记号，改为三分量，$P=X+\mathrm iY,\ a=|P|^2,\ Z^2=1-a$。最大度有界，两块边强 $\gamma_e\ge K_e$ 在正紧区间，高场为有界任意非负 $h_i X_i$，另一份为零场。记 $D_i=E_h a_i-E_0 a_i$，$F_{xy},G_{xy}$ 为两图的活动点积均值，波浪号表示去掉第二个端点半径。$x,y$ 不等于真边 $ij$ 的任一端点，允许 $x=y$。

## 结论

每个整数 $k\ge2$，存在同一实内积空间的向量 $w,v_x$，有
$$
 \boxed{\begin{aligned}
     \|w\|^2&\le C(D_i+D_j+e^{-c k}),\\
     \langle w,v_x\rangle
             &=\widetilde F_{xj}\widetilde G_{xi}
                          -\widetilde F_{xi}\widetilde G_{xj},\\
     0\le \langle v_x,v_y\rangle
             &\le C\log(2k)\, G_{xy} E_h[P_xP_y\bar P_i\bar P_j].
 \end{aligned}}                                                       \tag{1}
$$
$\widetilde F\asymp F,\ \widetilde G\asymp G$。末项的四腿还可上估为 $C(F_{xi}F_{yj}+F_{xj}F_{yi})$。有 $M_i=E_hX_i$ 时 $M_iM_j\le F_{ij}\le 2M_iM_j+G_{ij}$。这些常数不读场的支撑大小。取 $k$ 为所需微小量倒数的对数级，空间费用便只多一个双对数。

## 两场之间的局部差

写 $T=P_i\cdot P_j$，$\Delta=E_h-E_0$，$A=\Delta T$。在两种场下给定 $a_i=z$，条件差记为 $A(z)$，$a_i$ 边缘分别为 $\xi_h,\xi_0$。固定处仍能用[双副本展开](sign.md#一个符号怎样入球)，或用条件格不等式。故 $A(z)\ge0$。边缘似然比 $f=d\xi_h/d\xi_0$ 上下有界且递增，且
$$
          f'(z)\ge c A(z)/z .
$$
确实对两处条件配分之比取对数导数，活动触边贡献 $\gamma_e/(2z)$ 乘对应的条件差，高场单点项贡献非负，被动触边亦非负，因为被动条件点积随活动场减小。此处 $z$ 固定，其余表仍有格条件。用[阈值核](sign.md#两端的单点先验)及 $D_i=\operatorname{Cov}_{\xi_0}(f,z)$ 得
$$
       \int (1-z)A(z)\,d\xi_h(z)\le C D_i,\qquad
                   \|\xi_h-\xi_0\|_{\rm TV}\le C D_i .
                                                                    \tag{2}
$$
第二式由 $f$ 的递增阈值分解，每一阈值上下的坐标均值差有正底。于是
$$
       \int_0^1\left|\Delta(\mathbf1_{\{a_i<t\}}T)\right|dt
                 \le C D_i,\qquad
             0\le A\le C k D_i+C e^{-c k}.                           \tag{3}
$$
第一式先比较同一 $z$ 的条件均值，再用 (2) 和 $|T|\le1$。

第二式不按场的位置逐点求和。把 $A(z)$ 乘以两份条件配分的积，按无序半径对展开，标记为 $T-T'$。高场单独多出的单点因子在指数中为
$$
    h_l(p_l^*+d_l^*\epsilon_l)
                       (\cos\alpha_l\cos\eta_l-\sin\alpha_l\sin\eta_l).
$$
系数和所有作用在消去活动正弦的偶数负号后均非负，被动符号按[被动边 (2)](sign.md#一个符号怎样入球)。只把触及 $i$ 的指数项乘二，归一配分比有固定上界，故该处合计次数至少 $k$ 的贡献至多 $C2^{-k}$。其余每项的 $z$ 依赖是 $z^{b/2}(1-z)^{d/2}$，$b+d\le k+1$。用 $\nu$ 的 Beta 积分，插入 $1-z$ 至多损失 $C k$。两份配分各自在改变 $z$ 时的比均有固定上下界。故由 (2) 得 $\int A(z)\,d\xi_h\le C k D_i+C2^{-k}$，再用边缘差得 (3)。这是直接比较两场，适用于任意有界度图。

## 权的选取

取真实两场独立，零场加撇。用[无序对的复指数 (4)](../enhancement/cross.md#无序半径对上的复指数)的 $e(u,b)$。在三分量该核仍半正定，固定两份被动符号之积后，被动边恰给非负号系数。活动的高场项如上，奇数正弦时两份虚积分的乘积仍抵消负号。取
$$
 \begin{aligned}
    d_l&=\min\{1-a_l,1-a_l'\},\\
    B^2&=r_i r'_i r_j r'_j\,(d_i+d_j+1/k),\\
       w&=e(i-j,B)-e(j-i,B),\qquad v_x=e(2x-i-j,r_x r'_x/B).
 \end{aligned}                                                       \tag{4}
$$
这里 $d_l$ 只在本节表示余量。$B$ 可由逐点无序对读取。由角指数公式得混合积，且
$$
 \|w\|^2=2E[B^2\{\cos(\theta_i-\theta_j)-\cos(\theta'_i-\theta'_j)\}].
$$
将 $d_i$ 写为 $\int_0^1\mathbf1_{\{a_i<t\}}\mathbf1_{\{a_i'<t\}}dt$。对应的范数项分成两个差积，每个差分别只读 $\mathbf1_{\{a_i<t\}}T$ 或 $\mathbf1_{\{a_i<t\}}r_i r_j$。前者由 (3) 的积分界控制。后者的差模至多 $C(D_i+D_j)$，因两表可有序耦合并使每一点的改动概率至多为该点均值差的固定倍，见[表耦合](../enhancement/band.md#只付同阶的对数)。$d_j$ 同理。最后的 $1/k$ 项用 (3) 的第二式及相同的表耦合即可。由此得 (1) 第一行。

## 单个对数

给定两表上 $i,j$ 以外的其余值。四个变量的条件密度相对 $\nu^{\otimes4}$ 一致可比。把每个变量的先验乘 $a^{-1/2}$ 仍有有限质量，而在 $a>1-s$ 的质量至多为 $C\sqrt s$。故在这份有限乘积测度下
$$
        \Pr\{d_i+d_j<s\}\le C s,\qquad
             E[B^{-2}\mid\text{两表的其余值}]\le C\log(2k)
$$
第二式取实际条件律。确实 $d_l<s$ 只要求一份样本的 $a_l$ 靠近一，将 $s$ 二进分层直至 $1/k$ 即得。若把较小余量换成两个余量的积，这个估计会多付对数。

在 $\langle v_x,v_y\rangle$ 中，给定两表后的角读数是高场荷 $x+y-i-j$ 及零场荷 $x-y$ 的两个非负角矩。由[单星有界荷比较](../enhancement/cross.md#两个端点足以积分倒数)中 (6) 的证明，端点同时取一时各矩至多为两处取 $a=1/2$ 时的固定倍。于是上式足以去掉 $B^{-2}$，再在真实表上限制四个坐标均至少一半，补回高场的 $r_i r_j$。得到 (1) 末行。最后的两荷配对和两头界按[最强平面及正场两头界](../enhancement/cross.md#两头相距时的单点界)。其中正弦比较改分 $XZ$ 圆周和单个 $Y$ 符号，前者两键和角、差角系数均非负，后者用 Griffiths；表上的反向单调性不变。
