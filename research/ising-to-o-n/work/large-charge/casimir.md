# 由自由柱的硬端激发转到趋零的体积场

在三维最近邻铁磁 XY 中取 $0<\beta_0\le\beta\le\beta_\chi$。横截面 $B_R=[-4R,4R]^2$ 侧壁自由，$b=8R+1$，$M=b^2$。时间传递用[原层核](../lee/spectrum.md) $P=K_R/\lambda_0$，零场正单位首向量为 $\psi_0$。角积分用乘积 Haar 概率。记
$$
 D_j=\log\frac{P^j(\mathbf0,\mathbf0)}{\psi_0(\mathbf0)^2},\qquad
 t_j=-\left.\partial_\varphi^2\log P^j(\mathbf0,\boldsymbol\varphi)\right|_0,
 \qquad s_j=\lim_{R\to\infty}t_j/M,\qquad x_j=j^2s_j .
$$
$D_j,t_j$ 在有限自由截面取值。本文各常数只依赖固定温区及所写的几何比例。

给定正整数 $k$，取 $w=2k+1$ 层等强实场。将乘以 $\exp(h\sum_{y\in B_R}\cos\omega_y)$ 的算子记为 $A_h$。定义
$$
 f=A_h(P A_h)^{w-1}\psi_0,\qquad g=f/\langle\psi_0,f\rangle,\qquad
 F_m=\log\langle g,P^m g\rangle .
$$
这是同一平稳柱上两条等宽正场带的混合对数配分，最近两层相距 $m$。相对转角时将第二份 $g$ 整体旋转。**两带之间仍是零场原传递。** 设 $\phi_{q,i}$ 为该传递荷 $q$ 中的单位正交本征函数，能量 $e_{q,i}$，$e_{q,0}=E_q$。写
$$
 b_q(m)=\sum_i |\langle\phi_{q,i},g\rangle|^2e^{-m e_{q,i}},\qquad
 \Pr^h_{q,m}(i)=|\langle\phi_{q,i},g\rangle|^2e^{-m e_{q,i}}/b_q(m).
$$

## 结论

固定 $0<\epsilon<1/10$，$n$ 足够大，$k\ge\epsilon n$，$m\ge\epsilon n$，$N=m+8k\le n$，$R\ge n$。置
$$
 S=\frac1{n^2}\max_{2\le j\le n} x_j .
$$
则对任意 $h>0$，
$$
 \boxed{\quad
 D_N-C_\epsilon M S\left[
     \left(\frac{\sqrt S}{nh}\right)^{2/3}+\frac nR\right]
 \le F_m\le D_m .
 \quad}                                                               \tag{1}
$$
同一误差界也可用在从两带各缩为中心的**相邻两层**、各层场强为 $v$ 时，此时括号换成 $S/v^2+n/R$，最近距离相应更改，下文给出具体位置。对照[单层弱场替代 (15)–(18)](../ising-ii/weak.md)，在全局峰值 $x_n=\max_{j\ge2}x_j$ 处，达到任意小的固定比例误差只需要双层场 $C\sqrt{s_n}$，或每点强度 $C\sqrt{s_n}/n$ 的体积场。这里将先前由单臂上界得到的单层尺度 $\sqrt{n s_n}$ 降低了一因子 $\sqrt n$。只比较压力的热力学极限时 $n/R$ 误差消失。

若原题临界刚度无界，则以下两种谱结论都成立。后者使用[零剩余刚度](../continuity/onset.md)这一尚待复核的研究稿输入。

* 在 $\beta_j\uparrow\beta_\chi$ 的亚临界平板全局峰值长度 $n\to\infty$ 可取 $d=1$。
* 在 $\beta=\beta_\chi$ 本身的[下降纪录](critical.md)上可取该文的 $n,d$，有 $x_n\to\infty$，$1/d\le C\log(2+x_n)[\log\log(10+x_n)]^2$。

