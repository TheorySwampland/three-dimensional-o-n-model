# 同点双弱的两条臂都不能有零时间

**研究推导，待复核。** 取[矩阵势公式](matrix.md)的全部假设及记号。三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点、W，先送热力学极限。二进内外端 $r\ll s$ 为可积牛顿纪录，$s g_s/(r g_r)\to1$。$a=\bar z_w$ 是外环带一枚真点的反标签，$W=V(w,0)/\sqrt{g_r}$。本页尤其要求[秩一式 (1)](finite.md#结论)，即
$$
       h\asymp b_s^2/b_r,\qquad
       \frac{\langle a^2 z_p z_q\rangle}{h}
                    \longrightarrow m(p)m(q),\qquad m(p)=\int p ,
$$
对内区任意光滑紧支磁窗成立。

## 结论

在上述前提下，[两臂联合占用](jointtime.md#结论)的常数满足
$$
                          \boxed{\quad \ell=1,\qquad c=1 .\quad}    \tag{1}
$$
此式适用于 $c_s/c_r\to0$，也适用于该比值有正极限的子列，不除以该比值。特别按 $2/h$ 归一的 $\pi_{pq}$ 给出两条独立无限布朗运动的全部可见次序，由[联合矩阵识别](magnet.md#拼接两臂)即得。这里尚未确定直接桥的第一次时间常数 $k$。

本页沿用[单远臂的锥变换](../positive/boost.md)，把一枚外腿和一枚随后逃远的内腿冻结在稳定式中。这使所有不读磁源的直接项都在格距极限后消失。

## 锥场及有限图比较

写 $g=g_r,b=b_r,\alpha=1/\sqrt2$。取非负光滑概率窗 $\chi,f$，分别支于 $Q_{1/4}$ 和 $\{1<x_1<2,\ |x'|<1\}$。取 $p_R$ 为内坐标中 $R$ 至 $2R$ 之间的光滑径向概率窗。记 $P=G*f$，在 $\operatorname{supp}\chi$ 上有 $0<p_-\le P\le p_+$。

取 $m\ge1$、$t>0$、实数 $a_1<\cdots<a_m$。给 $m$ 组各 $l$ 个壳，公比为足够大的二次幂 $d$，置
$$
 \begin{aligned}
  R_j&=d^{j+j_0},&
  V_i(x)&=l^{-1}\sum_{j=(i-1)l+1}^{il}
                              R_j^{-2}\psi(x/R_j),\\
  u_\theta&=\mathrm i\sinh(\theta)e_1+\cosh(\theta)e_2,&
  T_\theta&=I/N-u_\theta u_\theta^{\mathsf T},\\
  T&=t\sum_{i=1}^m V_i T_{a_i},&
  H&=D_T=\frac1{2r^3 b}\sum_x
                       \mathbf S_x^{\mathsf T} T(x/r)\mathbf S_x .
 \end{aligned}
$$
$\psi\ge0$ 光滑，支在与 $f$ 同一区域，$\alpha\int\psi G=1$，$j_0$ 固定充分大。用 $[F]=\langle a z_{p_R}F e^H\rangle$。各窗磁腿均按 $r^{-3}g^{-1/2}$ 定标。定义非负量
$$
 \begin{array}{lll}
   A_x=[z_x^2]/(W\alpha b),&
   B_x=[z_x\bar z_f]/(W\sqrt g),&
   C_x=[z_x^2\bar z_f^2]/(W\alpha b),\\
   D_x=[a z_x]/(h\sqrt g),&
   E_x=[a z_x^2\bar z_f]/(h\alpha b),&
   J_x=[a z_x\bar z_f^2]/(h\sqrt g).
 \end{array}
$$

对每个 $\tau>0$ 有
$$
                 (C_x-A_x/\tau) D_x\le 4 B_x E_x+\tau C_x J_x .
                                                                    \tag{2}
$$
事实上[有限图锥变换](../positive/boost.md#锥变换后的有限图比较)在冻结额外两枚 $a,z_{p_R}$ 后完全相同。具体再冻结 $z_x$，四枚可选标签为 $z_x,a,\bar z_f,\bar z_f$，最后两枚共用参数。所有标签乘 $-\mathrm i$ 后用实稳定多仿截断，去掉公共相位得
$$
         2z W\sqrt g\,B_x+u W\alpha b(A_x-z^2 C_x)
            +v h\sqrt g(D_x-z^2 J_x)-2uvz h\alpha b E_x .
$$
额外两枚是在原稳定式作非负方向导数后置零，不改变稳定性。所列读数非负因为给定平面振幅后，锥场只加入两类非负的二次角度系数及一个实指数。对 $u,v$ 作 Rayleigh 比较、取 $z^2=\tau$、舍去 $A_xJ_x$ 即得 (2)。这可先在有限周期上使用。

## 把固定矩传到所需剂量

固定 $m,t,a_i$。先取 $l$ 充分大，再选 $d=d(l)$ 充分大。固定 $l,d,R$ 后，以下先送热力学极限及格距，再送 $R\to\infty$，最后送 $l\to\infty$。允许取所需的共同聚点。令 $d\lambda_r(x)=r^{-3}\chi(x/r)$。在格距极限中，上述六份读数的 $e^H$ 均可在位置 $L^1(d\lambda_r)$ 中以 Taylor 多项式逼近，尾项一致小。此处只要求每个固定 $l,d,R$ 下成立。

具体地，以 $(V_1+\cdots+V_m)/m$ 除 $r^3 b$ 作格点权。由[逐壳真空指数](shell.md#结论)或[稀疏壳式 (4)](../summable/outer.md#稀疏壳的剂量)，相同权下的 $\Re z^2$ 之和有正比于 $ml$ 的指数可用。将支撑盒放大至 $2R_{ml}r$，这个尺度仍有同常数的可积二荷纪录，真空指数可用[单弱的实场传递](../summable/outer.md#只需原来那份真空测试有大指数)及[双弱的实场传递](double.md#直接桥和接入臂)。这一步在放大盒上使用的单远端为真点 $w$，所需两点和近处三点界由[共同冻结 (1)](relay.md#图上的输入)给出。放大盒的单弱、双弱分母换回 $W,h$ 均只付各自固定倍率常数。可用剂量中的固定因子与 $l,d$ 无关，这是要先控制的部分。

$R$ 即使很大，$p_R$ 仍只作普通终端。为明确其不改变剂量的原因，可把内盒进一步放大到二进半径 $r'$，覆盖 $p_R$ 及前述壳。原势在此盒的高度常数可非常大。上述两种实场传递的指数半径均不依赖于这个高度常数，且在每个固定 $r'/r$ 下，(1) 的单弱比较和纪录常数仍可统一选取。标记位置 $x$ 所在紧区可在大盒内另加一份小正权，按[双弱指数末段](double.md#直接桥和接入臂)的方式处理。

对位置 $L^1$ 误差，用任意有界位置权 $|\xi_x|\le1$ 乘 $d\lambda_r$。于是含 $x$ 的标签要么等同一枚普通磁窗，要么是一枚真正的无迹二次型。先开外腿，再按[矩阵切口](../tensor/cut.md#原格点恒等式)分类。单外腿接到普通磁窗，双外腿或接入两条臂，或直接接回。各路径上的矩阵有序乘积按算子范数以上述标量时间指数为绝对上界，直接项的无标记系数被零方向自内积消掉。额外的真二荷标记在臂上时多付一次实际时间，在余图中为一份无迹二次读数。有号位置权可用共同正窗控制，磁窗用实色配对，二次型用平面平方差的偶矩，所需固定高矩由[共用单位](joint.md#结论)等给出。单外腿的时间和末图实场指数由[一根远端式 (5)](../summable/weak.md#小实剂量和真实时间)和旋转得到，双外腿用[两路指数 (2)](double.md#直接桥和接入臂)。因 $ml$ 足够大，任意所需的固定剂量都能多留一倍，故在上述位置权积分中，各阶绝对上界的尾和一致趋于零。

固定 Taylor 多项式时，单弱三项按[混色表的单弱强收敛](color.md#分离位置的估计)在位置 $L^1$ 收敛到相应 Wick 表，双弱三项按[混色积分界](color.md#对混色表先证积分的一致性)一致可积，并在位置测试下用[多方向公式 (1)](copy.md#结论)。本段说明这些收敛和一致可积性仍可用于真指数。

## 逃远后只留一根外腿的读数

以下在连续位置用磁源 $\mathbf F$ 作系数记号。记
$$
     U=e_-^{\mathsf T}\int\mathbf F,\qquad
     B=e_-^{\mathsf T}\int(I-\alpha T G)^{-1}\mathbf F,\qquad
                       G_T=(I-\alpha G T)^{-1}G .
$$
$e_\pm=(e_1\pm\mathrm i e_2)/\sqrt2$。记 $\mathcal Z=\mathcal Z(T,\mathbf F)$ 为真空 Wick 张量及磁源指数均值。按[矩阵式 (1)](matrix.md#矩阵势公式)，在加 $z_{p_R}$ 之前，分别用 $W,h$ 作分母时，一、二根外腿的母式是
$$
            B\mathcal Z,\qquad
       \tfrac12[A_{e_-e_-^{\mathsf T}}(T)+ c B^2+(1-c)U B]\mathcal Z .
                                                                    \tag{3}
$$
单外腿是相同的链展开。一、二根外腿的式子都可在 $\mathbf F$ 上另取有限次导数，以及在 $T$ 上另取一次紧支方向导数。此处只用零磁源处的有限阶。$A_{e_-e_-^{\mathsf T}}$ 只读无磁系数。

给出从逐阶到 (3) 的解析核对。令 $V=\sum_i V_i$，由同壳的牛顿核平方可积和异壳间的几何衰减，
$$
       \iint V(x)G(x-y)^2 V(y)\,dxdy=O_m(l^{-1}).
$$
因此对矩阵势的系数乘一个模至多二的复数，$\sqrt V G\sqrt V$ 的 Hilbert–Schmidt 范数乘 $\|\alpha T/V\|_\infty$ 仍小于一。相应 Wick 指数、协方差和有限阶磁导数可按绝对收敛级数读出。$A$ 用零磁源的物理式除以 $\mathcal Z(T,0)$ 给出，分母是收敛高斯圈级数的指数，无零点。
分子的收敛及其一次张量导数的收敛由上一节得到。所以在上述有限阶上，(3) 可从零附近的级数传到所用剂量。矩阵、磁源方向都按复线性延拓。

在两式各沿 $e_+p_R$ 微分一次。$R\to\infty$ 时，$U,B$ 的导数均趋一，$\mathcal Z$ 的相应磁导数趋零。事实上此时其余位置及全部壳都在固定紧集，$G*p_R$ 在该集上为 $O(R^{-1})$，壳上的逆算子有界。若再在内区另插一枚二荷，含 $G*p_R$ 的项仍趋零，直接项的 $A$ 及其内区一次导数是固定 $l,d$ 的有限系数，与 $R$ 无关。对单弱式，在内区逐位置使用时也一致，因为内区与壳有正间隙，所有写出的 $G_T-G$ 核均连续。双弱式只须在 $\chi$ 的积分后使用。于是冻结 $a z_{p_R}$ 后，两行读数分别由
$$
              \mathcal Z,\qquad
                  [\ell B+(1-\ell)U]\,\mathcal Z                   \tag{4}
$$
的相应导数给出。这里 $2\ell=1+c$。真点 $z_x^2/(\alpha b)$ 在连续的 $T$ 导数中取矩阵 $2 e_+e_+^{\mathsf T}/\alpha$，其真空读数即 $\mathopen{:}Z^2\mathclose{:}$。注意 $U$ 的张量导数为零。

## 有序壳的极限

记 $\overline D=\int D_x\,d\lambda_r(x)$，其余类似。令
$$
             Q_* =e_-^{\mathsf T} e^{tT_{a_m}}\cdots e^{tT_{a_1}} e_+ .
$$
沿上述顺序，有
$$
 \begin{aligned}
        A_x&\to0,\qquad B_x\to P(x/r),\qquad C_x\to 2P(x/r)^2,\\
        \overline D&\to1-\ell+\ell Q_*,\qquad
        \overline E\to 2\ell Q_*\int\chi P,\qquad
                          \limsup\overline J<\infty .               \tag{5}
 \end{aligned}
$$
第一行的意思是在固定 $l,d,R$ 后先有位置 $L^1$ 收敛，所得极限与写出的答案之差在随后两次取限时一致趋零。

确实在内区 $G_T-G$ 有一致 $O_{m,t,a}(1/l)$ 上界，由
$\sup_{x\text{ 在内区}}\int G(x-y)^2V(y)\,dy=O_m(1/l)$ 及上节的算子界即可。$\mathcal Z(T,0)\to1$ 由圈级数从二次开始。代入 (4) 第一式即得第一行。

对第二式，用 $B$ 的格林链展开，起点在固定内区，按布朗运动向外读，矩阵次序反向。由[有序壳的布朗积分](../positive/boost.md#取壳数极限时的指数)，第一组至第 $m$ 组沿路各自的总时间趋一，原有序乘积可在均值中换成 $e^{tT_{a_m}}\cdots e^{tT_{a_1}}$。这一收敛对起点一致，且所有所需的固定指数矩有界，因壳间逆序二访由相应的壳半径比控制，布朗时序级数的壳间矩阵行和估计对 $d\ge4$ 一致。
这样 $\overline D$ 得到所写数值。$\overline E$ 中若真点留在 $\mathcal Z$，其在零源的导数为 $O(1/l)$；若在 $B$，则导数为
$$
                  2\int \chi(x)\,B(e_+\delta_x)
                           e_+^{\mathsf T}G_T(e_- f)(x)\,dx ,
$$
趋于 $2Q_*\int\chi P$。这给 $\overline E$ 的式子。$\overline J$ 中只有 $B,U$ 的一阶磁响应和两枚磁窗的收缩，均有固定 $m,t,a_i$ 下的一致界，证明 (5)。

## 去掉零时间

先固定 $\tau>0$。在 $l$ 充分大、$R$ 随后相应取足够大时，前三个读数在格距极限中的函数一致满足
$$
           C_x-A_x/\tau>p_-^2,\qquad
                         B_x<2p_+,\qquad C_x<3p_+^2 .
$$
由位置 $L^1$ 收敛，在格点上只有 $d\lambda_r$ 质量趋零的例外集需要丢掉。在其余位置把 (2) 改为
$$
              p_-^2 D_x\le 8p_+ E_x+3\tau p_+^2 J_x .
$$
右边非负可对全部位置积分，左边例外集的损失由固定 $l,d,R$ 下的一致可积性消去。因此按 (5) 取各极限，再送 $\tau\downarrow0$，
$$
                    p_-^2(1-\ell+\ell Q_*)\le16p_+^2\ell Q_* .
$$

在基 $e_+,e_-$ 中，每一因子的平面部分为
$$
          e^{-\kappa t}
              \begin{pmatrix}
                \cosh(t/2)&e^{-2a_i}\sinh(t/2)\\
                e^{2a_i}\sinh(t/2)&\cosh(t/2)
              \end{pmatrix},
               \qquad \kappa=\frac12-\frac1N>0 .
$$
$Q_*$ 为有序积的左上项。取 $a_i=iL$，其中 $i$ 是组号，先固定 $m$ 送 $L\to\infty$。任一从第一轴换出再换回的项都趋零。故 $Q_*$ 趋于 $(e^{-\kappa t}\cosh(t/2))^m$。固定充分小的 $t>0$ 再令 $m\to\infty$，即得 (1)。
