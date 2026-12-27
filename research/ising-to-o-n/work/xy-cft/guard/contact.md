# 把维三点态延到整球的真磁微分

**G31，固定共形聚点上的推导，待复核。** 接[有限表的小帽估计](../screening/boost.md#有限表的常数)、[单腿减项](../isolation/insertion.md#单磁腿附近)和[保球分次的外点态](../rayleigh/cartan.md#球外点态的记号)。对光滑真表，任意维三不变标量初级 $Z$ 都给从真场外形式到整个 $S^3$ 上光滑三密度余链的链映射。对数接触的校正只用原式少一枚群速度、多一枚局部磁振幅微分。对原近闭四形式，可在检测窗内部任取一点作读数。此处未证明读数为零。

## 挖帽而不要求远离磁窗

球面用圆度量，体积记 $dx$，以该体积识别三密度与函数。取[有限表 (4)](../screening/boost.md#有限表的常数)的光滑磁读数 $F$，按固定字母函数 $f$ 线性，令 $P=C N^C\|f\|_{L^p(q)}$，$p>1$。$C$ 可随所用固定阶数和基场改变。容许有多项式项数的和与紧参数上的积分，按各项上界之和计费。更一般地，容许固定次代入光滑磁场运动或对有限份磁窗作固定次普通微分。群作用 $V_g F=F(\Phi^g)$，$\Phi^g(x)=\lambda_g(x)^\Delta\Phi(gx)$，$\lambda$ 是长度因子。记三点数 $a$ 为平直单位下
$$
    \langle Z(z)\phi^i(x)\phi^j(y)\rangle
      =a\delta_{ij}\frac{|x-y|^{3-2\Delta}}{|x-z|^3|y-z|^3},
         \qquad l=4\pi a .
$$
对光滑函数 $h$，$E_h$ 表磁方向 $\Phi\mapsto h\Phi$ 的一阶导数，$\mathbb E$ 表概率期望。$F_{>r,x}$ 表把 $F$ 的每个磁窗在以 $x$ 为心、圆半径 $r$ 的帽内置零。群速度若已经代入，先把它们移到窗上再挖。则有光滑密度 $A F,B F$，
$$
 \boxed{\begin{aligned}
   \int h(x) A F(x)\,dx&=\mathbb E E_h F,\\
   \langle Z^{\rm round}(x)F_{>r,x}\rangle
       &=l\log(1/r)\,A F(x)+B F(x)+O(P r^\eta).
 \end{aligned}}                                                       \tag{1}
$$
第二行在 $0<r\le N^{-C_0}$ 成立，$\eta>0$ 可固定。两密度以及余项的上界（分别为 $P$ 和 $P r^\eta$）可取预定任意固定阶的圆导数。与支撑正离时 $A$ 为零，$B$ 是普通点态。

说明第一行。把 $F$ 写成对有限窗值 $S_j=\Phi(v_j)$ 的函数，用 $\partial_jF$ 表窗值微分。对任一这种读数 $G$，分布 $u\mapsto \mathbb E[\phi^i(u)G]$ 光滑，各固定阶至多 $P$。事实上测试窗在 $L^2(S^3)$ 下由二点可积和磁矩界控制，转动微分可移到 $G$，仍有[群导数上界](../rayleigh/group.md#表和检测)。用球面 Sobolev 嵌入即可。于是
$$
               A F(x)=\sum_{i,j}v_j^i(x)
                            \mathbb E[\phi^i(x)\partial_j F].
$$
右端是光滑配对，无需为磁点本身指定普通概率变量。

## 短距离误差

在 $x$ 周围用保向共形坐标，中心处长度一。以下可在平图用球形孔，圆孔等于半径 $r+O(r^3)$ 的平孔。取 $1<u<p$，$b=3-\Delta$，$r_0=N^{-C_0}$ 充分小。对 $r\le r_0$，挖帽改变量在 $L^u$ 至多 $P r^b$，扣掉一次微分后至多 $P r^{2b}$。这对预定的固定阶导数也成立。确实按[删帽的比值上盖](../screening/boost.md#有限表的常数)，整段插值的概率比至多是各窗改变量绝对值之和乘固定常数再取指数。所有窗改变量的次高斯尺度之和至多 $C N^C r^b$，可付其任意所需的固定矩。两次微分的 Taylor 余项再乘两枚改变量，方向求和只付多项式。此处也允许掩膜只改帽内任意可测部分。

若 $G=\partial_j F$，则
$$
       \langle \phi^i(x)G_{>r,x}\rangle
             =\mathbb E[\phi^i(x)G]+O(P r^{3-2\Delta}).
                                                                    \tag{2}
$$
先把磁点换成半径 $\delta\ll r$ 的光滑单位质量平均，矩代价 $C\delta^{-\Delta}$。把 $G-G_{>r,x}$ 按半径从 $r$ 降到 $O(\delta)$。一层 $s$ 的读数只在 $s/2$ 以外，磁平均可改成该尺度的小球面代表，矩费用 $C s^{-\Delta}$，乘层差 $P s^{3-\Delta}$ 可和。最后 $O(\delta)$ 的帽用普通 Hölder，送 $\delta$ 至零即得 (2)。这里及下文对正离点用[有限带的真代表](../oddgain/fixed.md#有限带在真球上的矩)。

对 $r<|y-x|<r'$，$r'\le 2r$，考察半径 $r$ 和 $r'$ 的两份 $Z$ 配对之差。把新增环按 Taylor 取一次项，其中 $\partial_j F$ 可用 $(\partial_j F)_{>8r,x}$。两种误差都支在半径 $r$ 外，与 $Z$ 配对至多 $P r^{2b-3}$。固定 $8r\le r_0$，一次项中的
$$
      Z(x)\phi^i(y)-a|y-x|^{-3}\phi^i(x)
$$
在半径 $4r$ 的球面代表有任意固定阶矩代价 $C r^{-3-\Delta}$，且奇层低于 $\Delta+\eta$ 的投影为零，取充分小的 $0<\eta<\min(1,3-2\Delta)$。前者可用两只互离小球的代表相乘再预测，后者用[三点数及最低奇层](../isolation/insertion.md#单磁腿附近)。传播至 $s\ge8r$ 再多因子 $C(r/s)^{\Delta+\eta}$，由[弱矩预测 (2)](../multiplication/weak.md#固定带以上的预测)，可取 $u$ 的对偶阶。

把外测从 $8r$ 逐层挖到 $r_0$，各层 $s$ 代价 $P s^b$，终端代价 $P$。乘环体积，上述减项后的总费用
$$
       C P r^\eta\left(r_0^{-\Delta-\eta}
            +\sum_{8r\le s\le r_0}^{\rm dyadic}s^{3-2\Delta-\eta}\right)
               \le C N^C P r^\eta .
$$
把 $P$ 中的多项式加大一次即可。余下的单腿主项按 (2) 和窗的一次 Taylor 展开为
$l\log(r'/r)\,A F(x)+O(P r^\eta)$。求和得到 (1)，终端的点态配对至多 $C P r_0^{-3}$，仍可并入原多项式。圆转动可把 $x$ 移回固定点，转动后的各阶微分只作用于原窗及已经代入的速度，故同一证明给所需空间微分。尤其不必对硬孔的边界逐次求导。

## 接触在余链上的原函数

若 $y=g^{-1}x$，$\lambda=\lambda_{g^{-1}}(x)$，有
$$
 \begin{aligned}
      A(V_g F)(x)&=\lambda^3 A F(y),\\
      B(V_g F)(x)&=\lambda^3\big(B F(y)-l\log\lambda\,A F(y)\big).
 \end{aligned}                                                     \tag{3}
$$
第一行由 $V_g E_h F=E_{h\circ g^{-1}}V_g F$。第二行由孔在原图中等于以 $y$ 为心半径 $\lambda r$ 的帽，容许边缘厚度 $O_g(r^2)$。这种边缘改变在前段的减项证明中只把一次项改在相同薄环上，高带误差仍至多 $O_g(P r^\eta)$，单腿主项改变 $O_g(P r)$。于是 (3) 对每个固定 $g$ 成立。

令 $\Omega$ 是先在光滑磁窗上作出的 $k$ 形式，$d_\Phi$ 用全部窗变量作外微分，最后才把场运动 $X_1,\ldots,X_k\in\mathfrak g$ 代入。该代入的外微分正是李代数余链微分。将 $A,B$ 逐系数作用于代入后的值。再定义三密度值的 $k-1$ 余链
$$
 \int h(x)(C\Omega)(X_2,\ldots,X_k)(x)\,dx
              =\mathbb E\big[\Omega(E_h,X_2,\ldots,X_k)\big] .
$$
此处 $E_h$ 在槽中指速度 $h\Phi$，$k=0$ 时取 $C=0$。用 (1) 首行的单腿办法给出光滑密度及多项式界。密度表示上的微分记 $d_\rho$，$\rho_X=-X\cdot\nabla-\operatorname{div}X$，并记
$\sigma_X=(\operatorname{div}X)/3$。$\sigma$ 按无权函数表示是闭一余链，由长度乘法律求导即得。于是
$$
 \begin{aligned}
      A(d_\Phi\Omega)&=d_\rho C\Omega+C(d_\Phi\Omega),\\
      B(d_\Phi\Omega)&=d_\rho B\Omega+l\sigma\wedge A\Omega .
 \end{aligned}                                                      \tag{4}
$$
第一行把 $E_h$ 放在外微分的首槽，取期望。普通生成元导数期望为零，$[E_h,X]=E_{Xh}$ 给密度微分的系数项，因为 $\int h\rho_X f=\int (Xh)f$。其它括号给相应的余链括号项。第二行由 (3) 逐槽微分。故
$$
 \boxed{\qquad
       T\Omega=B\Omega-l\sigma\wedge C\Omega,\qquad
                T(d_\Phi\Omega)=d_\rho T\Omega .
        \qquad}                                                     \tag{5}
$$
确实 $d_\rho(\sigma\wedge C\Omega)=-\sigma\wedge d_\rho C\Omega$。校正需要知道非共形方向 $E_h$ 的原式，不能从群上的任意四余链直接读出。

## 对四面体读数的效果

取[有孔表 (4)](../comparison/star.md#循环与得分)在满上端生成的真窗四形式，先按[定球换图 (1)](../rayleigh/cartan.md#读数和支撑)放入 $B_{1/4}$，记为 $\Omega$。这里保留原来的真窗外微分，暂不作只在李代数上的投影。对满上端的 $d_\Phi\Omega$，字母系数在所用实矩中指数小，因为仍是[完整环上的五次混差](../comparison/star.md#在未读块之间找一段完整环)，余下各槽只要代入窗微分。故 (1)、(4) 的上界使 $d_\rho T\Omega$ 连同所需固定阶导数指数小。若换用[薄壳](../operator/mantle.md#局部三形式与换壳)，同理把误差换为该处的 $N^C e^{-cw}$。

在圆图取南极 $p$，$\xi=D\wedge P_1\wedge P_2\wedge P_3$。对每个 $x\in S^3$，选 $k\in SO(4)$ 使 $kp=x$，令 $\xi_x=\operatorname{Ad}_k\xi$，选择无关，因为稳定子 $SO(3)$ 保持 $\xi$。则
$$
 \boxed{\qquad
       (T\Omega)(\xi_x)(x)
             =2^{-3}J(\Omega(\xi))+O(e^{-cN})
             =\tfrac1{24}J(H)+O(e^{-cN}).
           \qquad}                                                  \tag{6}
$$
证明在密度值余链上沿 $1$ 到 $k^{-1}$ 的有界长转动路作右平移。Cartan 公式给首尾差为一份 $d_\rho$ 加上在 $d_\rho T\Omega$ 上的固定有界积分。前者在 $\xi$ 和 $p$ 上为零，因为 $\rho_{P_i}$ 在 $p$ 的点值为零，$\rho_D$ 在该点给三倍，正好是[李代数链边界 (4)](../weakform/tetrahedron.md#读数和转移公式)。后者指数小。首项在 $p$ 的值用[球面点态归一 (4)](../rayleigh/cartan.md#球外点态的记号)及[四面体检测 (3)](../weakform/tetrahedron.md#读数和转移公式)给出。

结论 (6) 允许在赤道和原窗内测同一个数。仅靠 (5) 的密度值闭性仍不够。例如把 $\mathfrak{so}(4,1)$ 按 $\mathfrak{so}(4)$ 与四维推进分解，取推进体积形式乘常圆密度，在任一转动槽上为零。所得相对四次余链是闭的，因为推进空间只有四维。在 $\xi$ 上只读四枚推进投影，给非零值。这只是一份密度余链，未断言它来自真表。
