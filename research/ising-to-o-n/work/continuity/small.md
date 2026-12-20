# 低分量的两个短证明

以下两段相互独立。均在三维最近邻单位球面铁磁、固定 $0<\beta<\infty$ 下使用。第一段讨论平移不变 Gibbs 态的分类，第二段只对磁化 $me$ 满足 $m>0$ 的平移遍历 Gibbs 态作长波估计。

## 三分量也用同一稀疏变分式

在[等长证明](sphere.md#固定一个磁化坐标)中，$N\ge4$ 的限制只用来证明每个固定标记图的压强关于 $\lambda^2$ 凹。三分量可以直接使用[球面多项式连接](../os/contraction.md#直接把球面因子接到多项式上)。对给定稀疏参数 $s>0$，在那里的 $\mathcal L(t)$ 取
$$
 T=Y,\quad V=X,\quad W=Z,\quad z=X+\mathrm i Z,\qquad
 A_{ij}=B_{ij}=J_{ij},\quad b_i=s\delta,\quad p_i=q_i=s/2.
$$
$w_i(Y_i)$ 为落在 $i$ 的全部标记因子之积，空积为一。它严格正、连续且对数凹。对所有 $t\ge0$ 有
$$
 \mathcal L(t)=
 \int \prod_i w_i(Y_i)
 \exp\left\{\sum_{i<j}J_{ij}s_i\cdot s_j+
            s\sum_i(\sqrt t\,X_i+\delta Y_i)\right\}\prod_i ds_i .
$$
确实，把两种荷源按总次数展开，绕 $Y$ 轴共同旋转，只有 $z,\bar z$ 的次数相等时存活。此时 $t^j=(\sqrt t)^{2j}$，所以两源系数可同时换成 $s\sqrt t/2$。有限图上绝对收敛，$t=0$ 也成立。连接定理给 $\log\mathcal L(t)$ 凹，即所需结论。这里并未要求带标记的三分量图仍剩两个完全无场的轴。

接[淬火变分式](quenched.md)、[单点边缘紧性](marginal.md)及[固定磁化坐标后的证明](sphere.md#若有另一长度必有靠近最大值的一整段)即可。该证明所用[球谐严格正性](../embedding/charge-axis.md)包含三分量。于是三分量和四分量以上的分类可以共用同一个变分论证，不需另作复场延拓。

## 二至四分量的纵向振幅

记 $X=e\cdot s$。取 $k=1$（$N=2,3$）或 $k=2$（$N=4$）。由[分类](sphere.md)和[支撑面](face.md)可用同轴非负场的有限图逼近。使用[单点多项式的联合长波](../embedding/polynomial.md)，只需要一至四次。记长波向量为 $[F]$，取内积时省去共同的牛顿核因子。

### 二元记录与径向秩

对任意秩 $k$ 的正交投影 $P$，令 $r=|Ps|^2$。固定 $t>0$，取[稀疏记录](../longitudinal-zero/sparse.md)中的成功概率读数 $H=(1+r)/3$、抽样概率 $p=t^2/R^2$、二进尺度 $R$。对 $D_R=[0,R)^3\cap\mathbb Z^3$，记中心化归一和为 $S_R$。给定自旋时，
$$
 R^{-5/2}\sum_{i\in D_R}\left(\frac{\mathbf1_{\{\omega_i=+\}}}p-\nu H\right)
$$
是 $S_R(H)$ 的无偏估计，条件方差至多 $R^{-5}R^3/p=1/t^2$。故
$\mathbb E\operatorname{Var}(S_R(r)\mid\omega)\le9/t^2$。
令 $d(r)$ 为 $r^2$ 减去其长波沿 $[r]$ 的投影所对应的一次项，$[r]=0$ 时不减。固定记录只引入严格正的径向单点权，故[径向正关联](../embedding/association/rank.md#适用范围)仍成立。二分量用两组 Ising 符号，均可把同向场的两个投影取成非负。对 $M\ge\operatorname{Lip} d$，将 $Mr\pm d$ 的和式代入得
$$
   \mathbb E\operatorname{Var}(S_R(d)\mid\omega)\le9M^2/t^2 .
$$
另一方面，$[d]$ 与 $[H]$ 正交，故[稀疏记录 (1)](../longitudinal-zero/sparse.md)给 $\|\mathbb E(S_R(d)\mid\omega)\|_2\to0$。先送 $R$ 再送 $t$，得 $[r^2]\in\mathbb R[r]$。

### 只取和纵向的内积

写 $u=e\cdot Pe$，$c=(k+2)/(N+4)$，$d_0=k(k+2)/((N+2)(N+4))$，
$h(u)=u^2-2cu+d_0$。以 $Y$ 记任意单位横轴，$a_l=\nu((X+\mathrm iY)^l)$。只用 $a_2,a_4>0$，可在同向非负场的有限图上给定 $X,Y$ 外的投影，应用[圆周电荷比较](../embedding/charge-axis.md#整数电荷的二次幂下界)，乘回半径并用 Jensen 得 $a_l\ge m^{l^2}$。二分量半径恒为一。

由[转动与四次调和式](../embedding/association/harmonic.md#转动与投影)，对于 $0<u<1$，
$$
                [h(r)]=2(a_4/a_2)(u-c)[r].
                \tag{1}
$$
具体地，取 $Pe=ue+\sqrt{u(1-u)}\,y$，$y$ 是单位横轴。径向秩给共线，转动泛函给两个向量的读数分别为 $2\sqrt{u(1-u)}a_4 h'(u)$ 与 $2\sqrt{u(1-u)}a_2$。这也适用于 $N=2$。

只需考察线性泛函 $\ell(F)=([F],[X])$。它在固定 $e$ 的群下不变。因此
$$
   \ell(h(r))=b\,h(u),\qquad
   \ell(r)=\frac{Nu-k}{N-1}\ell(X^2)
$$
其中 $b$ 与 $P$ 无关。第一式由于 $h(r)$ 的齐次化是四次调和式，轴对称四次调和式由在 $e$ 的值决定。第二式只用各横向平方读数相同且 $\ell(1)=0$。在 (1) 中取 $u=c$ 得 $b=0$，因为 $h(c)=d_0-c^2\ne0$。再取 $0<u<1$ 且 $u\ne c,k/N$ 得 $\ell(X^2)=0$。故对任何包含 $e$ 的 $P$ 也有 $\ell(r)=0$。这一步完全不需要分离横向无迹二次张量。

### 单键扰动与距离归纳

从现在起固定包含 $e$ 的 $P$。记 $C_{ij}=Ps_i\cdot Ps_j$，采用[纵向稿](../embedding/association/longitudinal.md#两个窗口的协方差)的双窗泛函 $L_R(H)=\mathcal C_R(H,X)$。上段只需给出 $L_R(r)\to0$。纵向稿 (2) 对每个固定窗 $D$ 给出
$$
              |L_R(H)|\le K_D\|H\|_{L^2(\nu)}.                       \tag{2}
$$
由该稿[一次径向分部积分](../embedding/association/longitudinal.md#一次径向分部积分)至 (4)，得每条最近邻边 $b$ 均有 $L_R(C_b)\to0$。那里只用 $L_R(r)\to0$ 及其固定平移版，平移造成的边界项在归一和中是 $O(R^{-1/2})$。二分量的两组方向均为 Ising，径向先验取 $\mathrm{Beta}(1/2,1/2)$ 即可。

现在设 $H=C_{ij}$，$L_R(H)\to0$。固定一条最近邻边 $b$，对 $|\delta|<\beta/2$ 令 $W=\exp(\delta C_b)$。给定振幅，两块的方向耦合仍非负，纵向块在 $b$ 上的裸强度为 $\beta+\delta$，横向块不变。两块强度无需相等。径向格条件仍由两块各自的格条件相乘得到。条件方向的正关联和条件均值的单调性给
$\operatorname{Cov}_{\nu^W}(H,X_a)\ge0$
对每个 $a$ 成立。具体地先在有限同向场图上改变这一个强度，再取局部极限。权乘在固定窗，故极限就是 $\nu^W=W\nu/\nu W$。

平移 $H,W$ 时保持二者的相对位置。把上式乘 $(\nu W)^2$ 后对双窗求和，得
$$
            (\nu W)L_R(WH)-\nu(WH)L_R(W)\ \ge0 .
$$
对 $|\delta|\le\min(1,\beta/4)$ 展开为
$$
 L_R(H)+\delta\big\{L_R(C_b H)+\nu(C_b)L_R(H)-\nu(H)L_R(C_b)\big\}
          +O_D(\delta^2)\ \ge0 .
$$
余项一致于 $R$，因为 $|C_b|,|H|\le1$ 且 (2) 只用同一固定支撑。分别代入两个符号，先固定 $|\delta|$ 送 $R\to\infty$，再送 $|\delta|\to0$，遂得
$$
                         L_R(C_b H)\longrightarrow0 .                 \tag{3}
$$
此处不用极限泛函的可微性，也不用比较两种耦合下的协方差之比。

取 $b=(j,l)$，$i,j,l$ 互异。若 $k=1$ 则 $C_{ij}C_{jl}=r_j C_{il}$。若 $k=2$，方向角记为 $\theta$，则
$$
 2 C_{ij} C_{jl}
   = r_j C_{il}+r_j\sqrt{r_i r_l}\cos(\theta_i-2\theta_j+\theta_l).
$$
右边两项各与 $X_a$ 协方差非负。条件方向用余弦字的 Ginibre 不等式，条件均值用非负且递增的系数与径向格条件。因此 (3) 给 $L_R(r_jC_{il})\to0$。以 $T_\epsilon=\min(1,r_j/\epsilon)$ 代入，有
$$
          0\le\epsilon L_R(T_\epsilon C_{il})\le L_R(r_j C_{il}),
$$
因为两个振幅因子 $\epsilon T_\epsilon$ 和 $r_j-\epsilon T_\epsilon$ 都非负递增。单点边缘绝对连续给 $r_j>0$ 几乎处处，由 (2) 去掉截断，得 $L_R(C_{il})\to0$。按格距归纳，从同点和邻点即达任意固定两点。

最后按[块磁化](../embedding/association/longitudinal.md#块磁化)，对边长阶 $b$ 的投影块平均 $U_b$ 用 $L_R(|U_b|^2)\to0$。由块四阶矩和纵向稿 (2)，$|L_R(|U_b-me|^2)|\le C b^{-1/2}$。先送 $R$，再送 $b$，余下 $2m\lim_R L_R(X)=0$，故 $a_L=0$。这里只用二进尺度确定已知全尺度协方差中的一个系数，结论仍是[全部正实尺度](transverse.md)。
