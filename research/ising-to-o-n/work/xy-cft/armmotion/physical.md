# 保留全部局部量子激发的轴向平带率

**条件定理，研究推导待复核。** 仍取三维自由 XY，$\beta_\chi$，在一列格距 $1/N_j$ 上假设[带权压强 (1)](rate.md)，固定任一自由超滤 $\mathscr U$。以下先不取磁场子空间。把[分离量子因子的原格信息](../action/information.md)传进[真空生成的物理空间](../modular/reset.md#真空生成的部分) $\mathcal K_{\rm loc}$ 后，只需测坐标轴方向的两份矩形，另一端允许换成一整张半面。此处先作格距极限，后送长深。未把两个极限交换。

## 两种读数

沿用[有限物理能量闭包](../modular/duality.md#全部有限能量) $\mathcal K$ 和单次压缩 $b(X)$。有界物理支撑的压缩及伴随保持 $\mathcal K_{\rm loc}$。记 $\mathcal R(P)$ 为所有支在某个固定紧内窗 $P_0\Subset P$ 的压缩限制到 $\mathcal K_{\rm loc}$ 后生成的冯诺依曼代数。$P$ 取开坐标矩形或开坐标半面，压缩前每枚 $X_j$ 可以是支撑内的任意量子算子，$\sup_j\|X_j\|<\infty$。两道不交的开区域给对易代数，因每一对紧内窗严格分开，用[压缩对易](../modular/duality.md#全部有限能量)。

对平面上的两块矩形
$$
       F=(0,L)\times(-D,0),\qquad
       G=(0,L)\times(a,a+D),\qquad a>0
$$
定义
$$
 \begin{aligned}
   J_{\rm p}(D,L,a)&=\sup_{\Phi,\Psi} I(\Phi:\Psi),\\
   j_0(D,L,a)&=\lim_{\mathscr U}
                 I_j(F_{N_j}:G_{N_j}).
 \end{aligned}
$$
首式取 $\mathcal R(F),\mathcal R(G)$ 上分别任意有限输出。次式为原格坐标矩形两量子因子的全部互信息，尺寸按 $N_j$ 乘回格步，允许物理误差趋零的坐标取整。取固定 $B>0$，有
$$
 \boxed{\begin{aligned}
 Z_{\rm p}(a)&=\lim_{\substack{D,L\to\infty\\D/L\le B}}
                  \frac{J_{\rm p}(D,L,a)}L
        =\lim_{\substack{D,L\to\infty\\D/L\le B}}
                  \frac{j_0(D,L,a)}L ,\\
 Z_{\rm p}(a)&\le
           \lim_{\mathscr U}N_j
                 [s_{0,*}-s_0(\lfloor aN_j\rfloor)] .
 \end{aligned}}                                                      \tag{1}
$$
该极限与 $B$ 无关，关于 $a>0$ 递减凸，在紧正间隙范围上一致。这里的物理空间与极限都允许依赖超滤。

## 物理矩形中的有限逼近

对于有界坐标矩形 $\overline P_0\subset P$，另记 $\mathcal R_0$ 为支撑只要求在 $P_0$ 内的全部压缩在 $\mathcal K_{\rm loc}$ 上生成的代数。则存在正规保幺完全正映射
$$
  \mathcal B(\mathcal K_{\rm loc})\xrightarrow{k_i} M_{d_i}
                              \xrightarrow{u_i} \mathcal R(P)
$$
使 $u_i k_i$ 在 $\mathcal R_0$ 上逐项强星趋于恒等。用网即可。

具体地，$\mathcal R_0$ 是全部 $\mathcal K$ 上相应代数的正规表示的像。用中央支撑把像正常地提升回去，可将[矩形能带的正规核分解 (3)](../modular/transport.md#从单次压缩到单位球)限制到这里。记物理能量为 $H$，$\Pi_b=\mathbf1_{[0,b]}(H)$，有
$$
     \|\mathcal R_0\ni A\longmapsto\Pi_b A\Omega\|_{\rm nuc}
                       \le C e^{C(1+b)^\delta},
            \qquad \delta=(2+\sigma)/(3+\sigma)<1.
$$
$\mathcal K_{\rm loc}$ 约化时间平移。由[矩形的短时包含](../modular/duality.md#收缩和放大)，存在 $r>0$ 使 $\alpha_t(\mathcal R_0)\subset\mathcal R(P)$ 于 $|t|<r$ 成立。取 $\mathcal B=\mathcal R(P)'$，在[实时间留白公式 (5)](../equality/phase.md#只要求实时间有一个空档)中选 $\delta<\beta<1$，有
$$
  \langle\Omega,A B\Omega\rangle
       =\langle A^*\Omega,h_r(H) B\Omega\rangle
                    +\langle B^*\Omega,h_r(H) A\Omega\rangle,\qquad
           |h_r(E)|\le C e^{-c(rE)^\beta}.
$$
对两项在 $A$ 的一侧作分带核分解，核范数可和。于是该配对是 $\mathcal R_0\bar\otimes\mathcal B$ 上的正规态。

$\mathcal B\Omega$ 稠密。事实上取有界窗压缩及其时移的有限词，在充分大的有界窗内可实现，见[真空生成空间的第一节](../modular/reset.md#真空生成的部分)。整个窗向远处开盒平移，时间还可在一个开区间内变化，所得算子都在 $\mathcal B$。以正能量和谱锥作边值唯一性，即知其向量张成在 $\mathcal K_{\rm loc}$ 内稠密。于是可照[独立副本的等距构造](../equality/phase.md#互信息和有限测量)，得一份等距 $V$ 满足
$$
       (A\otimes B\otimes1)V=V A B
                        \quad(A\in\mathcal R_0,\ B\in\mathcal B).
$$
所以 $T\mapsto V^*(T\otimes1\otimes1)V$ 是到 $\mathcal R(P)$ 的正规保幺完全正映射，在 $\mathcal R_0$ 上恒等。第一槽先作有限秩角落压缩，再在补角填入一份固定矩阵态乘补投影，即得所需的 $k_i,u_i$。

后文用到两个推论，均只涉及给定的有限表。

* 对任意一组值在 $\mathcal R(P)$ 的有限读数，能选一张值仍在 $\mathcal R(P)$ 的公共读数，各自经后处理任意精确地强星逼近这一组。先将各 Choi 矩阵的平方根在递增的紧内窗代数上作有界强星逼近，取[补足单位的公式](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)。再在一个较大的共同内窗上用 $u_i k_i$，公共读数就是 $u_i$。对开半面亦然。
* 在两块严格分开的有界矩形上，$\mathcal R(F),\mathcal R(G)$ 的空间张量积上真空联合态正规，且其对边缘乘积的相对熵等于 $J_{\rm p}$。正规性可以直接用[乘积表示](../modular/transport.md#结论)，先在 $\mathcal K$ 上作表示。限制到 $\mathcal K_{\rm loc}$ 时两侧都约化，表示通过各自中央支撑上的正规商。为看出相对熵的下界，只需数据处理。反向在[相对熵二次式 (3)](../action/information.md#相对熵二次式)中先用紧内代数张量多项式作测试。对多项式的两侧各用一份 $k_i$ 映到有限矩阵，经 $u_i$ 后各项及伴随强收敛，二次项也收敛。确实每个因子 $A$ 用 $k_i(A)^*k_i(A)\le k_i(A^*A)$，再用 $u_i$ 的反向下盖，即有乘积逼近，见[有限表的等距式 (4)](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)。对算符单位球用强星稠密，二次式的上确界可由这些表逼近。可先在 $u$ 的正紧区间上作有限分点，二次式上确界为有界凸函数，在稍大区间内由 $0,1$ 夹住，故可一致逼近，再放大积分区间。这样也适用于网。若一侧本来就是有限矩阵，上述证明只需逼近另一侧，另一侧允许为整个半面。

## 夹在严格放大的矩形之间

对每个 $0<\eta<a/2$ 有
$$
      J_{\rm p}(D,L,a)\le j_0(D,L,a)
                   \le J_{\rm p}(D+2\eta,L+2\eta,a-2\eta).          \tag{2}
$$
左边先取紧内支撑的有限读数。在 $\mathcal K$ 上用[矩形对偶和同时实现](../modular/duality.md#收缩和放大)，能在实际稍大的格点矩形中强实现各个有限向量表。要提升正规商上的保幺完全正映射，先提升到相应中央支撑角，再给补角加一份固定矩阵态。按[Choi 矩阵的共同实现](../modular/matrix.md#同时实现所有矩阵单位)可用同一组有限输出，足以使每份有限联合态在超滤下任意接近。再从紧内部逼近一般读数，得左边。

右边取[全部原格读数上界 (1)](../action/information.md#矩形与测试代数)，两侧的上界代数各用相关矩形稍扩后的压缩所生成的代数，仍留在 $\eta$ 以内。相对熵中联合态、乘积态都以 $\Omega$ 读取，故都通过前述两个中央支撑，限制到 $\mathcal K_{\rm loc}$ 后数值不变。用上一节第二项再向外扩到各侧余量 $\eta$，即得 (2)。

## 存在性与连续性

现在可以采用[磁矩形率](rate.md#任一好矩形的复制)的证明。所有时空代数改成上述 $\mathcal R$，只使用平移、静止矩形嵌套和总相关熵。具体如下。

* (2) 左边及[固定格距的上界 (4)](rate.md#固定原格上先拉长再加深)给
  $$
     J_{\rm p}(D,L,a)
       \le (1+\lambda)L
           \lim_{\mathscr U} N_j [s_{0,*}-s_0(\lfloor aN_j\rfloor)]
                               +C_{B,\lambda} L^\sigma
  $$
  对 $L\ge1,\ D\le BL$，固定 $\lambda>0$ 成立。取整时可取间隙为下整。对任意其它 $o(1)$ 偏移，原率的递减凸性和左邻域一致有界给相同极限。
* 在同一侧重复一份读数，间隔 $\lambda L$，它与全部前段读数的互信息至多 $C_{B,\lambda}L^\sigma$。确实只在每个固定重复数上用 (2) 左边的强实现方法，再用[真外部估计 (9)](../action/direct.md#任意两层矩形)，常数不依赖重复数。故给一份好矩形可复制到任意更大的矩形，损失除以 $L$ 后趋零。这证明 $J_{\rm p}/L$ 的共同极限存在。
* 两对分别嵌套的矩形仍有互信息的四角交错差非负。分别选择两个负项的有限输出。在两侧各用上述公共读数逼近。对这对公共读数作各自较小测试的后处理，两次数据处理的交错差非负，因把两侧通道作等距扩张后它是两份环境给定两输出的条件信息。两个小测试的联合态按原来固定的维数收敛，故可用小矩形的互信息上盖。两个大测试的联合态直接用大矩形的上确界上盖。每个负项对大的一侧再取其相应后处理，故下界住相应的原测试至任意小误差。令误差趋零即得所需的四角比较。

由第三项把两侧各朝对侧加深 $h$，从间隙 $a+h$ 开始，仍得 $Z_{\rm p}(a-h)+Z_{\rm p}(a+h)\ge2Z_{\rm p}(a)$。随间隙递减由放大深度即知。由此与[有限网格比较](rate.md#凸性与严格正性)得连续性及一致性。最后在 (2) 先送长深，再令 $\eta\downarrow0$，完成 (1)。

## 只测一张物理半面

记
$$
            \mathcal N_a=\mathcal R(\{y>a\}).
$$
完全同[单边试验的第一行](probe.md#普通矩形的公式)，有
$$
 \boxed{\quad
       \lim_{\substack{D,L\to\infty\\D/L\le B}}\frac1L
              \sup_{\Phi:M_k\to\mathcal R(F)}
                     I(\Phi:\mathcal N_a)=Z_{\rm p}(a).
       \quad}                                                        \tag{3}
$$
下界用 $J_{\rm p}$ 即够。为看出上界，取固定 $0<\lambda<1$，以 $(1+\lambda)L$ 为周期沿横向平移第一侧读数。给定一份 $\Phi$，将另一侧半面换成一块足够大的固定矩形，信息任意接近。再复制 $n$ 次，另一侧所有被平移的矩形同在横长 $n(1+\lambda)L+O(1)$ 的一块大矩形内。由[单边链式 (3)](probe.md#普通矩形的公式)及上节对同侧全部前段的估计，除以 $n$ 后得到
$$
             I(\Phi:\mathcal N_a)
                 \le (1+\lambda)L Z_{\rm p}(a)+C_{B,\lambda}L^\sigma.
$$
再送长深和 $\lambda$ 即得。此处的半面只收集同一时间零平面的有界支撑压缩，并没有要求它在 $\mathcal K_{\rm loc}$ 上具有几何的模作用。
