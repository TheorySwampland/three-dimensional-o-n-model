# 不假定四阶矩的磁通法向回归

**研究推导，待复核。** 三维全空间，固定 $m\ge0$，$L=-\Delta+m^2$。记 $P_T$ 为向量场的横向投影。以下引理用于[排除方差损失](escape.md)及[单一质量的联合律](law.md)。关键是守恒使法向分量的同向高频估计少付一阶导数。

## 外部的法向二次型

令 $Q$ 是一个有界闭坐标盒或空集。设 $X$ 是实向量测试上的随机线性泛函，对紧支光滑 $f,u$ 有
$$
   \|X(f)\|_{L^2(\mathbb P)}\le C\|P_T f\|_2,\qquad
   E[X(Lu)e^{iX(f)}]=0
       \quad\text{若 }\operatorname{supp}u\cap(Q\cup\operatorname{supp}f)=\varnothing .
                                                               \tag{1}
$$
不要求 $X$ 平稳。取 $D_f$ 为 $Q\cup\operatorname{supp} f$ 的补集的无界连通分量。对任一单位向量 $n$，取沿 $n$ 的坐标为时间 $s$、另两坐标为 $y$。则存在只含横向导数、常系数、次数至多二的偶算子 $P_{f,n}(\partial_y)$，使
$$
    E[X(n L u)X(n v)e^{iX(f)}]
                 =\int u P_{f,n}(\partial_y)v ,
          \qquad \operatorname{supp}u\subset D_f .                 \tag{2}
$$
这里 $u,v$ 是标量光滑紧支测试。允许 $v$ 穿过外部标号。

