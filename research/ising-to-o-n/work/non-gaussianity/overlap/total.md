# 宽纪录上一根弱腿与全部无迹张量的物理矩

**研究推导，待复核。** 用[宽纪录的弱腿最高项](broad.md)的假设。三维零场最近邻单位球面，$N=3,4$，偶周期磁化率端点的同温周期热力学极限，W、$3/2<\rho<2$ 的宽二荷纪录、向外幂、有效尺度和已选定的合格初表 $q$。另保留[余图的圈时间上界](../fock/stock.md)所需的未中心化模板。测量区域在未动开侧，**不要求**在这个宽纪录上二荷核局部可积。

## 物理矩

取光滑非负紧支磁窗 $f$，任意非负弱端 $W$ 归一至 $V_q(W,f)=1$。写
$$
   G=\lim K,\qquad p_g=G*g,\qquad h(g)=\lim V_q(W,g),\qquad
            \alpha=1/\sqrt2,\qquad m=s^3 b_s .
$$
这里 $K$ 为原图以 $g_s$ 定标的磁核。$g$ 是任一固定光滑窗，$|g|\le C f$，取共同子列。$g$ 支于 $D\Subset\{f>0\}$ 时有 $h(g)=\int h(z)g(z)\,dz$，见[真实终点](../frame/restart.md#结论)。位置以 $s$ 为单位，$d\mathbf x$ 在格上为各处 $s^{-3}$ 倍计数的乘积。真点 $x_i$ 在 $D$ 内且各自的第一坐标互离。以下均按这种开集中的连续紧支测试取极限。

$X^a=\sqrt2\,s^a$，含实际半径，体窗权含 $s^{-3}/\sqrt{g_s}$。每处任选一个复对称无迹矩阵 $T_i$，令
$$
   D_i=\frac{s_{[s x_i]}^\top T_i s_{[s x_i]}}{b_s},\qquad
   P_{I,s}=\left\langle\prod_{i\in I}D_i\right\rangle_q,\qquad
   [F_{I,s}(g)]_{ab}
        =\left\langle X^a(W) X^b(g)\prod_{i\in I}D_i\right\rangle_q .
$$
这里的下标 $I$ 表真点的集合。$[s x_i]$ 表相应格点。沿子列令 $P_{I,s}\,d\mathbf x\to P_I(\mathbf x)\,d\mathbf x$，$P_\varnothing=1$。每个 $P_I$ 局部有界，由[多平面最高项](leading.md#位置颜色及结论)在源为零处及无迹矩阵的线性张成即可。

对非空有序列 $\pi=(i_1,\ldots,i_k)$，各编号不同，写
$$
   T_\pi=T_{i_1}\cdots T_{i_k},\qquad
   b_{\pi,g}(\mathbf x)=
        \alpha^k h(x_{i_1})
        \prod_{\ell<k}G(x_{i_\ell}-x_{i_{\ell+1}})\,p_g(x_{i_k}).
$$
空列时 $T_\varnothing=I_N$，$b_{\varnothing,g}=h(g)$。则
$$
 \boxed{\qquad
     F_{I,s}(g)\,d\mathbf x\ \longrightarrow\
       \sum_{A\subset I}\ \sum_{\pi\in\mathfrak S_A}
            b_{\pi,g}(\mathbf x)\,T_\pi\,P_{I\setminus A}(\mathbf x)
                                                   \,d\mathbf x .
       \qquad}                                                      \tag{1}
$$
不带弱端的各个 $P_J$ 保留原值。只要这些表是[分离的高斯值](../frame/rigid.md#分离词)，右端就是全部缩并的 Wick 公式，弱端的首行按 $h$。左边没有删去任何布在真空圈上的标记。这一点与[只留主路的矩阵式](projection.md#结论)不同。

## 只差各个终端行

记 $F_I(g)$ 为左边的任一测度极限。固定若干第一坐标互离的小盒，在盒积上有局部有限的矩阵值测度 $A_{I,i}$，与 $g$ 无关，使
$$
       F_I(g)=h(g) I_N P_I(\mathbf x)d\mathbf x+
                       \sum_{i\in I}p_g(x_i)\,A_{I,i}(d\mathbf x) .   \tag{2}
$$
确实，先令各处矩阵由实锥的零方向平方张成。取任一终端轴 $e$，纵轴与它正交，源为 $r e g$，读 $r$ 的一次项。[宽纪录横源式 (2)](broad.md#结论)说明当所有 $p_g(x_i)=0$ 时只剩 (2) 第一项。弱腿同样由零方向的线性组合得到，系数 $(n_*\cdot e)$ 给弱端和终端的颜色内积。每处用相反的两个横向单位向量作差给一项纵横非对角元，作和给纵横两个平方的差，取各横色的线性组合即可张成全部无迹对称矩阵。

该页的支配测度允许同时取有限多个颜色及一个可数终窗族，故可先在每个联合极限纤维用上述结论，再投影。为说明 (2) 的系数，在各处附近分别加一枚固定光滑小窗 $g_j$，使 $(p_{g_j}(x_i))_{ij}$ 可逆。可取支在 $D$ 的归一小窗，由 $G$ 的零点发散性实现。在充分小的盒积上逆矩阵有界。对每个 $g$ 在纤维中减去它们的线性组合，使各点的行全为零，即得 (2)。用可数个盒积覆盖及有限张量积逼近，(2) 也给出保留实际终点的联合读法。下节给出此时总变差的局部上界。

## 给终点附近的一枚标记计费

先在真实弱桥 $\Gamma$ 的概率 $\nu=\mu^q_{W,f}$ 下，记定标终点为 $B$，时间测度为 $L$，末图为 $p$。再抽 $p$ 上的[无色真空圈](../insert/sample.md#真空圈的大小)，用 $L_\gamma$ 表一圈的时间测度。各时间已除以 $m$。按[无迹切口](../tensor/cut.md#原格点恒等式)，每个位置或落在 $\Gamma$ 上，或落在一枚圈上。落在 $\Gamma$ 的按实际时间次序连乘相应矩阵，终端权为 $(g/f)(B)$。圈上的按循环次序取矩阵乘积的迹再除以 $N$。这个系数由该圈的颜色求和给出，未标记时为一。矩阵对称，反向读圈不改迹。占时测度给相应格点积分，单位正是 $1/m$。等价地，可以先只在普通桥上作时间切口，余下的标记再按编号圈切开。一圈若只有一枚标记则迹为零。

取大紧盒 $U$ 及上述互离小盒 $U_i\Subset U$。由[圈时间上界](../fock/stock.md)及[弱桥时间高矩](../frame/restart.md#多添普通桥)，联合测度下
$$
     L(U),\qquad
     \sum_\gamma L_\gamma(U_i)L_\gamma(U_j)\quad(i\ne j),\qquad
     \sum_\gamma L_\gamma(U)^k\quad(k\text{ 充分大})
                                                                    \tag{3}
$$
都有任意固定阶矩上界。因而在每份图上取绝对值、对各标记在各自小盒积分后的路径与圈权可用 (3) 中量的固定多项式上控。确实一圈至少给两个位置，若需再放时间，其余用 $\sup_\gamma L_\gamma(U)$。贴在同一编号圈上各枚时间的次序限制可先放开，多个圈求和时也可去掉互异约束。下文以 $H\ge1$ 统记这样的多项式上界，系数可随固定词长及测试变化。特别有 (2) 所需的联合总变差上界。

固定 $i\in I$，只看 $B$ 落在 $U_i$ 内紧区的部分。令
$$
   k_r(x)=\frac{\varphi_r(x)}{\alpha I_r},\qquad
   Z_r=\int k_r(x-B)\,L(dx),
       \qquad I_r=\int\varphi_r G\asymp G(r)
$$
为[终点壳](../frame/restart.md#只用极限中的二阶壳平均)，取所引处的一列 $r\downarrow0$。每个固定 $r$ 先取格距上极限，$Z_r$ 的二阶界一致。对 $x_i$ 再乘 $k_r(x_i-B)$ 时，下列两类贡献随 $r\downarrow0$ 消失。

* $i$ 在 $\Gamma$ 上，后面另有一枚主路标记 $j$。截去 $H>M$ 的部分后，只须保留 $i$ 及 $j$ 这两枚有序时间。由[有序二访](../frame/restart.md#结论)，$x_j$ 与 $x_i,B$ 两边有正间隔，故费用至多 $C_M/I_r$。具体先按 $B$ 积掉 $\varphi_r$，其余只剩局部可积的 $h$ 及有界因子。截去部分由 $Z_r$ 二阶及 $H$ 高矩支付，最后令 $M\to\infty$。
* $i$ 在一枚圈上。留住同一编号圈上另一处 $j$。给定 $p$ 后对圈取均值，
  $$
       \mathbb E_p^\circ\sum_\gamma
              L_\gamma(dx_i)L_\gamma(dx_j)
               =c_N\,K_p(x_i,x_j)\,dx_i\,dx_j,\qquad
       K_p(x,y)=b_s^{-2}\langle z_{[sx]}^2\bar z_{[sy]}^2\rangle_p .
  $$
  $c_N$ 为固定正数，由两处取同一实轴平方差的无迹切口即可。$dx_i,dx_j$ 在格上仍指格胞测度。任一非负终点测试 $\chi$，由[被动平面比较](../saturation/weak/passive.md#一份正实部不等式)，
  $$
           \int\chi(B)K_p(x_i,x_j)\,d\nu
                        \le V_q(W,\chi f)K_q(x_i,x_j).
  $$
  因 $x_i,x_j$ 第一坐标互离，$K_q(x_i,x_j)\lesssim1$，由[带内角词](../frame/chamber.md#结论)。可以对每个 $x_i$ 取 $\chi=k_r(x_i-\cdot)$ 再求和，故只留同圈两枚标记时费用至多 $C/I_r$。其余因子仍以 $H$ 上控，先限 $H\le r^{-1/2}$，得到 $C r^{-1/2}/I_r\to0$，因为正 Yukawa 混合有 $I_r\gtrsim1/r$。在 $H>r^{-1/2}$ 上则将整个读数放大至 $C r^{-3} H$，用任意固定高矩去掉。这一项没有将贴在闭圈上的壳改成主路的壳。

## 递推

令 $\chi$ 光滑非负，紧支于 $U_i$。在 (2) 对终点用权 $\chi(B) k_r(x_i-B)$ 时，第一项由 $P_I$ 局部有界及 $h$ 局部可积，费用为 $O(1/I_r)$。$j\ne i$ 的项中 $G(x_j-B)$ 一致有界，费用同阶。第 $i$ 项对终点积分后有乘子
$$
         \int k_r(x_i-z)G(x_i-z) f(z)\chi(z)\,dz
                         \longrightarrow f(x_i)\chi(x_i)/\alpha
$$
在小盒内一致，因 $G\varphi_r/I_r$ 是近似恒等核。

在真实桥与圈中，用上节两项的消失，可以把这一枚位置从主路上去掉，在右端乘 $T_i$，再乘 $Z_r$。更明确地说，先在其它位置放乘积测试，$\chi$ 的支撑留出使整壳落在 $U_i$ 的间隙。在较短的词上补一枚壳时间后若它最晚，即与原式中 $i$ 在主路上且最晚的贡献一致。其余由第一类费用支付。再对逐次选定的壳取算术平均，所引终点壳给 $\bar Z_n\to1$ 于 $\chi(B)d\nu$ 的二阶，较短词的绝对值有 (3) 的二阶控制。因此
$$
   \int f(x_i)\chi(x_i)\,A_{I,i}(d\mathbf x)
             =\alpha F_{I\setminus\{i\}}(\chi f)\,T_i               \tag{4}
$$
作为其它各位置的测度成立。这里只在左边积掉 $x_i$。

空集时 $F_\varnothing(g)=h(g)I_N$。对 $|I|$ 归纳，将短词的 (1) 代入 (4)。若短词没有主路标记，则终点一行是 $h(x_i)$。否则末标记为 $j$ 时把最后的终窗换成 $G(x_j-x_i)$。故 (2) 中第 $i$ 项正是所有以 $i$ 为末标记的有序列，首项给空列。由 $f$ 在小盒有正底，这些测试唯一确定系数，得 (1)。

## 同一矩阵与第一轴

取 $T_i=T$ 为同一对角矩阵，各对角元为 $N$ 次单位根各一次，首元为一。令
$$
     T=\operatorname{diag}(1,-1,\mathrm i,-\mathrm i)
             \quad (N=4),\qquad
     T=\operatorname{diag}(1,\omega,\omega^2),\quad
                  \omega=e^{2\pi\mathrm i/3}\quad(N=3).
$$
每个开链的第一轴系数都是一。一条圈上有 $j$ 枚标记时，系数为 $\mathbf1_{\{N\mid j\}}$。故对第一轴两磁腿及非负的 $g$，(1) 两边的物理展开逐项非负，对任意有限 $I$ 有
$$
   \boxed{\quad
         \lim_s [F_{I,s}(g)]_{11} d\mathbf x
             =\sum_{A\subset I}
                   \left(\sum_{\pi\in\mathfrak S_A}b_{\pi,g}\right)
                        P_{I\setminus A}\,d\mathbf x .
       \quad}                                                       \tag{5}
$$
在四分量取[正交两平面](../frame/tandem.md#结论)的合格条件，则所有 $P_J$ 都是 Wick 值，因为 $s^\top T s=\Re z^2+\mathrm i\Re u^2$，$z,u$ 分属两互补平面。于是 (5) 是第一轴的弱首行 Wick 公式。在三分量保留每个 $P_J$ 作为原 $q$ 上的分离极限。三的倍数以外 $P_J$ 为零，三的倍数上没有假设它们是高斯值。

若再计入[多中心全色恢复 (1)](../fock/palette.md#结论)的固定检验，则三、四分量在任意各处无迹对称色矩阵下都可将 (1) 的 $P_J$ 换成分离 Wick 值。每处只需在其自己的零方向平方上取该处零阶结论，再逐处线性组合。在三分量的 (5) 中这也确定了三的倍数阶。此处恢复的是含全部圈的读数，各指定次序单独取等仍需另证，见[在分量数这一阶的共同余项](../harmonic/rankword.md)。
