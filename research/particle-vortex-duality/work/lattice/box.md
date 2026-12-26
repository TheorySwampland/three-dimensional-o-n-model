# 扩大的改权盒与原 Maxwell 模型的整份联合律

研究推导，待复核。将[高斯卷积面权](convolution.md)只开在一个大盒内，盒外使用原 Maxwell 权。盒子依赖格距，**每个格距仍先取热力学极限**。这样可在原 GG 所选的每一族上直接辨认余项，甚至保留原模型的任意有界格点读数。无需[多标记树界](residual.md)或[参数平均](pressure.md)。代价是每个格距的整个模型不平移不变。先给两个独立的有限图估计。

## 只要能数出非零的面

在任意有限环面使用 [GG 格点约定](maxwell.md#有限环面和方向)，$g=e_f$，$c=g^2/(4\pi^2)$，$X=*F/(2\pi)$。按对偶正向边 $e$ 为每个面给非负数 $J_e$，把它的 Maxwell 权改成
$$
          W_{J_e,c}(X_e)=\sum_{j\in\mathbb Z}I_j(J_e)
                                          e^{-(X_e-j)^2/(2c)}.
$$
$J_e=0$ 时原权不变。以 $I$ 记求和的整数表，$Y=X-I$。把格点变量 $(r,b,*m-I)$ 合称为 $U$，所以 $Y=X^{\rm G}(U)$ 是这组变量的原 Maxwell 磁通。写 $[q;\cdot]$ 为带电荷 $q$ 的有限正测度，按各自真空配分归一。下标 $W,J$、$\mathrm{XY},J$、$\mathrm G$ 分指改权模型、边强为 $J$ 的余弦整数流、原 GG 模型。沿用 $D\theta=\theta_{\rm end}-\theta_{\rm start}$ 和 $\partial=-D^{\mathsf T}$。

设 $S$ 包含全部 $J_e>0$ 的端点及 $q$ 的支撑，置
$$
  u=e^{-1/(24c)},\qquad
  d_S=\left(\sum_{j\in\mathbb Z}u^{j^2}\right)^{|S|}-1
              \le e^{C u|S|}-1 \qquad (u\le1/2).
$$
对任意可测复函数 $|f|\le1$，
$$
 \boxed{\quad
   \left|[q;f(I,U)]_{W,J}-
        \big([q;\cdot]_{\mathrm{XY},J}\otimes [0;\cdot]_{\mathrm G}\big)(f)
        \right|\le 2d_S .
 \quad}                                                            \tag{1}
$$
特别可读全部半径、链角、整数面和绕数。只要 $|S|$ 可控，无需控制原环面体积，结论也不限制边强的最大值或荷大小。

**推导。** 对每个 $I$ 将原整数面表平移为 $*m-I$，按它的外荷 $p$ 分组。这是[卷积 (3)](convolution.md#精确分解)的测度版本，
$$
 [q;\cdot]_{W,J}
    = \frac{\displaystyle\sum_p [q-p;\cdot]_{\mathrm{XY},J}
                                     \otimes [p;\cdot]_{\mathrm G}}
            {\displaystyle\sum_p [-p;1]_{\mathrm{XY},J}[p;1]_{\mathrm G}} .
                                                                    \tag{2}
$$
所有 $p$ 均支在 $S$，否则第一因子为零。这里关键是取全部拓扑扇区。第一因子的总质量作为普通角角色矩至多一。由[Coulomb 估计 (5)](maxwell.md#定理二分出-coulomb-自能)及 $D^{\mathsf T}D\le12$，第二因子的总质量至多 $u^{\|p\|_2^2}$。因此分子、分母中 $p\ne0$ 的质量各至多 $d_S$。分母的 $p=0$ 项为一，得到 (1)。

两个加强形式也有用。

* 令 $Z_{W,J},Z_{\mathrm{XY},J},Z_{\mathrm G}$ 都用原格归一，不引入只依赖 $J$ 的常数。则 $1\le Z_{W,J}/(Z_{\mathrm{XY},J}Z_{\mathrm G})\le1+d_S$。同一盒内任意两次铁磁改动的相对配分代价至多 $\log(1+d_S)$。角表示的整份 $S$ 边缘也可直接比较。把 $S$ 外的无耦合角积分掉，剩下的乘子除常数项后 Fourier 系数是 $[p;1]_{\mathrm G}$，因此与一的距离逐点至多 $d_S$。
* 任意实磁通源 $B$、$|f(I)|\le1$ 满足
  $$
  \left|\frac{[q;f(I)e^{i\langle B,Y\rangle}]_{W,J}}
                {[0;e^{i\langle B,X^{\rm G}\rangle}]_{\mathrm G}}
              -[q;f(n)]_{\mathrm{XY},J}\right|\le 2 d_S .             \tag{3}
  $$
  这是因为同一 Coulomb 估计给 $|[p;e^{i\langle B,X^{\rm G}\rangle}]_{\mathrm G}|\le u^{\|p\|_2^2}[0;e^{i\langle B,X^{\rm G}\rangle}]_{\mathrm G}$，分母严格为正。尤其取 $f(I)=e^{i\langle B,I\rangle}$，分子为实际总磁通的背景源读数。此时即使分母很小也没有 $\|B\|$ 限制。

若只在边集 $E$ 上需要 $I$，用 $\widehat I=\operatorname{round}(X)$ 恢复，(1) 的误差另加 $4|E|e^{-1/(8c)}$，由[单面尾界 (6)](convolution.md#精确分解)。在其它面已知 $J_e=0$ 时，无需舍入，直接用 $I_e=0$。取 $E$ 包含所有改动面，就能用原变量恢复全体 $U$。在 (3) 中另作舍入要把相应代价除分母，不自动得到任意大源的一致性。

## 从自由盒向全格传递一个整窗

令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$R\ge8$。在全格取最近邻铁磁 XY，先设 $0\le J_e\le\beta_\chi$，自由盒取内部边。$S\subset Q_{R/2}$ 是观察点集，此节的 $S$ **只需**包括所读边 $E$ 两端和电荷 $q$ 的支撑。$\partial_E S$ 在本节表示全部跨出 $S$ 的格边，不限于 $E$。存在模型常数 $C,\sigma>0$，令
$$
                    \eta=C |\partial_E S|^2 R^{-\sigma} .
$$
对任一包含 $Q_R$ 的大自由盒 $\Omega$，用 $\mu_R,\mu_\Omega$ 记其角律，则
$$
        \frac{d(\mu_\Omega|_S)}{d(\mu_R|_S)}(\tau)
                     \le e^\eta \qquad(\text{任意 }\tau).             \tag{4}
$$
同时允许把 $E$ 上的边强改为任意非负值。改后角律仍满足 (4)，改后两图整数流对任意 $q$、任意 $|f|\le1$ 有
$$
   \left|[q;f(n|_E)]_{\mathrm{XY},\Omega}
          -[q;f(n|_E)]_{\mathrm{XY},R}\right|
                   \le 3(e^\eta-1).                                 \tag{5}
$$
$\Omega$ 可取全格自由态。关键是上界只看观察窗边界的大小和它到远边界的距离。点集可以直接扩大为包住所读标签的整盒。

**远行开迹。** 在任一由 $\Omega$ 删点或减边所得的自由图 $A$，考虑从 $y$ 到 $z$ 的普通有向开迹，$y,z\in Q_{R/2+1}$，允许同点。按[一访恒等式](../../../ising-to-o-n/work/switch/visit/ordinary.md#一访与二访)，从盒中走出的质量至多
$$
    \sum_{w\in\partial Q_R}\langle z_y z_z\bar z_w^2\rangle_A
                                   \le C R^{-\sigma}.                \tag{6}
$$
这里 $z_x=e^{i\theta_x}$，$\partial Q_R$ 为盒内边界点。确实，由 Ginibre 可放大到临界全格，用[全部远腿幂降 (1)](../../../ising-to-o-n/work/xy-cft/drift/cone.md)和[红外界](../../../ising-to-o-n/work/infrared/scale.md)得每项 $O(R^{-2-\sigma})$。这一用法亦见[临界升温窗口 (5)](../thermal/window.md#两端求和和换元)。

在 $A$ 加非负场 $b$，支撑包含于 $Q_{R/2+1}$。记 $m_{A,y}(b)=\langle z_y\rangle_{A,b}$。则
$$
      0\le m_{A,y}(b)-m_{A\cap Q_R,y}(b)
                       \le C R^{-\sigma}\sum_z b_z .                \tag{7}
$$
下界用 Ginibre。按[幽灵点展开](../../../ising-to-o-n/work/ising-iii/lift.md#有界偶读数与远磁词)，$m_{A,y}(b)$ 是从 $y$ 出发、末步 $z\to *$ 的开迹之和，幽灵点无配对。具体地，删去末步，剩一条 $y$ 至 $z$ 的步列 $\gamma$，在普通点的配对数 $h_x$ 与该步列的普通两端版本完全相同，首尾同点时也如此。按[步列权 (3)](../../../ising-to-o-n/work/large-charge/twotrail.md#一条和两条开迹的权)，完整贡献为
$$
    \frac{b_z}{2}
        \prod_{e\in\gamma}\frac{J_e}{2}
        \prod_x\frac1{h_x!}
        \mathbb E_h\frac{Z_A(J(t),\sqrt t\, b)}{Z_A(J,b)} ,
$$
其中 $J(t)_{ij}=J_{ij}\sqrt{t_it_j}$，各点 $\Pr(t_x>v)=(1-v)^{h_x}$，$0\le v<1$。缩小任何耦合或场时，配分比不减。对数微分后，第一项是削弱后的余弦均值再乘不超过一的系数，第二项是原均值，结论由 Ginibre 得到。故留在 $Q_R$ 内的步列在小图中贡献只会增大。外出步列的配分比用零场比放大，末步之外就是 (6) 的普通开迹，付 $b_z/2$ 后求和即得 (7)。

**对齐的密度比。** 在大图把盒外角积分掉，留下的额外权有非负 Fourier 系数。因此与[钉住整窗](spin.md#把一个角窗全部钉住)相同，(4) 左边在 $\tau=0$ 取最大值。删除 $S$ 后，邻点上留下场 $b_y=\sum_{x\in S} J_{xy}$。两图中 $S$ 内的边权及其邻接边相同。记 $A=\Omega\setminus S$，$B=Q_R\setminus S$，则最大值为
$$
 \frac{Z_A(b) Z_{Q_R}(0)}{Z_B(b) Z_\Omega(0)}
     \le \frac{Z_A(b) Z_B(0)}{Z_B(b) Z_A(0)} .
$$
不等式因恢复 $S$ 及邻接边的配分增益在大图更大，逐边积分并用 Ginibre 即得。右边的对数为
$$
        \int_0^1 b\cdot(m_A(tb)-m_B(tb))\,dt
         \le C R^{-\sigma}\|b\|_1^2\le\eta
$$
这就由 (7) 得到 (4)。

**任意读取与改边。** 先把 $E$ 全删，记此时角律为 $\mu_R,\mu_\Omega$。补边权为 $F=\exp(\sum_{e\in E} J'_e\cos(D\theta)_e)$，$J'_e\ge0$ 任意，记 $P_R=\mu_RF$，$P_\Omega=\mu_\Omega F$。由 Ginibre 和 (4)，$P_R\le P_\Omega\le e^\eta P_R$。于是补边后仍有 (4)。同时 $F\,d(\mu_\Omega-\mu_R)|_S$ 的正质量至多 $(e^\eta-1)P_R$，负质量不超过正质量。对 $l\in\mathbb Z^E$ 置
$$
           a_l=\prod_{e\in E} I_{l_e}(J'_e)\,
                     \mu_R(e^{i(q-\partial l)\cdot\theta}),
$$
$b_l$ 换用大图。按 Ginibre，$b_l\ge a_l\ge0$。求和得
$$
       \sum_l |b_l-a_l|
          =(\mu_\Omega-\mu_R)(F e^{iq\cdot\theta})
             \le 2(e^\eta-1)P_R.
$$
再把两列各除本图的 $P$，由[删边公式 (5)](window.md#删边与齐向小场)即得 (5)。角角色有自由耗尽极限，固定有限 $E$ 的求和由 Bessel 权控制，故可送 $\Omega$ 趋全格。

## 选择同一列

令 $a\downarrow0$，$c=c_a\downarrow0$，$c\log(1/a)\to0$。取常数 $0<\kappa<1/72$，
$$
                   R=\lfloor e^{\kappa/c}\rfloor .
$$
在 $Q_R$ 内部边按给定 $0\le J_e\le\beta_\chi$ 改面权，盒外和跨盒边不改。允许在观察窗内作任意铁磁改动，纳入 $E$ 即可。对每个 $a$，先让 GG 环面包含该盒且不绕接，再按原族取热力学极限。对任意固定物理盒内的 $E,q$，由 (1)、(5) 得
$$
 \boxed{\quad
  \left|[q; f(I|_E,U)]_{W,J}-
       \big([q;\cdot]_{\mathrm{XY},\infty}\otimes[0;\cdot]_{\mathrm G}\big)
                       (f(n|_E,U))\right|\le C e^{-b/c}
       \quad (|f|\le1)
 \quad}                                                            \tag{8}
$$
其中 $b>0$，右边的原 GG 真空总在与左边相同的有限环面、相同的反项上。此式在取热力学极限前已对所有足够大环面一致成立。的确 (1) 用全改权盒，$d_{Q_R}\lesssim e^{-(1/24-3\kappa)/c}$。(5) 用物理观察盒，其格点边界为 $O(a^{-2})$，故 $\eta\lesssim a^{-4} e^{-\sigma\kappa/c}$。在 (8) 中用舍入恢复整盒的 $I,U$ 也只增加指数小误差。

同一列上，(3)、(5) 给**总磁通比值**，$B$ 可支在该固定物理盒，
$$
   \frac{[q;e^{i\langle B,X\rangle}]_{W,J}}
        {[0;e^{i\langle B,X^{\rm G}\rangle}]_{\mathrm G}}
      =[q;e^{i\langle B,n\rangle}]_{\mathrm{XY},\infty}
                              +O(e^{-b/c}).                          \tag{9}
$$
每个 $a$ 先取热力学极限时，分母有与环面大小无关的严格正下界 $e^{-c\|B\|^2/2}$。固定次数导数的版本可直接在 (2) 使用[带外荷的 Cauchy 界 (6)](maxwell.md#定理二分出-coulomb-自能)。也可用 (8) 和各份测度的指数矩截尾，后一做法给乘积公式本身的矩，无需微分商。

在 $c=e^2a/(4\pi^2)$、$e$ 固定，$J$ 一致有界时，(8) 把实际磁通的任意固定阶光滑矩分解成全格 XY 整数流和同族原 GG 磁通的独立和，外荷留在 XY 因子。具体地，固定物理窗的各单边矩由[复源界 (5)](convolution.md#精确分解)及其原模型版本一致控制，求和只损失 $a^{-1}$ 的固定幂。有限测度之差的积分由其总变差平方根乘两边二阶矩和的平方根控制。故误差仍为指数小量，允许解开磁窗普遍使用的多项式归一。所有流接触项按 [Fourier 流约定](cosine.md)同时保留。相同的论证传递[反射空间张量积 (2)](positive.md#反射空间的张量积)所需的极限内积，此时余项就是原 GG 真空生成的相应空间。固定格距无需对非齐次盒假定时间平移对称。

## 裸磁通和标记的区别

* 裸磁通 $X=*F/(2\pi)$ 在每份配置上满足 $\partial X=q$，故在梯度源上精确给 $e^{-i\langle q,\xi\rangle}$。卷积的整数标记 $I$ 和余项 $Y$ 在 (2) 中分别满足 $\partial I=q-p$、$\partial Y=p$。只有 $p=0$ 项给出各自的闭性或预期端点。因此不能在固定格距把 $I$ 或局部舍入当作精确的 Noether 流。反过来，(2) 在 $p=0$ 项上逐项就是乘积，包括全局绕数。真空中的其余事件概率至多 $d_{Q_R}$，在带荷读数中这是按真空归一的质量界。若改除带荷配分，需要另外控制分母。
* (9) 中 $q$ 只表示对**总**磁通插入裸单极 $dm=q$，没有规定从哪一份因子发出。格点电荷趋零时，外荷由整数因子承担到指数精度。原 GG 因子仅取 $p=0$ 真空。保留 $p=q\ne0$ 的项反而因原 GG 单极自能而受指数抑制。整份结果没有用改权模型的单极代替原 GG 的单极。
* 由于原 GG 真空磁通均值为零，单次裸磁通与任意磁标签的配对同列给 XY 的 Fourier 流配对。特别是[非零 Ward 插入](../current/start.md)在这里用裸 $X$ 即可。多次裸磁通插入还读到原 GG 真空的相关函数。比如真空二阶矩为两份二阶矩之和到指数精度。取累积量时各阶相加，先除 (9) 的分母才把原因子全部去掉。若同时读出 $X$ 和 $\widehat I$，两种因子分别可见。只保留裸 $X$ 及外荷所生成的反射空间时，直接保证的是嵌入两因子的张量积。

因此凡 GG 所选族本来具有的真空极限性质，可沿**该族**读取于恢复出的余项。这里增加了一份整数量子磁通的统计权。即使 $R$ 的物理大小趋于无穷，(8) 也没有比较固定格距下齐次改权模型的全格态与增盒态，更没有从原 Maxwell 权独自导出 XY 的磁窗或流。