**证明。** 以 $B_{ij}(u,v)$ 记左边两枚方向分别取 $e_i,e_j$ 时的配对。将 (1) 中 $f$ 改成 $f+t e_j v$ 后求一次导数，得到该配对在 $u,v$ 互离时为零。由[对角核展开](../gauge/contact.md#两槽的局部引理)，在每个局部盒上有
$$
   B_{ij}(u,v)=\sum_{|\alpha|\le2}
                  \langle A_{ij,\alpha},u\partial^\alpha v\rangle .
                                                               \tag{3}
$$
次数上界由相反相位振荡时 $O(1+R^2)$ 得到，系数为分布，约定导数只在第二槽，故交集上唯一。由局部性，$v$ 可先截在 $u$ 的支撑附近。

取 $B_{nn}=\sum n_i n_j B_{ij}$。在两槽分别乘 $e^{-iRs},e^{iRs}$，(1) 给其模 $O(1)$。确实
$$
 \|P_T(n e^{iRs} v)\|_2=O(R^{-1}),\qquad
 \|P_T(n L(e^{-iRs} u))\|_2=O(R).
$$
第一式由 Fourier 表示中因子 $|p_y|/|(p_y,p_s+R)|$ 分内外两段得出，第二式展开 $L$ 即得。于是 (3) 中相应算子 $T_n$ 不含时间导数。具体地，从最高时间导数往下，振荡多项式的首项给出相应横向微分算子为零。由两次 $L$ 的交换，
$$
                      T_n L=L T_n^{\mathsf t}
$$
于 $D_f$，上标为双线性形式的形式转置。比较二次和一次时间导数系数，得 $T_n=T_n^{\mathsf t}$ 及 $\partial_s T_n=0$。此处是分布系数的导数，横向算子仍按 (3) 的次序排列。

将导数下标 $\alpha$ 固定在原坐标，令 $a(z,n)=\sum n_i n_j A_{ij,\alpha}(z)$。由上式，$(n\cdot\partial_z)a(z,n)=0$，对任意实 $n$ 由齐次性成立。这迫使每一系数在位置上是次数至多二的多项式。给出代数细节，令
$$
          p(h,n)=(h\cdot\partial_z)^3 a(z,n),\qquad
          D=n\cdot\partial_h,\qquad D^*=h\cdot\partial_n .
$$
则 $Dp=0$。对位置先配任意测试，余下看作多项式，令各不同单项式正交，范数平方取多指标阶乘。上面两个算子互为伴随，而 $[D,D^*]=n\cdot\partial_n-h\cdot\partial_h$。所以 $\|D^*p\|^2=-\|p\|^2$，得 $p=0$。三阶导全消失和连通性给多项式结论。

最后，$D_f$ 包含全部充分远的位置。把任意固定两槽一起平移到远处，(1) 给共同上界。配对关于平移是多项式，故只能为常数。由 (3) 的唯一性，$T_n$ 在整个 $D_f$ 具有常系数。自转置性再排除奇次项。证毕。

## 逃逸场的外部零方差

在 (1) 外再设对每个固定紧支光滑 $v$ 有
$$
                      E|X(\tau_z v)|\to0\qquad(|z|\to\infty).
                                                               \tag{4}
$$
则
$$
              X(Lu)=0\quad\text{于 }L^2(\mathbb P)
                            \quad(\operatorname{supp}u\cap Q=\varnothing).
                                                               \tag{5}
$$
这是[角场外部调和引理](../diagonal/innovation.md)的向量版本。以下详细说明切片与所需的两次分割。

固定一个方向 $n$，记 $Z(v)=X(nv)$。对横向光滑紧支 $\psi$，记 $Y_s(\psi)=Z(\delta_s\otimes\psi)$。由 (1) 及[法向切片的投影计算](../gauge/slice.md#切片的构造)，有
$$
 \|Y_s(\psi)\|_2^2\le C'\int |p|\,|\widehat\psi(p)|^2\,d^2p,\qquad
 \|Y_s(\psi)-Y_r(\psi)\|_2^2\le C'|s-r|\,\|\nabla\psi\|_2^2 .
                                                               \tag{6}
$$
以光滑时间平均在二次均方中定义。沿横向平移到远处，(4) 对此读数仍成立，因平滑逼近的误差对平移一致。

将 $\psi$ 沿横轴平移 $k$ 得 $\psi_k$，$k\to\infty$。对固定连续紧支分段线性时间函数 $p$，置
$$
 V_k(p)=Z(L(p\otimes\psi_k))
       =Z(-p''\otimes\psi_k)+ Z(p\otimes(-\Delta_y+m^2)\psi_k).
$$
右边第一项为有限个切片之和。光滑逼近只要在时间一阶 Sobolev 范数中成立即可。确实第一项由 $P_T$ 在法向方向的乘子界控制，其二次范数至多 $C\|p'\|_2\|\nabla\psi\|_2$。第二项的二次范数至多 $C_\psi\int |p|$，由 (6) 积分。

若一个事件 $E_k$ 只读有限张 $Y_s(\psi_k)$，且 $p$ 在所读各时刻的值均为零，则对充分大 $k$，
$$
                  E[V_k(p)^2\mathbf1_{E_k}]
                     = E[V_{-k_0}(p)^2\mathbf1_{E_k}] .           \tag{7}
$$
$k_0$ 取在 $Q$ 的反向远侧，固定即可。先将 $p$ 逼近为光滑并在各片附近恒零，利用在各分段的零端值。再用足够薄的时间平均逼近外部片。两份测试的支撑都在外部标号与 $Q$ 的共同补集无界分量中，沿不穿过 $Q$ 的横向射线即可离开。对外部片的任意线性组合取作 (2) 的 $f$，把 $v$ 取为 $L u$，两次平移的积分相等。先送薄片再撤出内部逼近，最后用有限维 Fourier 唯一性得 (7)。特别，若 $P(E_k)\to0$，右边趋零。

取 $0<l<1/2$，令
$$
 \Delta_1=Y_l(\psi_k)-Y_0(\psi_k),\qquad
 \Delta_2=Y_{2l}(\psi_k)-Y_l(\psi_k),\qquad D=\Delta_1+\Delta_2 .
$$
它们对固定 $l$ 随 $k\to\infty$ 依概率趋零。取 $p(s)=\min(s,2l-s)/2$ 于 $(0,2l)$，外部延零，则 $\Delta_1-D/2=V_k(p)+O_{L^2}(l^2)$。再取 $q_l(s)=-l(s+1)$ 于 $(-1,0)$，$q_l(s)=s-l$ 于 $(0,l)$，外部延零，则 $\Delta_1=V_k(q_l)+O_{L^2}(l)$，因 $-q_l''=\delta_l-(1+l)\delta_0+l\delta_{-1}$。对任意 $\eta>0$，用 (7) 得
$$
 \begin{aligned}
  \limsup_k E[(\Delta_1-D/2)^2\mathbf1_{\{|D|>\eta\}}]&\le C_\psi l^4,\\
  \limsup_k E[\Delta_1^2\mathbf1_{\{|\Delta_2|>\eta/4\}}]&\le C_\psi l^2 .
 \end{aligned}
$$
在 $|D|>\eta$ 上，或 $|\Delta_1-D/2|\ge |D|/4$，或两个增量皆大于 $|D|/4$，均取绝对值。故先送 $k$ 再送 $\eta\downarrow0$ 得 $\limsup_k E D^2\le C_\psi l^2$。

另一方面，$D=V_k(q_{2l})+O_{L^2}(l)$。在 (2) 取 $f=0$，记 $P=P_{0,n}$，由光滑逼近
$$
    E V_k(q_{2l})^2
       =\|q_{2l}'\|_2^2(\psi,P\psi)
            +\|q_{2l}\|_2^2(\psi,P(-\Delta_y+m^2)\psi)
       =2l(\psi,P\psi)+O_\psi(l^2).
$$
于是 $\psi$ 任意时 $(\psi,P\psi)=0$，由对称性 $P=0$。在 (2) 中再取 $v=Lu$ 即得各方向的 (5)。论证只要求盒外的一阶矩消失，未将远处平方的一致可积性作为前提。
