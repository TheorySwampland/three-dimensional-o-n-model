# 临界 XY 的磁场、流与应力的联合场

**研究推导，待独立复核。** 取[正向键约定](noether.md#三层量词)下的三维零场最近邻铁磁 XY，在 $\beta_\chi$ 取全格自由态。沿一条给出共形磁聚点的实格距列，磁场每实分量的二点为 $|x-y|^{-2\Delta}$。本页各式用同一磁场律、同一真空和同一组三点定标。[X1081](../xy-cft/equator/global.md#结论) 已给全部磁聚点不动。[W](../xy-cft/uniqueness.md#结论) 给正实格距全列版本，从模型出发可接 X1462 的候选证明。固定格步应力的原格定标另用 W。

沿用[实时间角流](realtime.md)和[实时间应力](investigation.md)的 $\mathcal H,\mathcal K,M,\mathcal F,G,\mathcal I,\Omega,H,D,\mathcal D_H,\mathcal D_D,N$。欧氏标签写 $\Phi,J^E,T^E$，实时间标签写 $\phi,J,T$。$J^E$ 的正向键单位使 $\langle J^E\Phi^1\Phi^2\rangle$ 的系数为 $-1/(4\pi)$，$T^E$ 的平移 Ward 单位使 $\langle T^E\Phi^1\Phi^1\rangle$ 的系数为 $-3\Delta/(8\pi)$。

| 结论 | 依赖 |
| --- | --- |
| [联合欧氏核与实时间场](#同一组联合关联)，含任意多个流、应力的混合词 | X627、X712、X750、X779，时间板与原格预测 |
| [内部和时空 Ward 作用](#两种局部作用)，[两流一应力的三点结构](#两枚流和一枚应力) | 实时间角流 (6)、X750、X866，互离处的磁点裂 |
| [纯流生成全部连续转角不变态和局部代数](#纯流生成的代数) | 两流一应力、X728、X751、S15 |
| [守恒局域齐次张量的分类](#守恒局域场的唯一性范围) | X793、局部真空图、径向升降。无需另给初级性 |

## 同一组联合关联

### 共形磁聚点

[X627](../xy-cft/oddgain/fixed.md#真角流) 给出磁径向空间中的非零初级标签 $J^E,T^E$、它们与磁场的所有互离插入及 $C_J,C_T$，允许一个词中同时有流和应力。具体用[各有限能态的球面代表](../xy-cft/oddgain/fixed.md#有限带在真球上的矩)和[有正间隙的任意球内展开](../xy-cft/copy/fusion.md#结论)。取各中心的小球互不相交，先固定其它槽，任一槽只通过它在球内给出的向量贡献。尤其将 $J^E$ 换成[反对称磁点对 (2)–(3)](noether.md#反对称化及定号)，将 $T^E$ 换成[六对面对角模板 (1)、(7)](../xy-cft/stress/diagonal.md#模板和四磁腿量)，逐槽极限就是上述插入。

任意有限个连续模板的所有宽度可以独立趋零，中心、其余点的任意固定阶导数在互离紧集上一致收敛。用[多槽消元](../xy-cft/stress/multiple.md#同时收敛与外测)，逐槽分别用能量平移 $D-2$ 或 $D-3$，保留中心导数时在较大球内留缓冲。其余槽都仍是磁点对，因此[外词的粗估计](../xy-cft/stress/multiple.md#其余槽的粗估计)仅改变固定幂。取展开深度大于该幂加一，最大二进下标处的余项仍多重可和。见[流的独立宽度](noether.md#同时去掉所有点裂宽度)。在每个开半空间内任取有限张互离点表，先同时以磁点词替换后取极限，得到联合反射正性。反射共轭作用在每个张量指标上。

令 $\mathcal O$ 为三种标签之一，$d_{\mathcal O}=\Delta,2,3$，自旋阶数为 $0,1,2$。各自按内部标准向量、行列式、单态变换，按时空初级律逐槽变换。在 $\mathcal H$ 上用[磁热板及乘积](../xy-cft/pairsector/ope.md#每个能量态的平面板)，在 $\mathcal K$ 上用[物理点场](../xy-cft/fixed/board.md#实时间光滑窗)，后者在 $\mathcal H$ 的限制给前者。[X779 的时序公式 (1)](../xy-cft/copy/euclidean.md#结论)把严格分时的欧氏真空矩精确识别为这些板的乘积。相邻欧氏间隙改为 $\epsilon_j-i(t_{j+1}-t_j)$，$\epsilon_j>0$，每个时间指标乘 $-i$。取 $\epsilon_j\downarrow0$ 得唯一的 Wightman 分布边值。谱锥在有序管内留出正热隙，热板有固定幂的上界，独立时间测试给能带差任意次幂衰减。故固定场词次序后可逐块取边值，各正热隙的撤去次序无关，见[有序管与实边](../xy-cft/pairsector/wightman.md#有序管与实边)。

在 $\mathcal D_H$ 上任意固定混合词均有定义，场是温和算子值分布。局域性及共形运动另可在[共同群光滑域 $\mathcal D_D$](../xy-cft/copy/covariant.md#共同域和局部代数)上使用。磁场已在 $\mathcal H$ 循环。在 $\mathcal K$ 中这三种标签都被 $G$ 固定，所以它们的真空循环空间恰为 $\mathcal H$。对三种场的任意实紧支光滑涂抹及其有限实和，在这两个表示中均有一次 $H$ 图界和时间导数同界，故在 $\mathcal D_H$ 本质自伴，类空分离时强交换。这里分别用[磁场的单位带估计](../xy-cft/modular/local.md#两端留白)、[角流 (5)](realtime.md#实时间图域)、[应力 (1)](investigation.md#能量界与局部运动)。磁场到 $\mathcal K$ 的一次界也按[局部图界提升 (4)](../xy-cft/pairsector/internal.md#局域闭算子的图界在所有荷上不增大)取得，有限和用块估计相加。三者涂抹闭包均从属于同一支撑双锥的代数。对称涂抹的闭包和谱酉由原共同域确定。

### 同一次原格取限

在 W 下，正向键与固定格步应力可直接合用。任意固定 $m,n,p\ge0$，取下列插入
$$
       z(a)s_x^b,\qquad a^{-2}j_i(x),\qquad a^{-3} Z_{ij}(x)
$$
各 $m,n,p$ 枚，$Z_{ij}$ 是[两个常数定标后的固定基准](investigation.md#固定格点模板的实时间强收敛)。则乘积期望在任意互离紧集上局部一致收敛到上述 $\Phi,J^E,T^E$ 核，所有固定阶位置差商亦然。差商取[整槽格平移](noether.md#三层量词)。按[原格实时间流 (3)](realtime.md#原格的平方和估计)、[原格实时间应力 (3)](investigation.md#原格算子和收敛方式)与单层磁乘子作时间涂抹后，同一组任意次序的有限词在各阶能量图强收敛的输入上按各阶图强收敛。实涂抹的有限实和还有强预解式及有界连续函数演算的强收敛。

实时间断言直接逐槽用[流的图强极限](realtime.md#实时间图域)与 [S13](investigation.md#固定格点模板的实时间强收敛)。实和的原格算子有界自伴，在正首隙准备核心上收敛，由极限的本质自伴性即得预解式结论。对欧氏断言，在时间严格分开的构形，各槽两侧各留正热隙。三个热板分别在磁准备上强收敛，且有一致范数界，故任意混合乘积给同一极限。真实键、固定板的时间宽度只改热间隔 $O(a)$。对相同时刻的互离构形使用[分离核引理 (1)–(2)](../xy-cft/stress/time.md#一个分离核引理)。三种插入及其坐标反射像均为固定厚度，磁点用[格点能带 (3)](../xy-cft/action/transfer.md)，流用[单键的二次界](../xy-cft/mirror/link.md#结论)，应力用 [S13 的三次界 (6)](investigation.md#证明)。三者统一取该引理的 $N=3$ 即可。故有互离核及差商预紧性，严格分时的稠密开集已唯一确定每个极限，结论沿原列成立。

只用磁点与正向键时，以上实时间图强收敛也沿任一实现列成立，无须 W。事实上由[原格两侧幂 (1)](../xy-cft/aperture/kernel.md)和[磁单位比较](../xy-cft/normalization.md#只需要哪一种唯一性)，取 $R=\lfloor1/a\rfloor$，有 $z(a)^2\asymp 1/g_R$，$g_r=E[s_0\cdot s_{r e_1}]$。某个 $\alpha>0$ 给
$$
      g_r/g_R\lesssim(R/r)^{3/2-2\alpha}\ (1\le r\le R),
      \qquad g_r/g_R\lesssim(R/r)^{1+\alpha}\ (r\ge R).
$$
第一项由该文二荷比的两端相消得到，$r=0$ 可用 $r=1$ 的固定倍数。这正给[整面磁强逼近的输入 (1)](../xy-cft/action/transfer.md)，可将 $\alpha$ 缩小。流的图强收敛已逐实现列证明。

下列改动也适用于欧氏结论。

* 流槽可独立换成[原格点裂 (1)–(2)](splitting.md#直接的原格单位)的 $a^{-2}K_\xi$，其中
  $$
     K_\xi(x)=\frac{4\pi C_{J,\lceil|\xi|\rceil}}{|\xi|^2G(\xi)}
                    \det(s_x,s_{x+\xi}),\qquad
     |\xi|\to\infty,\quad a|\xi|\to0 .
  $$
  对应标签为 $(\xi/|\xi|)\cdot J^E$，$G(\xi)$ 在此为原格点积二点。每枚应力槽也可独立用[移动宽度的校正](../xy-cft/stress/moving.md#模板的一致比较)及[常数定标](unit.md)，例如[两条轴的键差](measurement.md#不用预选宽度的原格公式)。在每个固定小物理半径处，改动前后之差的自由盒一阶预测趋零，其余各槽预测有界。流用点裂 (1)，应力用移动比较 (5)，磁点用[全正边界上界](../xy-cft/crown.md)。由[多盒估计 (3)](../xy-cft/stress/visitor.md#混合分离核)逐槽相减，核的改动趋零。该处有隙反射平方控制给出任意固定差商的预紧性，故它们也有同一极限。
* 只给一份磁聚点时，可先固定每枚应力的正物理宽度，在其磁点对上用[原列的混合核](noether.md#三层量词)，再独立去宽度。也可沿实现列让这些宽度充分慢地同时趋零，对可数的互离紧集穷竭、槽数和差商阶数逐次选取。这里每个固定宽度下先令格距足够小，使所有点对近似各自的固定几何。未在此步使用固定格步的常数定标。

以上分离点结论不指定多应力欧氏接触项。磁窗可重叠时，单流有[普通局部可积的延拓](insertion.md#单流的涂抹极限)，单应力用[指定的 Ward 延拓](../xy-cft/pulse/contact.md#结论)。多流的[源导数](../xy-cft/screen/source.md)另含同键接触。尤其[固定模板的普通欧氏求和](investigation.md#同一模板的普通欧氏涂抹不紧)不能代替实时间涂抹。

### 移动格步的整板

**补充推论。** 上述移动模板也有实时间图强极限。具体选一只厚度随模板变动的原格时间板，读数记为 $X_a$，已经乘 $a^{-p}$ 以外的全部系数。以 $p=2$ 用于流，$p=3$ 用于应力。设 $X_a$ 支在 $Q_{r_a}$，$r_a\ge1$，$a r_a\to0$，且
$$
                   m_s(X_a)\le C s^{-p}\qquad(s\ge C_0 r_a).
$$
对流用[点裂界 (1)](splitting.md#直接的原格单位)，对移动六对或两轴长键差用[一致消元 (3)–(6)](../xy-cft/stress/moving.md#模板的一致比较)及 [S2](unit.md)。取时端 $\pm b_a$，$b_a=\lceil16(C_0+1)r_a\rceil$。在每个横向位置令 $B=a^{-p} B_{b_a}(X_a)$，其中板的记号同 [S13](investigation.md#原格算子和收敛方式)。对于单个张量分量，乘相应时间指标相位即可。对于混合方向的一条实弦，取
$$
                       (B+B^*)/2-i(B-B^*)/2 .
$$
前项给空间分量，后项给时间分量，因为 $B^*$ 是关于时间零的反射板。这样所得原格实涂抹是有界自伴的。每个槽可用自己的 $r_a$。

由[整板界 (1)](../xy-cft/stress/sandwich.md#重复相乘)在 $s=\lfloor(b_a+j)/8\rfloor$ 处有
$$
       \|A_0^j B A_0^j\|\le C [a(b_a+j)]^{-p}
                     \qquad(j\ge0).
$$
特别取 $j=\lfloor(aL)^{-1}\rfloor$，撤去热因子只付 $e^2$，得所有格点能带的 $C' L^p$ 界。固定正热隙的磁准备矩和范数平方已有上述分离极限，热步间原格板中心的位移至多改变 $O(a b_a)=o(1)$。由 [S13 的截止和撤截止](investigation.md#证明)即得全部混合词的各阶图强收敛以及实涂抹有限和的有界连续函数演算强收敛。移动流只用一条实现列及 [S20](splitting.md)，固定或移动的原格应力另用 W。这一论断指定了两侧留白，未将一般多层点对当作单层乘子。

## 两种局部作用

对内部转角，记 $\delta Z=iZ,\ \delta\bar Z=-i\bar Z$，$\delta J^E=\delta T^E=0$。对欧氏共形 Killing 速度 $v$，置
$$
       \sigma=\operatorname{div}v/3,\qquad
       A_{ji}=\partial_i v_j-\delta_{ij}\sigma ,
$$
$A$ 反对称。若标签为下指标 $I=(i_1,\dots,i_s)$，记 $I[r:j]$ 为第 $r$ 个指标换成 $j$，则
$$
  (\mathscr L_v\mathcal O)_I
    =(v\cdot\partial+d_{\mathcal O}\sigma)\mathcal O_I
       +\sum_{r,j} A_{j i_r}\mathcal O_{I[r:j]} .
$$

令 $X$ 为任意有限互离标签表，$\chi$ 为紧支光滑函数，在每点邻域取常数 $c_k$。下面两式只积离表正距的核，第二式已用无迹和共形 Killing 方程消去 $\chi\,\partial_i v_j$。
$$
 \boxed{\begin{aligned}
   \int \partial_i\chi(w)\,\langle J^E_i(w)X\rangle\,d^3w
        &=\sum_k c_k\langle\delta_k X\rangle,\\
   \int \partial_i\chi(w)\, v_j(w)\,\langle T^E_{ij}(w)X\rangle\,d^3w
        &=\sum_k c_k\langle\mathscr L^{(k)}_v X\rangle .
 \end{aligned}}                                                     \tag{1}
$$

第一行由[球面外通量 (1)](realtime.md#球面上的生成元)及分球积分。第二行在所有槽都是磁点时是[单应力 Ward (8)](../xy-cft/stress/diagonal.md#非零性与-ward)，可先取小磁窗再收点。对 $J^E,T^E$ 依次换入其磁点裂，$\nabla\chi$ 与全部小球保持正距。每只活动球内所有磁腿受同一个局部共形运动，取无穷小导数后仍有原极限的初级作用。具体地，把小球送到原点，拆成中心平移、伸缩、正交变换与固定中心的特殊共形变换。中心微分给位置导数。其余三项在径向图中依次是 $D$、转动、降元。由[有缓冲的生成元界](../xy-cft/stress/radial.md#两个任意径向态的分离配对)，在稍大的球内对径向向量连续，作用在极限初级上给维数、转动和零。再与其余固定外插入配对即可，见[多应力的同一推导](../xy-cft/stress/seam.md#其余应力点也可作局部共形运动)。可逐槽取限，因同时极限已识别。外法向通量分别是 (1) 右端的负值。

在实时间，取[因果余量](realtime.md#截断荷与局部旋转)内的同一活动区和窗 $g,h$。任一实共形 Killing 场 $v$ 给 $Q_T(v)=\int g(t)h(y)T_{0\nu}(t,y)v^\nu(t,y)\,dt\,d^2y$。上式 $\mathscr L_v$ 改用 Lorentz 指标，即 $A^\nu{}_\mu=\partial_\mu v^\nu-\delta^\nu_\mu\sigma$。由[角流荷 (6)](realtime.md#截断荷与局部旋转)及[全部物理荷的十方向 Ward (1)](../xy-cft/pairsector/conformal.md#结论)，任意支在活动区的测试 $f$ 都有
$$
 \begin{aligned}
       i[Q(g,h),\mathcal O(f)]&=(\delta\mathcal O)(f),\\
       i[Q_T(v),\mathcal O(f)]&=(\mathscr L_v\mathcal O)(f)
                                  \qquad\text{在 }\mathcal D_H .
 \end{aligned}                                                      \tag{2}
$$
两行对所有混合词按乘积法则成立。前者的局部酉在内区实施内部转角，后者的[一参数酉](../xy-cft/pairsector/linear.md#物理荷与局部酉)在活动区整段保有因果余量时实施几何共形作用。$\mathcal H$ 上对 $M$，$\mathcal K$ 上对 $\mathcal F$。未要求任选两份大区的截断荷本身给出全局群表示。

## 两枚流和一枚应力

以下全用欧氏分离核。写 $J(u,x)=u_iJ^E_i(x),\ T(A,x)=A_{ij}T^E_{ij}(x)$，$A$ 实对称无迹。$I_n=1-2nn^t$，$|n|=1$。置
$$
   J(v,\infty)=\lim_{R\to\infty} R^4 J(I_n v,Rn)
$$
于关联内，由初级反演律与趋向无关。令
$$
 \begin{gathered}
  F(A,n,u,v)=\langle T(A,n)J(u,0)J(v,\infty)\rangle,\\
  d=n^t A n,\quad U=n\cdot u,\quad V=n\cdot v,\quad W=u\cdot v,
       \quad p=n^t A u,\quad q=n^t A v,\quad s=3C_J/(4\pi).
 \end{gathered}
$$

**补充推论。** 有一个实系数 $\lambda$ 使
$$
 \boxed{\quad
 F=\lambda\big[-5dUV+3dW-2(pV+qU)+2u^t A v\big]
                            +s\,[-dW+pV-qU] .
 \quad}                                                             \tag{3}
$$
这里 $C_J$ 取[正向键的二点定标](noether.md#反对称化及定号)。将 $n$ 改为 $rn$ 的插入位置时右侧乘 $r^{-3}$。任意三点由平移、反演、转动和伸缩回到该式，指标随初级变换。特别 $JJT$ 不恒为零。下式还将 $\lambda$ 定为单个有限位置读数。

### 形状与系数

空间反射在整个 $O(3)$ 下成立。固定 $n$ 后，$n^\perp$ 上的正交群仅允许内积缩并。分解两个向量的纵横分量与 $A$ 的纵纵、纵横和横向无迹部分，得到
$$
       F=\alpha dUV+\beta dW+\gamma pV+\delta qU+\epsilon u^t A v .
$$
这五项独立，例如在 $n^\perp$ 的标量、向量、无迹二阶型上分别有二、二、一种配对。单位球反演使 $u,v$ 交换、$A\mapsto I_nAI_n$，即 $\gamma+\delta=-2\epsilon$。在 $0$ 的流作散度，因无穷远初级对共同平移不变，可只对 $r^{-3}F(A,\widehat x,u,v)$ 中的 $x$ 求导并缩并 $u$。去掉共同因子 $r^{-4}$ 后得到
$$
          (2\beta+\gamma-\delta-3\epsilon)q
                    -(\alpha+5\beta+5\gamma)dV .
$$
于是 $\lambda=\beta+\gamma$ 时 $\alpha=-5\lambda,\ \epsilon=2\lambda,\ \delta=-4\lambda-\gamma$。余下组合写作 $s'=2\lambda+\gamma$，得到 (3) 的形状。此时应力散度也消失。确实对五项分别取 $A$ 槽的对称无迹系数再求散度，记 $b=\gamma+\delta,\ c=\alpha+b$，沿 $nUV,nW,uV+vU$ 的系数依次为
$$
        -\alpha-5b/2+5c/3,\qquad b/2+\epsilon,\qquad
                         -3\epsilon/2-c/3 ,
$$
代 $b=-4\lambda,\ c=-9\lambda$ 全部为零。用 (1) 第二行的伸缩速度 $v_{\rm dil}(x)=x$，包住原点而避开外流，取径向截断集中在单位球上，得
$$
        \int_{S^2} F(nn^t-I/3,n,u,v)\,dS(n)=-2C_J\,u\cdot v .
$$
这里 $dS$ 总质量 $4\pi$。左侧为 $-8\pi s' W/3$，故 $s'=s$。相同公式给任意反对称实矩阵 $B$ 的转动通量 $C_J u^t Bv$，即 $-C_J (Bu)\cdot v$。应力在每次代入时都可将极化取对称无迹投影。

### 一条轴的原格测量

选 $e=e_3$，$D_*=e_1e_1^t-e_2e_2^t$，在三维欧氏图用轴号 $1,2,3$。由 (3)，$F(D_*,e,e_1,e_1)=2\lambda$。用共形变换
$$
             x\longmapsto 2\frac{x+|x|^2e}{1+2e\cdot x+|x|^2}
$$
将 $0,e,\infty$ 送到 $0,e,2e$。这三处的长度倍率依次为 $2,1/2,2$，末处在反演图计，正交部分仅末处为 $I_e$，固定 $e_1$。总权为 $2^2\,2^{-3}\,2^2=2$。因此在 W 下
$$
 \boxed{\quad
   \lambda=\langle J(e_1,0)T(D_*,e)J(e_1,2e)\rangle
       =-\lim_{n\to\infty}\frac{n^7}{l_D}
                E[j_1(0)U_D(ne)j_1(2ne)] .
 \quad}                                                             \tag{4}
$$
$U_D,l_D$ 如[常数定标](unit.md)，$n$ 取任意正整数趋于无穷。式 (4) 只用固定大六对及两枚真键。也可用[以两磁腿校正的对角差](measurement.md#应力的两种极化)代入。这里没有给 $\lambda$ 指定数值。若仅给一份聚点，可在该列上用上文点裂的次序读取第一项。

## 纯流生成的代数

**补充推论。** 对任一非空开双锥 $B$，取 $\mathcal A_J(B)$ 为实紧支光滑 $J(F)$ 的指数酉生成的 von Neumann 代数，$\operatorname{supp}F\subset B$。在磁空间有
$$
 \boxed{\begin{aligned}
   \overline{\operatorname{span}}\{
        J(F_1)\cdots J(F_m)\Omega:\ m\ge0,\ \operatorname{supp}F_j\subset B\}
         &=\mathcal H^{SO(2)},\\
   \mathcal A_J(B)&=M(B)^{SO(2)} .
 \end{aligned}}                                                     \tag{5}
$$
第一行用 Hilbert 闭线性包，含真空。第二行用有界算子的强闭包。物理提升在 $\mathcal K$ 上给
$$
       \mathcal A_J^{\rm phys}(B)=\mathcal F(B)^{G\,\rho(SO(2))}.
$$
因此加上应力不改变纯流生成的双锥代数。纯应力只给 [S15 的 $O(2)$ 全单态](investigation.md#内部单态的生成)，加上磁场则生成全部原磁代数。三者在 $\mathcal K$ 上共同生成 $\mathcal F(B)^G$。

### 用两枚流投回应力

记纯流真空词闭包为 $\mathcal L_J$。可取实时间全空间词、任一小双锥内的词、严格有序的正欧氏时间词或球内互离点词，所得空间相同。这里复用[应力词的开集唯一性与球图](../xy-cft/pairsector/neutral.md#应力词空间)。只需将各槽的初级律换成维二极向量，时间指标乘 $-i$，有隙板及实边的输入已在上文给出。特别 $\mathcal L_J$ 约化 $H,D$，其投影在径向有限带上与升降及转动交织。后一项由球内点词在位置微分、局部共形运动下仍在该闭包，及[逐带伴随关系](../xy-cft/copy/cylinder.md#生成元)取得。也可先对有隙的球内点词求导，再用 $e^{-sD}$ 留白取得生成元图核心。

将 (3) 的非零配对作共形换图，使 $T^E$ 在无穷远，两个流点在单位球内。故两流点词在能量三自旋二初级上的正交投影非零。该投影保持 $\mathcal L_J$，由 [X628](../xy-cft/oddgain/conserved.md) 及旋转，整份应力球心态属于 $\mathcal L_J$。这里用到的是同一组关联上的 $JJT$，仅有各自的纯流与纯应力二点不够。

任取一枚应力和任意多枚流的球内点词。在单独包住应力的小球内用纯流词逼近它的球心向量。外层球的反射平方同时出现这个小球和反演像，二者之间与其余固定插入均有正距。由[任意两球端及固定中间态的界 (4)](../xy-cft/pairsector/ope.md#球壳中间的一点)和其后换极点论证，外层反射范数误差至多为内球范数误差的固定倍数。于是这类混合点词也在 $\mathcal L_J$。换回有序热步并取实边，$T(F)$ 将每一纯流实时间词真空向量送入 $\mathcal L_J$。

### 从行列式型到整个转角不动空间

纯流实时间词在 $\mathcal L_J\cap\mathcal D_H$ 图稠密，证明仍是 Hilbert 逼近后作小时间平均。$\mathcal L_J$ 的投影约化 $H$，故保持 $\mathcal D_H$。由上一段和实涂抹的对称性，该投影在 $\mathcal D_H$ 上与 $T(F)$ 对易，故与其自伴闭包的谱酉对易。因此 $\mathcal L_J$ 对[所有双锥的应力代数](investigation.md#局部代数)约化。

$\mathcal H^{SO(2)}$ 分成原反射偶奇两部，亦即 $\mathcal I=G\rtimes\rho(O(2))$ 的平凡型和 $\det$ 型，后者在 $G$ 上平凡。$\mathcal L_J$ 位于两者之和，含真空且含非零单流态，分别属于两部。由[全局应力代数的对易子 (2)](../xy-cft/pairsector/internal.md#第一色与应力)，应力代数在这两部各自不可约。具体地，$\mathcal L_J$ 在 $\mathcal K$ 上的投影属于 $\operatorname{vN}(\mathcal I)$，在上述两个一维表示的各自整个等型空间上均只能是标量。因此它在两部均为一。这给 (5) 第一行，偶数流词和奇数流词分别张成两个闭部。和 S15 一样也有各自 $H$ 及 $D$ 光滑域内的图稠密性。

最后，$\mathcal A_J(B)\subset M(B)^{SO(2)}$，其真空像闭包包含全部局部流词，逐槽用谱截断即可。限制到共同的循环空间后两侧都忠实。盘模群由共形几何给出，保持左侧，实紧支涂抹随盘模运动仍为同类涂抹。由[模图核心论证](investigation.md#单个标量的局部代数)，两侧相等。对 $\mathcal K$ 上的 $G\,\rho(SO(2))$ 同理，或直接用[连通双锥的忠实限制](../xy-cft/fixed/lift.md#连通开区的单次压缩)。

### 纯流互离矩的判等

若两份这样的磁聚点有相同的各阶纯流互离矩，球内同词等距在两份 $\mathcal L_J$ 之间交织伸缩、转动及逐带升降，故将两份应力初级按同一极化对应，至多相差实倍数。该等距在小球内给出同一列纯流词逼近相应应力。按上面的逐球替换，对两枚外流的配对也保持。由 (3) 下方的伸缩通量，右侧共同的 $-2C_J u\cdot v$ 非恒零，倍数必为一。再逐球替换得到全部纯应力互离矩相同，[X728 的判等](../xy-cft/pairsector/double.md#结论)即给归一化磁场同律。纯流奇数矩因内部反射为零，故流相对磁场的方向仍由正向键或混合三点指定。

## 守恒局域场的唯一性范围

[X793](../xy-cft/oddgain/physical.md) 已给出**初级**的重数。不动场上的下述推论把结论传到一类不预设初级性的实时间局域候选。

**补充推论。** 令 $R_{\mu_1\ldots\mu_\ell}$ 为下指标对称无迹的厄米算子值分布，整数 $\ell\ge1$。要求平移及连通 Lorentz 协变、精确伸缩维数 $d=\ell+1$、分布守恒 $\partial^\mu R_{\mu I}=0$。使用同一组几何酉。以下两种局域假设任取其一。

* 在 $\mathcal H$ 上，$R$ 和原磁场在含真空的共同不变 Wightman 域上相对局域。特别，任一磁多项式向量在域中，磁腿与 $R$ 在严格类空处可交换。
* 在 $\mathcal K$ 上，真空在涂抹域内，真空向量及形式伴随槽按测试连续。每个实涂抹可闭且闭包从属于包含支撑的任一双锥的物理代数。磁空间上可相应要求从属于磁代数。

则对全部实涂抹，闭包分别等于以下场的自伴闭包，系数是与位置、测试、分量无关的实数
$$
    \boxed{\qquad
      R=\begin{cases}
                cJ,&\ell=1,\\
                cT,&\ell=2,\\
                0,&\ell\ge3.
          \end{cases}
      \qquad}                                                       \tag{6}
$$
于是 (2) 对单个正一荷磁场的内部作用、或对磁场的非平凡平移作用，分别使前两行的 $c=1$。同样可用页首的三点系数定标。若只有纯流二点，仍有整体正负号。

### 局域性给真空图

在包含测试支撑的开双锥 $B$，置 $\xi=R(f)\Omega,\ \xi^\sharp=R(\bar f)\Omega$，先固定一枚实分量。若闭包从属，用有界绝对值截断同时逼近两份真空像，得 $(\xi,\xi^\sharp)$ 在相应真空 Tomita 图中。对磁空间中的图元，可用[物理限制的逆](../xy-cft/fixed/lift.md#连通开区的单次压缩)提升有界近似，真空图仍成立于 $\mathcal K$。

只给第一种假设也足够。对标准双锥 $B$，由[外部连通的对偶 (3)](../xy-cft/pairsector/internal.md#连通外部及不连通的内部)取一个盘、闭子群 $G$，$M(B)'$ 由外部正距小盘的磁代数生成。对这些小盘内的有限磁多项式词 $P$，相对局域性给
$$
               \langle P\Omega,\xi\rangle
                      =\langle \xi^\sharp,P^*\Omega\rangle .
$$
内积第二槽线性。取每个磁窗为紧支实 Gevrey 测试，阶数在 $(1,1/\Delta)$。由[磁腿联合整向量](../xy-cft/modular/local.md#联合整向量)，指数词与伴随词在真空上的 Taylor 级数皆收敛，只需在上述恒等式两端对真空向量求和。再由强星稠密性将 $P$ 换为任意 $Y\in M(B)'$。这正是对易代数 Tomita 算子的伴随图条件，故 $\xi^\sharp=S_B\xi$。图连续性由两槽的向量分布连续性给出。这个证明没有在 $R(f)\Omega$ 上展开磁指数。

按[局域齐次场的首向量 (2)](../xy-cft/oddgain/selector.md#齐次场的首向量)，每枚分量的真空向量分布由一份径向能量 $d$ 的向量唯一决定。除去各指标的 $d_\mu$ 相位后得到同一自旋 $\ell$ 的欧氏对称无迹态 $u_{iI}$。在该式的有限带投影下，时空微分分别作用为 $-iP_0,P_1,P_2$。因 $\eta^{\mu\mu}d_\mu^2=1$，守恒正给
$$
                       \sum_i P_i u_{iI}=0 .                        \tag{7}
$$

### 取等能层的后裔

用[径向升降与旋转 (1)–(2)](../xy-cft/copy/cylinder.md#生成元)。每个有界径向带有限维，可按升元的像与其正交补逐级分解为初级及平移后裔。不同正交初级生成的塔正交，因可将升元移至另一端为降元，再用交换关系和初级正交性。故 (7) 可逐塔检验。

设某一后裔来自自旋 $s$ 初级，升元次数 $k\ge1$，母态能量 $h=\ell+1-k$。若 $s\ge1$，则 $h\ge s+1$ 且 $\ell\le s+k$，所以 $h=s+1,\ \ell=s+k$。若 $s=0$，真空无后裔，非真空标量有 $h>0$，仍得 $k=\ell,\ h=1$。两种情形都只有最高自旋耦合。用复零向量 $a$ 编码无迹张量，$a\cdot a=0,\ a\ne0$。最高自旋后裔在零锥上正比于
$$
                (a\cdot P)^k U_s(a),
$$
其中 $U_s$ 为母态的调和齐次多项式。确实升元彼此对易，$s+k$ 次最高自旋只取所有指标的对称无迹投影，重数一。母态满足 $P\cdot\partial_a U_s=0$，由酉界取等，标量时自动成立。

对零锥上的度 $\ell$ 多项式取
$$
      \mathscr D_i=(\tfrac12+a\cdot\partial_a)\partial_{a_i}
                              -\tfrac12a_i\partial_a^2 .
$$
它保留模 $a^2$ 的等价类，在调和代表上等于 $(\ell-1/2)\partial_{a_i}$。因此 (7) 迫使下式为零
$$
   P\cdot\mathscr D\big[(a\cdot P)^k U_s(a)\big]
      = k(s+k/2)(a\cdot P)^{k-1} P^2 U_s(a)
                           \pmod {a^2} .                           \tag{8}
$$
这里 $P^2=\sum_iP_i^2$。右端对非零母态不可能恒零。取 $a$ 使 $U_s(a)\ne0$。由 $[K_i,P_j]=2\delta_{ij}D-2M_{ij}$，在能量 $h'$、转动自旋至多 $s'$ 的向量上有
$$
              \|(a\cdot P)v\|^2
                      \ge 2|a|^2(h'-s')\|v\|^2 .
$$
确实可转轴将 $a$ 写成常数乘 $e_1+i e_2$，交换子中转动部分的模由自旋上界控制。另一方面
$$
 \begin{aligned}
  [K_i,P^2]&=4P_i(D-\tfrac12)-4\sum_j P_jM_{ij},\\
  (a\cdot K)P^2U_s(a)&=4(h-\tfrac12-s)(a\cdot P)U_s(a)
                              =2(a\cdot P)U_s(a)\ne0 .
 \end{aligned}
$$
第二行用 $M_{ij}U_s(a)=(a_j\partial_{a_i}-a_i\partial_{a_j})U_s(a)$ 及 $a^2=0$。$P^2$ 保持自旋且增加两级能量，其后每次 $a\cdot P$ 升一能量、自旋至多升一，故右侧 (8) 非零。没有后裔能满足 (7)。

### 从真空向量到场

由此 $u$ 为初级。[X793 的完整空间分类](../xy-cft/oddgain/physical.md)及旋转交织给 (6) 的真空向量版本，定标场的首向量就是相应球心态，见[初级测试 (3)](../xy-cft/oddgain/selector.md#齐次场的首向量)。实测试下 Tomita 实结构使非零比例为实数。

第一种局域假设下，在与测试支撑严格类空的一只小双锥内，磁多项式真空向量由局域交换仍给两个候选同值。这些向量是 $\mathcal D_H$ 的图稠密集，先在较小双锥用[磁词局部循环性](../xy-cft/modular/local.md#实局域向量)，再作窄时间平均。由一次能量界，它们是右端实涂抹的核心。第二种假设下，改用外小双锥的时间平滑有界算子作用真空，由从属和[外盒的图核心](../xy-cft/pairsector/conformal.md#物理真应力及其局部域)得同一结论。候选的对称闭包因而包含右端自伴算子，只能相等。

### 不能只要求同一荷

若只指定守恒和内区荷，仍可加入局部改进项。例如
$$
          J'_\mu=J_\mu+c\,\Box J_\mu,\qquad
                  \Box=\eta^{\alpha\beta}\partial_\alpha\partial_\beta .
$$
它仍是厄米局域守恒极向量，内部变换相同，且时间和空间分部积分后，额外截断荷的交换子为零。空间微分只落到类空处，时间项换成 $g''$ 后积分为零，见[两排序之差](realtime.md#由球面通量取得两个排序的差)。但 $\Box J$ 非零，由[法向谱 (10)](realtime.md#真空计算)在正质量区有权可见。对 $T+c\,\Box T$，同一理由保留平移作用及对称、无迹、守恒，非零性可由[应力二点的质量表示](../../../particle-vortex-duality/work/radial/cutoff.md#三维共形应力没有质量零原子)取得。这些和不再有原来的精确伸缩维数。因而一般局域候选须明确协变与域条件。另在欧氏侧，[X573 的极向量重数 (2)](../xy-cft/oddgain/flux.md#局部的守恒假设)给相容局部代表、所列对称性和 $O(\rho^{-2-\delta})$ 全矩界下的分离唯一性，适用范围和 (6) 有别。
