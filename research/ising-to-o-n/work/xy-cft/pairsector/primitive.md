# 球面磁场芽上的应力迹原函数

**研究推导待复核。** 小球的条件预测单位同[无迹应力的真局部代表](germ.md)。取任一磁聚点 $\Phi$；$V_j=\partial_i T^0_{ij}$，$\partial_j\Theta=V_j$，$T=T^0-I\Theta$，$\theta=\operatorname{tr}T=-3\Theta$ 均以欧氏指标表示。标量的加法常数由[实时间原函数](../pulse/trace.md)或等价的[欧氏无穷远条件](../pulse/overlap.md#先给定互离磁点)确定。以下不假设 W。

## 结论

对任意 $y\in\mathbb R^3,R>0$，$\Theta(y)$ 在外部 $\mathcal Y_{y,R}=\mathcal M(\{x:|x-y|>R\})$ 上有一份共同代表 $W_{y,R}$，属于半径 $R$ 球面两侧共同的磁记录芽。对于所有固定 $1\le p<\infty$，
$$
 \boxed{\qquad
    \|W_{y,R}\|_p\le C_p R^{-3},\qquad
    E[W_{y,r}\mid\mathcal Y_{y,R}]=W_{y,R}\quad (0<r<R).
   \qquad}                                                         \tag{1}
$$
它与每一份外部磁窗多项式 $F$ 的配对正是 $\langle\Theta(y)F\rangle$。任意固定阶位置导数也有 (1)，每阶多付 $C/R$。因此守恒应力及其迹都有同一结论。常数对所有磁聚点一致。这里没有构造无隙点值。

## 一条射线上的读数

先取 $y=0,R=1$，$\mathcal Y=\mathcal Y_{0,1}$。取[尖管](cusp.md) $U_i=U_{\omega_i,\lambda_i}$，记 $P_i=P_{D_i}$，$D_i=\overline U_i^c$。对 $t\in[2^k,2^{k+1})$，用
$$
                r_i(t)=\lambda_i\,2^k\min(2^k,1)/16
$$
作局部代表的半径，整个闭球留在 $U_i$。由[无迹部分的 (1)](germ.md#真局部代表)，$V(t\omega_i;r_i(t))$ 是对应的真实球面代表，每阶范数至多 $C_p r_i(t)^{-4}$。在每档内可用平移连续版本。对 $0<\epsilon<1$ 置
$$
       Z_i^\epsilon=-\int_\epsilon^\infty
                       \omega_i^j V_j(t\omega_i;r_i(t))\,dt .
$$
它属于 $\mathcal M(U_i)$，且 $\|Z_i^\epsilon\|_p\le C_p\lambda_i^{-4}\epsilon^{-7}$。下式在每个固定 $L^p$ 中成立，
$$
                W_i=\lim_{\epsilon\downarrow0}
                            E[P_i Z_i^\epsilon\mid\mathcal Y] .      \tag{2}
$$

取 $1<p<\infty$，$q=p/(p-1)$。以任意 $\mathcal Y$ 可测、$\|F\|_q\le1$ 的量作对偶，需控制
$$
                      E[V_j(t\omega_i;r_i(t))\,P_iF].
$$
取 $0<\gamma<1/4$，$t$ 足够小时把 $P_iF$ 换成 $P_{D_i\setminus\overline B_{t^\gamma}}F$。由[尖端的任意幂 (1)](cusp.md#尖端的任意幂)及 Hölder，在任一固定 $1<q'<q$ 上，此次更换的配对误差至多
$C_{q,N}\lambda_i^{-4}t^{-8+\gamma N}$。剩余测试离 $t\omega_i$ 的距离至少 $t^\gamma/2$，故按代表相容性可把所用半径放大到 $t^\gamma/2$。这份配对至多 $C_p t^{-4\gamma}$，可积。$t$ 的其余部分可直接用上面的局部代表估计。由对偶范数的 Cauchy 性即得 (2)，且 $\|W_i\|_p\le C_p\lambda_i^{-4}$。一阶随之成立。

## 两条射线给相同的预测

先取闭管只交于原点的 $i,j$，记 $P_{ij}=P_{D_i\cap D_j}$。因为 $Z_i^\epsilon$ 是 $D_j$ 上的读数，[投影交换 (3)](cusp.md#相接于一点的两个管)给
$$
                 P_i Z_i^\epsilon=P_{ij}Z_i^\epsilon,\qquad
                 P_j Z_j^\epsilon=P_{ij}Z_j^\epsilon .
$$
因此考察差时，在与 $F$ 的配对中可以用共同的 $P_{ij}F$。再换成
$$
        H=P_{(D_i\cap D_j)\setminus\overline B_{\epsilon^\gamma}}F .
$$
由同一个尖端估计，这次误差至多
$C_{q,N}(\lambda_i^{-4}+\lambda_j^{-4})\epsilon^{-7+\gamma N}$。

对这个 $H$，两条长射线之差等于一条短线段，
$$
 E[(Z_i^\epsilon-Z_j^\epsilon)H]
          =\int_{\epsilon\omega_j}^{\epsilon\omega_i}
                        E[V_k(x;\epsilon^\gamma/2)H]\,dx^k .        \tag{3}
$$
先对所给开集上的紧支磁窗多项式证明。各球均避开窗，故左边是沿两条射线积分 $\partial_k\langle\Theta(x)H\rangle$，右边是沿短线段积分同一梯度。按[互离点及重叠窗](../pulse/overlap.md)，梯度配对与 $V_k$ 的真实球面读数一致，且原函数在无穷远趋零。具体地，在任一固定小球外把各磁窗切成时间有序片，留同档和相邻档的误差由 Wick 二点的局部可积性在任意固定阶矩下消去，再用局部代表的 Hölder 界。故梯度和原函数均可逐段使用通常的线积分公式。对一般 $H$，固定 $\epsilon$ 时两边在该开集的 $L^q$ 中连续，磁窗多项式由次高斯矩及有限维逼近稠密，故得 (3)。

右边由长度和球面代表的界至多 $C_p\epsilon^{1-4\gamma}$。送 $\epsilon\downarrow0$ 得 $W_i=W_j$。对任何两管，另取一根闭管与这两者都只交于原点，故 (2) 的结果完全独立于方向和宽度。记为 $W$，取一个固定宽度即得 $\|W\|_p\le C_p$。

## 消去长管

还须证明 $W$ 可由单位球面附近的记录取得。固定 $U_i$，令
$$
          G=B_{1/2}\cup U_{\omega_i,2\lambda_i}.
$$
因 $G$ 包含 $\overline U_i$，[开区分隔 (4)](../aperture/local.md#开集分隔)给出 $P_i Z_i^\epsilon$ 可测于 $\mathcal M(G\cap D_i)$。确实 $G\cap D_i$ 的补集为两个不交闭集 $\overline U_i$ 和 $G^c$；$D_i$ 的其余部分除零体积边缘外在后者内部。再给定 $\mathcal Y$，内球记录的预测可用任意开薄壳 $S=\{1<|x|<1+\eta\}$ 计算，故
$$
        E[P_i Z_i^\epsilon\mid\mathcal Y]
                  \in L^p\big(\mathcal M(S\cup C_{2\lambda_i})\big).
$$
这里 $C_{2\lambda_i}$ 是半径 $1+\eta$ 以外沿 $\omega_i$ 的开口角 $2\lambda_i$ 圆锥。上式先对球内、球外有界函数的乘积成立，再用稠密性。由 (2)，$W$ 属于同一事件域。现在保持方向，送管宽趋零。由于 $W$ 与宽度无关，[残线消去 (5)](cusp.md#去掉球面外的残线)使 $W$ 属于 $\mathcal M(S)$。对每个 $\eta>0$ 都可如此，故由[单侧薄层等于共同芽 (1)](../aperture/germ.md)，$W$ 属于球面两侧共同芽。

## 磁窗配对和所有半径

若紧支磁窗多项式 $F$ 的所有支撑都在 $D_i$ 内，则 $P_iF=F$，(2) 直接给出 $E[WF]=\langle\Theta(0)F\rangle$。任意有限个紧支外窗可以各自光滑分成小角片。对分割后的每个乘积另选一根足够细且避开全部片的射线管，就得到任意外窗多项式的配对。此处可以让片的数量随阶数变化，最终的 $L^p$ 界按 (2) 中的固定管宽计算。

取平移，并将坐标换到以 $R$ 为单位的磁聚点。由[标量的跨聚点尺度关系](../pulse/trace.md#输入和结论)，该代表乘 $R^{-3}$ 得原来尺度的 $W_{y,R}$。外部多项式上的配对相容及稠密性给出塔式。对固定球外部，球内相邻两点的代表先投影到该外部，再作差。按上述磁配对，差恰为 $V_j$ 的球内局部代表沿短线段积分再投影到外部。局部代表的半径可取固定的 $R/4$，位移限制在球心附近。由[固定外部的位置微分](germ.md#高阶导数与所有半径)，这在各固定 $L^p$ 中给出光滑性和所需的导数界；球心处的一阶导数就是同半径的 $V_j$ 代表。高阶从该式直接得到。

**推论。** [一荷融合 (2)](../pulse/overlap.md#结论)可对任意 $\mathcal Y_{y,R}$ 可测 $F$ 使用，将其中的 $\prod_j\sigma_j$ 换成 $\|F\|_p$，$p>1$。确实在 $\Theta$ 和近磁点处各取 $r/8$ 的真实局部代表，它们的乘积乘 $r^3$ 后各固定阶范数至多 $C_p a(r)$。应用[真实一荷的秩一预测 (4)](germ.md#一枚奇读数投到磁腿)，系数由一枚远磁腿确定，正是上述 (2) 中的 $\theta_\Phi(r)$。各固定阶位置导数同理。