两种情形均取
$$
 R=\lceil Dn/d^2\rceil,\qquad
 H=M s_n,\qquad Z=d^2 H,\qquad
 h=B d^{-3} \sqrt{s_n}/n,\qquad k=\lfloor n/8192\rfloor .
$$
$D,B$ 是足够大的固定常数。于是 $h\to0$，$Z\to\infty$。有固定的 $c,C,\eta>0$，对全部 $|q|\le\eta Z$ 和 $n/2048\le m\le n/1024$ 的整数时间，同时成立
$$
 \boxed{\quad
 F_m-F_n\ge cZ,\qquad
 \Pr^h_{q,m}\{cZ/n\le e_{q,i}-E_q\le C H/n\}
       \ge 1-C e^{-cZ}.
 \quad}                                                               \tag{2}
$$
即使只考察平滑到上述软场的荷零反射偶谱，低能端权仍须指数小。这里 $R$ 的选取比[固定温度硬端比较](critical.md)多允许了一个 $1/d$ 因子，用来吸收相位矩阵的侧壁误差。亚临界情形不需要此因子。

## 加三组场

在有限图上，$p(a)$ 表示同向场 $a$ 的对数配分。令
$$
 \begin{aligned}
 I(L,H\mid W)&=p(L+H+W)+p(W)-p(L+W)-p(H+W),\\
 A(L,H\mid W)&=L^\mathsf T K_{L+H+W}H,\qquad
 K_c(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_c .
 \end{aligned}
$$
在证明 (1) 时 $H$ 临时表示右侧源，所有场均非负且同向，允许层场强趋于无穷。用[任意背景的正交比较 (14)](../ising-ii/weak.md)和[相位单调性](../lee/phase/rayleigh.md)，有
$$
 0\le I(L,H\mid W)\le 2\log(2) A(L,H\mid W),\qquad
 I(L,H\mid0)\le I(L,W\mid0)+I(L,H\mid W).                             \tag{3}
$$
第二式是先把 $W$ 并到 $H$ 增场，再拆开。还有
$$
 A(L,H\mid W)\le A(L,H\mid w')+L^\mathsf T K_{L+W} w'                  \tag{4}
$$
对任意 $w'\ge0$ 成立。确实，把 $L$ 保持为单独标签，在另一标签 $H+W$ 上增添 $w'$，两标签曲率只增不减。移项后，$L$ 与 $W$ 的交叉读数在添场后只减不增，因[横向核逐项随场下降](../lee/response.md)。剩下两个交叉项分别从核中去掉 $W$ 或 $H+w'$ 即得 (4)。

把 $L,H$ 置于 $0,N$ 两个固定端面，$W$ 置于 $[N-4k,N-2k]$ 的每一层，场强 $h$，另设 $W'$ 为其关于中间的镜像。在有限外接长柱中逐次用 (3)，再令外接长度趋于无穷，得到
$$
 D_N\le F_m+2\log(2)\big[A(L,H\mid W)+A(L,W\mid W')\big].
$$
第二项可把 $W$ 增强为在 $N-4k$ 处的全固定端。事实上沿着 $V$ 的增加，$K_{V+U}V=\langle\cos\theta\rangle_{V+U}-K_{V+U}U$ 逐点不减，由 Ward 等式、Ginibre 及横向单调性成立。把 $W$ 最近的一层加到无穷后，后方场只见一个角，不能再影响前方的标签交叉项。为核对极限，可对独立标签角的对数配分取混合导数，先将固定层角度平移，再用归一化固定场趋于点质量，导数只打在有限普通边上。由时间反射，这两个误差都归为相距 $a$ 的两固定端与距其中一个端面 $2k$ 到 $4k$ 的带，其中 $a=N$ 或 $N-4k$，带至另一端面距离至少 $m$。同样的增场把两带最近的层各自锁定，给出 $F_m\le D_m$。平稳柱解释来自有限外接长度先趋于无穷的首投影，并可先在固定层两端共同锁定后再作外接极限。

## 环面上的双层切口和体积平均

暂给横向加周期边，不改变时间方向。以下写 $L,H$ 为 $0,a$ 处的固定层，软带中心为 $z$。距离参数均为 $n$ 的固定正比例。任何两组相距至少 $c_\epsilon n$ 的层场，若第一组是一个整层、第二组全在其一侧，则其曲率至多 $C_\epsilon M S$。事实上按[贴片与环带](rim.md)将第一层拆成 $O_\epsilon(M/n^2)$ 个半径 $r=\lfloor c'_\epsilon n\rfloor$ 的贴片，另一组在半径 $4r$ 盒外，$4r$ 盒嵌入环面。把盒外全固定到第二标签，每片至多 $6\mathcal T_r$，且 $\mathcal T_r\le(8r+1)^2s_{2r+2}\le C n^2 S$。这也适用于内部补过硬层或减弱普通边的两标签比较。

取 $w'$ 在 $z,z+1$ 两层各有强度 $v$。将两层之间的时间边强度从 $0$ 变到 $\beta$。按[双端普通边导数 (2)](derivative.md)，令 $U=K_{L+H+w'}L$、$V=K_{L+H+w'}H$，在每条切口边 $ij$ 上，
$$
 \partial_{J_{ij}} A(L,H\mid w')\le U_i V_j+U_j V_i .
$$
可先在有限端场下使用。全程 $(w')^\mathsf T U,(w')^\mathsf T V\le C_\epsilon M S$，只需从核中去掉另一端，补齐切口，再用前述贴片上界。由横向平移，切口两层上每点 $U_i,V_i\le C_\epsilon S/v$。切断时两端独立，故
$$
 A(L,H\mid w')\le C_\epsilon M S^2/v^2.                                \tag{5}
$$
这就是[平板切口插值](shift.md)在此处保留的直接贯穿项。

对 (4) 第二项已恢复全部普通边。删除原来 $H$ 端的外场，此时图为 $[0,a]$ 的自由时间柱，右端场被删除的做法指先在端层施加有限场再将其强度置零。对 $i=z,z+1$ 两层的任一点，有
$$
 [K_{L+W}L]_i\le C_\epsilon S/(k h).                                  \tag{6}
$$
具体地，取 $l=\lfloor\min(k,m)/4\rfloor$，$J=[z-l,z-1]$。对 $y\in J$，设 $r=i-y$，这里 $i$ 也表示时间坐标，$1\le r\le l+1$。先将 $W$ 减到 $J+r$ 上同样强度的场，再将 $r,a-l-1+r$ 两层锁到 $L$，由 (3) 后所述硬响应单调性，读数只增不减。因 $J+r\subset[z-k,z+k]$，并且新右端在原图内且距 $J+r$ 至少 $c_\epsilon n$，平移后得到同一个 $[0,a-l-1]$ 区间上、两端同角固定且 $J$ 上有场 $h$ 时在 $y$ 处的硬响应。对 $y$ 平均，乘 $h|J|$ 后由横向平移就是两端合并对 $J$ 的单位面积曲率。分开两端时分别从核中去掉另一端，再用贴片上界得 (6)。这里用 $a-z\ge k+\min(k,m)$ 以及 $z\ge k+\min(k,m)$，这由两次替代的实际位置成立。

于是由 (4)–(6)，
$$
 A(L,H\mid W)\le C_\epsilon M S\left( S/v^2+v/(kh)\right).
$$
取 $v=(S k h)^{1/3}$ 得 (1) 中第一项误差。若只用相邻双层，则直接采用 (5)，右带取 $z=N-3k$，左带关于中间镜像，最近层距改为 $N-6k$。

## 只在恢复自由侧壁时付周长代价

在长 $a$ 柱上对三组场 $L,W,H$ 的角速度作二次型。写 $C$ 为加周期边后的矩阵减去原矩阵。由[相位 Rayleigh 单调性](../lee/phase/rayleigh.md) $C\succeq0$，且
$$
 |A_{\rm 自由}(L,H\mid W)-A_{\rm 周期}(L,H\mid W)|
 =|C_{LH}|\le\sqrt{C_{LL}C_{HH}} .
$$
不能直接假定交叉项对增边单调。两对角元分别对应一端相对于其余两组的两标签曲率差，都至多 $C_\epsilon M S n/R$。这里给出 $C_{LL}$ 的具体比较。

把周期底面中距横向接缝至多 $r$ 的点拆成至多 $Cb/r$ 个半径 $\lfloor r/8\rfloor$ 的贴片，取 $r=\lfloor c''_\epsilon n\rfloor$ 小于所有组间距离的四分之一。用两标签曲率对各组的次可加性，把这些贴片和剩下的底面内区分别处理。每片至多 $C n^2 S$，理由同前。只留底面内区场时，将横向接缝两侧的最外圈在 $0$ 至 $a$ 层全部锁到 $W+H$ 的标签，这会增大该两标签曲率。此时加上的周期边只给出常数，可以撤掉。再在原自由图上用次可加性拆成内区对 $W+H$、内区对所锁侧壁两项。前一项补足底面即可，后一项从侧壁分片，片数至多 $C_\epsilon b/n$，距内区至少 $r$，故总误差至多 $C_\epsilon b n S$。这是[周长比较](rim.md)直接用于一条周期开缝的版本。对 $C_{HH}$ 反射同理，薄层也完全相同。代回 (3) 完成 (1)。

## 下降纪录上只需量测软向量

先说明两种尺度选择在原自由截面上都给
$$
 S\le C s_n,\qquad D_{\lfloor n/256\rfloor}-D_n\ge c d^2H.             \tag{7}
$$
亚临界时选[全局平板峰](force.md)所给的一列，$x_n\to\infty$，$d=1$，$S=s_n$。由[周长误差 (1)](rim.md)，$t_n\ge(1-C/D)H$，这里 $\mathcal T_{\lfloor n/8\rfloor}\le C n^2s_n$ 由峰值定义。若 $l=\lfloor n/256\rfloor$，用[固定端倾斜求和](bracket.md)和[平板上界](slab.md)，对 $0<u\le1$ 有
$$
 \tfrac12 u^2 t_n\le D_l-D_n+(n-l)M g_\beta(u/(n-l))
                  \le D_l-D_n+C H u^3 .
$$
末步用 $g_\beta(v)\le s_j(\cosh(jv)-1)/j$ 取 $j=\lceil1/v\rceil$，再用 $j^2s_j\le x_n$。先取 $D$ 大，再取 $u$ 足够小即可。

固定临界温度时，用[三个长度的下降选择和式 (6)](critical.md)。对任意 $j\le n$，先用不超过 $j$ 的最大二进长度及 $s_j$ 递减，得 $S\le4s_n$。该文式 (6) 的证明对这里更大的 $R$ 原样给出右侧 $c d^2M s_n$，因为用到截面下界的地方只有 $t_n\ge (1-d/100)M s_n$，另外两长度均用平板上界。具体地，情形一的 $d$ 固定，得到 $c M s_n$，情形二在该文三长度凸性中取虚角平方等于小常数乘 $d$ 得 $c d^2 M s_n$。这里保留了 $M$，没有套用该文特定长宽比下的 $d^2 M s_n\asymp x_n$。

按 (2) 上方选取 $h,k$。由 $s_n\le \beta_\chi/n$ 和所述 $1/d$ 上界，$h\to0$。给定 $n/2048\le m\le n/1024$ 时 $N=m+8k\le\lfloor n/256\rfloor$。$D$ 序列递减。固定 $\epsilon=1/20000$，(1) 的误差至多
$$
 C H d^2(B^{-2/3}+D^{-1}) .
$$
取 $D,B$ 足够大，因 (7) 的 $c$ 可与这两常数无关，便有 $F_m-F_n\ge c_1 Z$。特别 $F_m\ge c_1 Z$，因 $F_n\ge0$ 来自真空权一。

## 从混合压力转到各荷

令 $T_m$ 是两条软带的相对角曲率，由[正交场和角零点](../lee/phase/angle.md)及增场到硬端，
$$
 c Z\le F_m/(2\log 2)\le T_m\le t_m\le C H .
$$
时间长度 $m$ 的带间谱给 $b_q(m)/\exp(F_m)$ 恰是相对角配分归一化后的 Fourier 质量。它关于整数荷对称、对数凹，且对数矩母函数 $P_m(u)$ 满足
$$
 T_m u^2/2\le P_m(u)\le T_m(\cosh u-1).
$$
上述有限图比较可先在长柱内对两带做，再在固定 $R,h,n$ 令外侧时间趋于无穷。角偏移在带的场上实现，有界复紧集上一致收敛由固定有限支撑和首投影给出。此处不能直接用硬端的接线下界。

取小的固定 $u>0$。在 $j\ge u T_m/4$ 的项上，原概率总和至少 $\tfrac14 e^{-C u^2T_m}$。事实上 $j<uT_m/4$ 对矩母函数至多贡献 $e^{u^2T_m/4}$，其余项用 Cauchy 和 $P_m(2u)$ 上界即可。原分布的 $j>10T_m$ 尾部由 $P_m(1)$ 至多是 $e^{-9T_m}$。按对称对数凹性，故每个 $|q|\le u T_m/4$ 都有
$$
 b_q(m)\ge \frac{\exp(F_m-C u^2 T_m)}{C(1+T_m)} .
$$
为在 $d\to0$ 时避免 $T_m/Z$ 损失，实际把 $u$ 换为 $u_0\sqrt{Z/T_m}$，其中 $u_0$ 是小的固定常数。证明不变，因为 $u^2T_m=u_0^2Z\to\infty$，且 $uT_m\ge c u_0 Z$。又 $\log(2+H)=o(Z)$，由 $H\asymp x_n/d^4$ 及所列 $1/d$ 上界可见。取 $u_0$ 足够小，便对 $|q|\le\eta Z$ 得
$$
 \log b_q(m)\ge F_m-c_1 Z/4 .
$$

由 $t_n\asymp H$、$t_{\lfloor n/2\rfloor}\le C H$ 和[边际能量估计 (2)](proof.md)，减小 $\eta$ 有 $nE_q\le C |q|\le c_1 Z/4$。于是
$$
 \mathbb E^h_{q,m}e^{-(n-m)(e_{q,i}-E_q)}
 = e^{(n-m)E_q} b_q(n)/b_q(m)\le e^{-c_1 Z/2}.
$$
取 $r=\lfloor n/4096\rfloor$，另一方面
$$
 \mathbb E^h_{q,m}e^{(m-r)(e_{q,i}-E_q)}
 \le b_q(r)/b_q(m)\le \exp(C H),
$$
这里 $F_r\le D_r\le 2\log(2)t_r\le C H$。两尾分别用指数 Markov 即得 (2)。在 $q=0$ 时 $g$ 关于角反射为偶，只需该子空间。

亚临界性保证每个温度有全局峰，临界性在固定温度的版本经零剩余刚度输入选出有下降的纪录。其余比较对一般固定正温度也成立。若能在这些候选列中证明某个所列时间有 $\Pr^h_{0,m}\{e_{0,i}\le o(Z/n)\}\ge\exp[-o(Z)]$，即足以排除无界刚度。目前没有该下界。虽然 $h$ 逐点趋零，每带的总场强仍是 $M(2k+1)h$，不能直接用固定截面上的小场连续性处理这一列试探向量。
