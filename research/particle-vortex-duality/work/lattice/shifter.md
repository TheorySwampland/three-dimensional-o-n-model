# 任意齐次质量的局部换荷和中性代数

**研究定理，推导待复核。** 沿用[任意单侧端点的实时间域](fullmass.md#结论)和[循环性、楔对偶及强交换](wedgeall.md#结论)。以下 $O$ 为任意开小盒，$\boldsymbol Q$ 由扇区标号给出。用 $\mathfrak N(O)\subset\mathfrak A(O)$ 表只由 $O$ 中法向流 $j^0$ 的实时间涂抹生成的酉代数。

## 结论

在任意 $O$ 中都有一枚局部酉元 $V_O$ 满足
$$
 V_O\mathcal H_b=\mathcal H_{b+1},\qquad V_O\in\mathfrak F(O),
 \qquad e^{iu\overline{Q(g,h)}}V_Oe^{-iu\overline{Q(g,h)}}=e^{iu}V_O.
                                                                    \tag{1}
$$
此处 $Q(g,h)=j^0(g\otimes h)$，[覆盖条件](ward.md#结论)按欧氏空间距离与速度一取，即 $h=1$ 于盒的空间投影，且 $|s-t|<\operatorname{dist}(x,\operatorname{supp}\nabla h)$ 对 $(s,x)\in\overline O,\ t\in\operatorname{supp}g$ 成立，$\int g=1$。可只用法向流酉和正负单位点单极的极部分来构造 $V_O$。

在 $\mathcal H_0=\mathcal V$ 下，[中性归属、整数自同构合成、统计因子一及场网对偶](chargefield.md)逐式适用，因而也适用于[指定单侧真空](../wallfield/neutral.md#结论)。这里没有用临界端点的总荷耗尽或不同整数荷之间无交织。

## 覆盖荷的局部作用

若 $B$ 是荷 $l$ 的场词，支撑在 $O$，则 $[Q(g,h),B]=l B$ 于 $\mathcal E$。由整级数可将该式指数化并传给图闭包及极分解。特别覆盖荷对所有线性场酉群在 $O$ 内的作用为恒等。说明这里如何避免用临界处未核对的等时型域。

只须取一枚插入 $X$，为外荷 $-l$ 的定标点、热场或磁流，后两者取 $l=0$。令法向磁通窗 $h$ 的欧氏时间为 $\tau$，$X$ 的为 $\sigma$。左右取[严格分时的准备](wedgeall.md#分时稠密性与公共核心)，在中间插入区两端都留正空带。用 $F$ 表这两枚插入与其余端点的原欧氏配对，$G$ 表没有法向窗的配对。由[带荷的分布 Ward 式 (3)](../current/puncture.md#结论)在该区域内有
$$
       \partial_\tau F(\tau,\sigma)
                =F_{\nabla h}(\tau,\sigma)
                         -l\,\delta(\tau-\sigma)G(\sigma).
                                                                    \tag{2}
$$
其中 $F_{\nabla h}$ 用欧氏空间磁通对 $\nabla h$ 代替法向窗，非零荷时 $h$ 在点处为一。线性 $X$ 的读法先在两时间变量同时涂抹，再对源求导。严格分时端点可先按互离小窗测试。由于 $X$ 与 $\operatorname{supp}\nabla h$ 有正空间间隔，$F_{\nabla h}$ 此处连过对角为光滑函数。因而两侧有序配对的跳跃恰为 $F(\sigma-,\sigma)-F(\sigma+,\sigma)=lG(\sigma)$。具体先作为分布对 $\tau$ 积分 (2)，扣除光滑原函数和阶跃项后只剩不依赖 $\tau$ 的分布，取一个严格有序的开片即知它在 $\sigma$ 上也光滑。无需预设两个流等时有乘积。

把 $\sigma$ 取零后按[相对时间的延拓](ward.md#相对时间的解析延拓)粘合两侧的导数。所需的相对时间类空交换正是[全质量域](fullmass.md#完整类空交换)对 $X$ 和空间磁通的结论。支在任意小空间片的线性 $X$ 可先涂抹，再对两片之间最小距离以内的相对时间使用。粘合后的原函数差由 (2) 是常量 $lG(0)$，得到所需的实时间型等式。延给 $\mathcal E$ 用严格分时准备在域拓扑中稠密，因加小段正时间仍为分时准备，且把 Hilbert 范数连续送入域拓扑。将两时刻一同平移并分别涂抹，得到开头所述公式。

## 有界量不能集中在单点

取时空原点为 $O$ 中一点。设 $Z=Z^*$ 属于围绕原点任意小双锥的 $\mathfrak A$。则 $Z$ 为常量。只用局域性、$\ker H\cap\mathcal H_0=\mathbb C\Omega$ 和两维空间即可。

以 $\mu$ 表 $Z\Omega$ 的联合谱测度。取实偶 Schwartz 空间测试 $\varphi$，其 Fourier 变换处处严格正。记
$$
     C(s,x)=\frac1{2i}(\Omega,[Z,\alpha_{(s,x)}Z]\Omega).
$$
有 $|C|\le\|Z\|^2$，且 $|x|>|s|$ 即为零。故对 $\epsilon>0$，
$$
 \begin{aligned}
  0\le\int \widehat\varphi(p)\frac{E}{1+\epsilon^2 E^2}\,d\mu(E,p)
    &=\epsilon^{-1}\int_0^\infty e^{-u}\,du
                  \int\varphi(x) C(\epsilon u,x)\,d^2x \\
    &\le C_{\varphi,Z}\epsilon .
 \end{aligned}
$$
左边用 $\int_0^\infty e^{-u}\sin(\epsilon u E)\,du$，右边用半径 $\epsilon u$ 圆盘的面积。于是 $Z\Omega$ 只在零能量上。由[中性聚类](../mass/addition.md#中性表聚类)，它平行于真空。再由[真空分离及限制忠实](wedgeall.md#忠实性及不用交织酉元的提升)得 $Z$ 为常量。对任意有界元分实虚部亦同。这个结论包括任意一致有界的收缩支撑序列的弱算子聚点。

## 法向流代数真无限

在上述原点附近取实时间紧支 Gevrey 窗 $g$ 及空间紧支光滑实窗 $f$，均要求积分非零。置
$$
      A_r=j^0(r^{-3/2}g(\cdot/r)f(\cdot/r)),\qquad
      U_r=\exp(i\lambda\bar A_r),\qquad 0<r\le1 .
$$
对某个固定的 $\lambda>0,\ \tau>0$ 以及一列 $r\downarrow0$，
$$
     [U_r,\alpha_{r\tau}(U_r)]\ \rightharpoonup\ c I ,
                              \qquad c\ne0 .                       \tag{3}
$$
两只酉元的支撑均缩到原点，按上节只须保证真空期望远离零。

取法向的[分离正谱 (4)](../mass/flux.md#两种单场的能量界)，质量测度为 $\rho$。按[无隙磁通谱](../gauge/spectrum.md#从法向读数取零横动量)及[非零流](../gauge/local.md#纯流与混合场的非零见证)有 $0<\|\rho\|\le1$，不需总质量恰为一。在动量积分中以 $k=rp$ 换元得
$$
 \begin{aligned}
   \Im (A_r\Omega,e^{ir\tau H} A_r\Omega)
      &= c_e^2\int d\rho(M)\int\frac{d^2 k}{(2\pi)^2}
           \frac{|k|^2}{2E_r}
           |\widehat g(E_r)\widehat f(k)|^2\sin(\tau E_r),\\
    E_r&=\sqrt{|k|^2+r^2M^2}.
 \end{aligned}
$$
用 $|k|\,|\widehat f(k)|^2$ 乘常数作上界。极限即以 $|k|$ 代 $E_r$，在 $\tau=0$ 的导数严格正，故固定充分小的正 $\tau$ 即可。

验证小 $\lambda$ 展开误差一致。令 $\Pi_j^{(r)}=\mathbf1_{[j,j+1)}(rH)$。法向空间窗 $r^{-1/2}f(x/r)$ 的二范数为 $\sqrt r\|f\|_2$。由[线性能带估计 (3)](fullmass.md#两种线性场)和时间分部积分，对每个 $m$ 有
$$
    \|\Pi_j^{(r)} A_r\Pi_l^{(r)}\|
                  \le C_m(1+j+l)^{1/2}(1+|j-l|)^{-m}.
$$
这里用变量 $s/r$，带内生成元是 $rH-j$、$rH-l$，都至多一。故 $\|A_r\Omega\|+\|A_r^2\Omega\|\le C$，第一项以 $l=0$ 求平方和，第二项再在中间带求和。由谱演算，
$$
      \|(U_r^{\pm1}-1\mp i\lambda A_r)\Omega\|\le C\lambda^2 .
$$
在交换子中同时减去两酉元的常量项，再在两端用此式。真空期望为
$-2i\lambda^2\Im(A_r\Omega,e^{ir\tau H}A_r\Omega)+O(\lambda^3)$。先选固定足够小 $\lambda$，再取任一弱收敛子列即得 (3)。空间可分性由反射点词及相位的连续性取得。

若 $\mathfrak N(O)$ 有正规迹态，(3) 左端在该态上为零，右端为非零数。按[迹态与投影比较](../bound/unitary.md#磁通酉群中的两个次序)，$\mathfrak N(O)$ 无非零有限中心截块，可取可数个像两两正交的等距算子 $S_n$。这个论证只用实时间窗和真空的二点谱，无须先证明逐扇区的短距 Maxwell 极限。

## 组成局部酉元

固定 $l=\pm1$。$O$ 内荷 $l$ 的点测试之极部分 $D_F$ 满足 $\bigcap_F\ker D_F=0$。这里直接用[共同核证明](../bound/unitary.md#一族移荷量的共同核)，其所需三个输入依次为

* [全质量域](fullmass.md#结论)和形式伴随。
* 测试小实时间平移时，有限能带输入的上半平面解析性，由共同域和单点带间界得到。
* [正时间点板的稠密像](wedgeall.md#分时稠密性与公共核心)，由反荷合并得到。

取可数子族 $D_n$。$\sum 2^{-n}S_n D_n$ 的极部分即为荷 $l$ 的等距算子。局部荷的相位作用由本页 (2) 同时保持。用正、负两份等距算子按[互补投影拼接](../bound/unitary.md#合成酉算子)得 (1)。这一步及此前论证只需 $\mathfrak A$ 在楔上的忠实性，不用 $\mathcal H_0=\mathcal V$。

最后取 $\mathcal H_0=\mathcal V$。由[全质量的强交换](wedgeall.md#结论)，$V_O$ 与严格类空的场生成元强交换。对任一定位锥 $P$ 可用 $L_{b,P}=V_P^b|_{\mathcal V}$，直接作[从外部等价到对偶网的延拓 (3)–(4)](dhr.md#由外部等价延到对偶网)。该段只要求外部交织和[真空双锥对偶网的几何](wedge.md#对偶网)，后者只依赖真空楔对偶和锥的分离。于是[中性归属和整数合成](chargefield.md#中性部分)的输入全齐。在这些端点都可按 (1) 读出每个严格内置的换荷作用。由无穷远耗尽推断扇区两两不等价仍另需输入。
