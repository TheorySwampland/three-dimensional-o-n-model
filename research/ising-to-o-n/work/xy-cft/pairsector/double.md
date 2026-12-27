# 一枚单态标量或真应力的全部点矩决定磁场

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$ 的共形不动磁聚点。按一色二点 $|x-y|^{-2h}$ 定标，$h=\Delta$。用[真应力子网](neutral.md)、[双盘物理搬运](sector.md)、[物理首层](../screening/low.md)、[乘积真空的首项](../hitting/first.md)及[跨场压缩](../screening/rebuild.md)。这里不把物理真空生成空间等同于磁场空间。

## 结论

设 $P_1,P_2$ 是两份上述聚点。下列任一条件即给出 $P_1=P_2$。

* [平移 Ward 定标的真应力](../oddgain/fixed.md)的全部欧氏互离点矩相同。
* 两场各有一份维数为正、单位二点、空间标量且内部单态的实初级，两份初级的全部欧氏互离点矩相同。特别可以取[首个单态标量 $\varepsilon$](../oddgain/simple.md)。

不必另给 $h$、纯一色矩或任一混合磁矩。单个不动场中，[应力词空间](neutral.md#应力词空间)及对应双锥子网满足
$$
    \boxed{\qquad
       \mathcal L=\mathcal H^{O(2)},\qquad
          \mathcal A_T(B)|_{\mathcal H}=M(B)^{O(2)} .
            \qquad}                                                \tag{1}
$$
这里 $\mathcal H$ 是磁空间，$M$ 是原磁网。上述任一标量的球内词闭包也恰是这个单态空间。各项都只讨论同一场或两场判等，不从它们单独推导全格距收敛。

## 两槽之间的正规映射

由[一枚标量读出应力](neutral.md#一枚非恒定单态标量读出真应力)，只须从真应力各阶点矩相同开始。沿用该页 $\mathcal L_i,W_{ji},E^{ji}$ 的记号。物理空间为 $\mathcal K_i$，物理时间零盘代数记 $\mathcal R_i(D)$。在同一场内也取 $i=j$，此时 $E^{ii}$ 为应力子网的期望。

对两个固定开盘 $D,F$，将第二盘沿第一空间轴平移 $R$，记平移为 $\alpha_{i,R}$。$R$ 充分大时置
$$
 \begin{aligned}
       \mathcal B_i&=\mathcal R_i(D)\bar\otimes\mathcal R_i(F),
        &o_i&=\Omega_i\otimes\Omega_i,\\
       \pi_{i,R}(A\otimes B)&=A\alpha_{i,R}(B),
        &\omega_{i,R}&=\omega_i\circ\pi_{i,R},\\
       T_R^{ji}&=\pi_{j,R}^{-1}E^{ji}\pi_{i,R}.
 \end{aligned}
$$
乘法是[正距分裂同构](../pulserow/annular.md#两个严格分开的边界)。$E^{ji}$ 将两盘之并送入相应的两盘之并，由[两盘补集的路径证明](../screening/rebuild.md#两场之间的局域映射)。确实[内外部期望 (3)–(4)](neutral.md#一只盘中的有界代数)都有同一真空向量公式。在与两盘正离的小盘外部取值时，可沿两盘补集由相邻开交上的循环性识别各次提升，再由[不连通片的精确对偶](../cofinal/exact.md#所有边界位置的对偶)即得。不要求值已在两个应力子代数的并中。

实际上有
$$
             T_R^{ji}=T^{ji}
                      \quad\text{在充分大的整个 }R\text{ 段上}.   \tag{2}
$$
取[两场共用的收缩 (5)](neutral.md#共用的局部平移)搬动第二盘 $b$，记为 $S_i,S_j$。先在略大的盘内运算。由 $E^{ji}$ 的双侧模性质，
$$
      (1\otimes S_j)T_R^{ji}(A\otimes B)
          =(\operatorname{id}\otimes\alpha_{j,b})T_{R+b}^{ji}(A\otimes B)
                                                           (1\otimes S_j).
$$
左边同样可将 $S_j$ 移到右侧，因为[全部物理荷的搬运 (1)](sector.md)对整个第二盘成立。对所有允许的小时间平移参数作同一比较，在乘积真空上用第二槽时间正谱和非零真空系数去掉 $S_j$，见[两次独立平均](translate.md#两次独立平均)末段。分段并用正规性得 (2)。

由 $E^{ji}$ 的定义有
$$
 \omega_{j,R} T^{ji}=\omega_{i,R},\qquad
 T^{ij}T^{ji}=T^{ii},\qquad
 T^{jj}T^{ji}=T^{ji}T^{ii}=T^{ji}.
$$
真空趋于乘积态使各映射保持乘积真空。压到乘积向量，有共同的部分等距
$$
      V_{ji} Z o_i=T^{ji}(Z)o_j,\qquad
      V_{ji}^*=V_{ij},\qquad V_{ji}^*V_{ji}=V_{ii}.
                                                                    \tag{3}
$$
确实，完全正性给出收缩。$T^{ii}$ 是一个条件期望，其固定元由原来的期望及分裂同构给出。$T^{ji}$ 在此固定代数上是到目标固定代数的保态同构，且在原期望的核上为零，遂得 (3)。盘的扩大相容使 (3) 在任何固定盘上给出相同的算子，各盘的真空均循环。在 $i=1,j=2$ 时，记 $V=V_{21}$。乘法域给
$$
              V T^{11}(Z)=T^{21}(Z)V\qquad(Z\in\mathcal B_1).
                                                                    \tag{4}
$$
同样可将 $1,2$ 对调。

$V$ 交织两槽各自独立的物理共形酉。简述[乘积模群的论证](../screening/rebuild.md#乘积真空上的部分等距)。在每一对盘的真空图核心上，(3) 及保持伴随给出两份 Tomita 作用同 $V$ 的交织，$V^*$ 同理。取图闭包，再在两个空间的直和上用 $V,V^*$ 构成的自伴非对角块，得乘积模群交织。固定一只盘而改变另一只，其同参数模群的商生成[各自的共形作用](../hitting/separate.md#两槽的独立共形运动)。

## 最低层的对角和

由[真空差首项 (1)–(2)](../hitting/first.md#结论)，在两份单位盘取正整数 $R$ 时，有非零正规泛函 $\ell_i$，满足
$$
    R^{2h_i}(\omega_{i,R}-\omega_{i,\otimes})\longrightarrow \ell_i
                     \quad\text{在前对偶范数中},\qquad
    |\ell_i(Z)|\le C\|Zo_i\|^{1/2}\|Z^*o_i\|^{1/2}.
                                                                    \tag{5}
$$
因 $T^{ji}$ 同时保持上述两份态，两向使用即得 $h_1=h_2=:h$，且 $\ell_j T^{ji}=\ell_i$。例如若 $h_1<h_2$，在 $T^{21}$ 上按 $R^{2h_1}$ 放大，右侧首项非零而左侧趋零。

在第 $i$ 份场中记两实色为 $\phi_i^a$，$a=1,2$，球心单位向量记 $m_{i,a}$。[物理首层 (1)](../screening/low.md#结论)给出物理径向能量 $h$ 层恰为这两枚向量。故在两槽分别为 $h$ 的四维空间上，$V$ 由一张收缩矩阵 $M_{cd,ab}$ 给出。由各槽独立共形交织，对任意一对实紧支 Gevrey 窗 $f,g$ 有
$$
  V\big(\phi_1^a(f)\Omega_1\otimes\phi_1^b(g)\Omega_1\big)
   =\sum_{c,d} M_{cd,ab}
                    \phi_2^c(f)\Omega_2\otimes\phi_2^d(g)\Omega_2 .
                                                                    \tag{6}
$$
因为各色单场空间正是该球心向量的共形轨道闭线性包，两场同色二点和标量律相同，见[单场轨道](../hitting/separate.md#最低层上的两种可能)。

取 $f=g$ 在单位盘开发展内且积分一，对 $\phi_i^a(f)$ 作高度 $n$ 的实奇谱截断，记其物理提升为 $A_{i,a,n}$。由[有界读数的极限 (2)](../hitting/first.md#一对有界的横色读数)及异色反射，
$$
             \ell_i(A_{i,a,n}\otimes A_{i,b,n})\longrightarrow\delta_{ab}.
$$
将 $T^{21}(A_{1,a,n}\otimes A_{1,b,n})$ 与
$\sum_{c,d} M_{cd,ab} A_{2,c,n}\otimes A_{2,d,n}$ 相减。由 (3)、(6) 其乘积真空向量趋零，伴随真空向量一致有界，故 (5) 给
$$
                  \sum_c M_{cc,ab}=\delta_{ab}.
$$
亦即对 $\mathbf d=\sum_a e_a\otimes e_a$，$M^*\mathbf d=\mathbf d$。收缩性给 $M\mathbf d=\mathbf d$，并由 (3) 得两份 $V_{ii}$ 都固定这份向量。此处未要求两个内部正交群在 $V$ 下已相认。

## 在压回磁空间后交织一个二次插入

令 $p_i$ 为 $\mathcal K_i$ 到磁空间 $\mathcal H_i$ 的投影，记
$$
   V_{\rm m}=(p_2\otimes p_2)V|_{\mathcal H_1\otimes\mathcal H_1},
   \qquad Z_i(f,g)=\sum_a \phi_i^a(f)\otimes\phi_i^a(g).
$$
$V_{\rm m}$ 交织各槽时空平移且保持乘积真空。对实 Gevrey 窗有
$$
              V_{\rm m} Z_1(f,g)= Z_2(f,g)V_{\rm m}
                             \quad\text{在共同光滑能量域上}.        \tag{7}
$$
该域用两份磁时间能量之和取任意幂的定义域之交。由[磁场能量块](../modular/local.md#两端留白)，每一项都在该域连续作用，且 $Z_i$ 在此对称。无须假设两色实时间场对同一窗强对易，也不要求 $Z_i$ 本质自伴。

取两盘含各自窗支撑。以 $Z_{1,n}$ 表对两因子分别奇谱截断后作物理提升再相加的有界算子，置
$$
          L_{1,n}=T^{11}(Z_{1,n}),\qquad L_{2,n}=T^{21}(Z_{1,n}).
$$
两者自伴，$V L_{1,n}=L_{2,n}V$。由 (3)、(6) 和对角和已固定，
$$
                           L_{i,n}o_i\longrightarrow Z_i o_i .
                                                                    \tag{8}
$$
在各槽分别取与该盘严格类空的小双锥，其中的磁有界算子作短时光滑平均后取物理提升。令 $C_i$ 为这类算子的张量积。它与 $L_{i,n}$ 对易，且在磁空间上同 $Z_i$ 在光滑域交换，因其两槽均同各磁场谱酉交换。于是 (8) 也给 $L_{i,n} C_i o_i\to Z_i C_i o_i$。

在 $\langle C_2 o_2,V L_{1,n} C_1 o_1\rangle$ 中将 $L_{1,n}$ 交织后移到左端，再取极限，得到
$$
       \langle C_2o_2,V_{\rm m} Z_1 C_1o_1\rangle
          =\langle Z_2 C_2o_2,V_{\rm m} C_1o_1\rangle .
$$
两端的 $C_i o_i$ 在线性张成后均为共同能量图核心。先用每个小双锥的磁循环性在 Hilbert 范数逼近，再对两槽各自作固定宽度的时间平滑，最后趋零即可。故得 (7)。这一步只从外侧局域制备读一次收敛，避免移走对任意高能物理荷的无界截断。

## 用第二槽选择任意配对

迭代 (7) 并用 $V_{\rm m}o_1=o_2$、$V_{\rm m}^*o_2=o_1$，可得相同的任意有序 $Z$ 词矩。于是对任意阶 $k$，两场的下列核相同：
$$
             \sum_{a_1,\ldots,a_k}
                 \left\langle\prod_{j=1}^k\phi_i^{a_j}(x_j)\right\rangle
                 \left\langle\prod_{j=1}^k\phi_i^{a_j}(y_j)\right\rangle .
                                                                    \tag{9}
$$
先在两槽各自作实时间测试，Gevrey 阶取在 $(1,1/h)$，再作一般光滑逼近。随后各自按正谱延拓到有序欧氏片，并以解析性放到两槽各自任意互异的欧氏点。两槽的坐标彼此独立。

奇数阶原矩即为零。偶数阶任给一份配对 $\mathfrak p$，在第二槽为每对选一只互离小球，使这一对中的两个点在各自的球中相距 $s$。将 (9) 乘 $s^{kh}$，送 $s\downarrow0$。每一对按球内真空投影给 $\delta_{a_j a_l}$。严格地讲，可用各自的距离依次取极限，每次只用一球伸缩半群的强极限及球外固定配对。因此两场的第一个磁矩张量同
$\prod_{(j,l)\in\mathfrak p}\delta_{a_j a_l}$ 的缩并均相同。

这些张量张成实 $O(2)$ 不变张量。复化后在 $e_1\pm i e_2$ 的基中，旋转不变只留正负数目相同的项。任意一项先将正负两两分组，每一对是 $\delta$ 加减 $i$ 乘面积形式。再取反射偶部，只留偶数份面积形式，而两份面积形式的积是两种 $\delta$ 配对之差。故全部磁矩相同。互离磁核无额外接触质量，局部指数矩给矩确定性，得到 $P_1=P_2$。

## 真应力生成全部单态

只取一个场，省略下标。由上面单场版本的 (6)，$V_{ii}$ 固定
$\sum_a\phi^a(f)\Omega\otimes\phi^a(g)\Omega$。我们把第二槽作为[移远的第三盘](../hitting/even.md#一只移远的第三盘)使用。

取两个任意实 Gevrey 窗 $f,g$，另取 $k$ 使单色真空向量 $\phi^a(k)\Omega$ 非零。取三份场的有界奇谱截断 $A_{a,n}, B_{a,n}, C_{a,n}$，分别按 $f,g,k$ 取值，均作物理提升。用一只大盘包住前两份，再在其严格类空处取有界物理算子 $L$，置 $D=L-E(L)$。记 $C_{a,n,R}=\alpha_R(C_{a,n})$，移远至与这三份固定读数皆类空。则
$$
 \begin{aligned}
  &\left\langle \sum_a A_{a,n} C_{a,n,R}\Omega,\,
                         D\sum_b B_{b,n} C_{b,n,R}\Omega\right\rangle\\
      &\hspace{15mm}\longrightarrow
                \sum_{a,b}\omega(D A_{a,n} B_{b,n})\,
                                      \omega(C_{a,n} C_{b,n})
                      \qquad(R\to\infty).
 \end{aligned}                                                      \tag{10}
$$
这里用相距趋于无穷时的真空乘积律。第二因子由反射及换色为 $\delta_{ab}$ 乘同一正常数 $c_n$，且 $\lim_n c_n>0$。

由于 $p_{\mathcal L}D p_{\mathcal L}=0$，(10) 左侧在先送 $R$、再送 $n$ 后为零。具体对任意固定 $Z$，
$$
       \lim_R\|(1-p_{\mathcal L})\pi_R(Z)\Omega\|
                    =\|(1-V_{ii}) Z o\| ,
$$
用 (2)–(3) 对输入和期望像分别取范数即可。两组求和的乘积真空向量在 $n\to\infty$ 时均趋向已被 $V_{ii}$ 固定的对角和，故两组向量范数有界、投出 $\mathcal L$ 的部分趋零。右侧撤去截断时，将第一枚读数移到 $D^*\Omega$ 一侧，它与 $D$ 交换，故只用两份截断各自在真空上的强收敛。磁空间上的场词定义域含一切所用的磁词，故
$$
       \left\langle D^*\Omega,\sum_a\phi^a(f)\phi^a(g)\Omega\right\rangle=0 .
$$
因 $D^*\Omega=(1-p_{\mathcal L})L^*\Omega$ 且小盘的物理真空循环，得每个这样的和都在 $\mathcal L$。

由有序时间延拓及球图，相应的球内向量 $\sum_a[\Phi^a(x)\Phi^a(y)]$ 在纯应力词闭包中。现在在任意一组按对缩并的点词中，用互离小球分别包住每一对。每只球中用纯应力词强逼近该对，替换一只球时保持其余球不动。原单位球反射范数仍给逼近，因为该小球及其反演像有正距，其余互离点固定，可用[两端配对](../stress/radial.md#两个任意径向态的分离配对)，亦可把其余固定插入按[有限能真球面读数](../oddgain/fixed.md#有限带在真球上的矩)放在小球中。逐次按应力词闭包的闭性即得整份配对词在 $\mathcal L$ 中。此处先在各个配对能分球的一份非空开集上运算，再以任一正交向量作测试，由实解析性推广到所有互离位置，见[径向磁对及其余插入](../hitting/even.md#径向磁对及其余插入)。由上述不变张量的张成性，全部内部单态都已取得。反向包含因真应力是内部单态而成立。

于是 (1) 首式成立。对磁双锥代数中的不动元，其真空向量在 $\mathcal L$，故物理提升由[应力子网期望 (3)](neutral.md#一只盘中的有界代数)固定。反向一份应力子网元先是物理紧群不动元，在磁空间的限制与其每份内部旋转、反射共轭的真空向量相同，由真空分离相等。这给 (1) 第二式。最后按[一枚标量的真应力投影](neutral.md#一枚非恒定单态标量读出真应力)，任一上述标量的纯词闭包也含所有应力词，用同样的小球替换便得其闭包也是 $\mathcal H^{O(2)}$。
